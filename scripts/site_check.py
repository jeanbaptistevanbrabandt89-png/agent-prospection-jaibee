"""Ouvre un site public et relève des constats factuels (à utiliser tels quels comme « signal »),
plus les emails et réseaux sociaux affichés sur la page.
Usage : python3 scripts/site_check.py https://exemple.fr"""
import datetime, json, re, ssl, sys, time, urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
CA = "/root/.ccr/ca-bundle.crt"

def get(url):
    import os
    ctx = ssl.create_default_context(cafile=CA) if os.path.exists(CA) else ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "fr"})
    t = time.time()
    with urllib.request.urlopen(req, context=ctx, timeout=25) as r:
        html = r.read(800_000).decode(r.headers.get_content_charset() or "utf-8", "replace")
        return r.geturl(), html, round(time.time() - t, 1)

def check(url):
    if not url.startswith("http"):
        url = "http://" + url
    try:
        final, html, duree = get(url)
    except Exception as e:
        return {"url": url, "joignable": False,
                "constats": [f"Le site ne s'ouvre pas ({str(e)[:80]})."]}
    low = html.lower()
    annee = datetime.date.today().year
    constats = []
    if not final.startswith("https://"):
        constats.append("Le site s'ouvre sans HTTPS : le navigateur affiche « non sécurisé ».")
    if 'name="viewport"' not in low and "name='viewport'" not in low:
        constats.append("Le site n'est pas adapté au téléphone (pas de balise viewport).")
    annees = [int(a) for a in re.findall(r"(?:©|&copy;|copyright)\s*(?:\d{4}\s*[-–]\s*)?(20\d{2}|19\d{2})", html, re.I)]
    if annees and max(annees) <= annee - 3:
        constats.append(f"Le pied de page affiche © {max(annees)}.")
    if "wix.com" in low or "jimdo" in low or "site123" in low or "webself" in low:
        constats.append("Site fait avec un créateur gratuit (bannière ou domaine de l'outil visible).")
    if "flash" in low and ".swf" in low:
        constats.append("Le site utilise encore Flash.")
    if duree > 6:
        constats.append(f"La page a mis {duree} s à se charger.")
    emails = sorted({e for e in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", html)
                     if not re.search(r"\.(png|jpg|gif|webp|svg)$|sentry|wixpress|example", e, re.I)})[:3]
    reseaux = sorted(set(re.findall(r"https?://(?:www\.)?(?:facebook|instagram|linkedin)\.com/[\w./-]+", html)))[:4]
    return {"url": url, "url_finale": final, "joignable": True, "chargement_s": duree,
            "constats": constats, "emails": emails, "reseaux": reseaux}

if __name__ == "__main__":
    json.dump(check(sys.argv[1]), sys.stdout, ensure_ascii=False, indent=1)
