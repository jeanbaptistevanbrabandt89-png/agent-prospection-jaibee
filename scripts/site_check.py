"""Évalue un site existant via Google PageSpeed Insights (mobile).
Usage : python3 site_check.py https://exemple.fr
Sortie : JSON avec des constats factuels, réutilisables tels quels comme « signal »."""
import json, sys, urllib.parse
from _http import request

def check(url):
    q = urllib.parse.urlencode({"url": url, "strategy": "mobile", "category": "performance"})
    try:
        r = request(f"https://www.googleapis.com/pagespeedonline/v5/runPagespeed?{q}",
                    headers={"X-Goog-Api-Key": "injected-by-proxy"}, timeout=120)
    except Exception as e:
        return {"url": url, "joignable": False, "erreur": str(e)[:200]}
    lh = r.get("lighthouseResult", {})
    audits = lh.get("audits", {})
    final = lh.get("finalUrl", url)
    score = lh.get("categories", {}).get("performance", {}).get("score")
    constats = []
    if not final.startswith("https://"):
        constats.append("Le site n'est pas en HTTPS (le navigateur affiche « non sécurisé »).")
    if audits.get("viewport", {}).get("score") == 0:
        constats.append("Le site n'est pas adapté au téléphone (pas de balise viewport).")
    if score is not None and score < 0.5:
        constats.append(f"Chargement lent sur mobile (score PageSpeed {int(score*100)}/100).")
    lcp = audits.get("largest-contentful-paint", {}).get("displayValue")
    return {"url": url, "url_finale": final, "joignable": True,
            "score_mobile": int(score * 100) if score is not None else None,
            "affichage_principal": lcp, "constats": constats}

if __name__ == "__main__":
    json.dump(check(sys.argv[1]), sys.stdout, ensure_ascii=False, indent=1)
