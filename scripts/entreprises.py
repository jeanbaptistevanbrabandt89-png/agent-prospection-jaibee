"""Cherche des entreprises actives du 06 dans l'annuaire officiel (recherche-entreprises.api.gouv.fr).
Gratuit, sans clé. Écarte celles qui refusent la prospection commerciale.
Usage : python3 scripts/entreprises.py <metier> <ville> [--max 25] [--page 1]
  <metier> : une clé de metiers.txt (ex. plombier)   <ville> : une clé de VILLES (ex. antibes)"""
import argparse, json, re, sys, urllib.parse
from _http import request

VILLES = {
    "cannes": "06400,06150", "antibes": "06600,06160", "nice": "06000,06100,06200,06300",
    "grasse": "06130,06520", "mandelieu": "06210", "cagnes": "06800", "saint-laurent": "06700",
    "villeneuve-loubet": "06270", "vallauris": "06220", "biot": "06410", "valbonne": "06560",
}

def charger_metiers():
    m = {}
    for ligne in open(__file__.rsplit("/", 2)[0] + "/metiers.txt", encoding="utf-8"):
        if "|" in ligne and not ligne.startswith("#"):
            nom, naf = ligne.strip().split("|")
            m[nom.strip()] = naf.strip()
    return m

def chercher(metier, ville, max_res=25, page=1):
    naf = charger_metiers()[metier]
    cp = VILLES[ville]
    q = {"code_postal": cp, "etat_administratif": "A", "per_page": min(max_res, 25), "page": page}
    if naf.startswith("q:"):
        q["q"] = naf[2:]
    else:
        q["activite_principale"] = naf
    if metier.startswith("association"):
        q["est_association"] = "true"
    res = request("https://recherche-entreprises.api.gouv.fr/search?" + urllib.parse.urlencode(q))
    out = []
    for r in res.get("results", []):
        if r.get("opposition_diffusion_commerciale") or r.get("statut_diffusion") != "O":
            continue  # refuse la prospection ou diffusion partielle : on ne contacte pas
        etab = next((e for e in r.get("matching_etablissements", [])
                     if (e.get("code_postal") or "") in cp.split(",")), r["siege"])
        dirigeant = next((f"{d.get('prenoms','').split(' ')[0].title()} {re.sub(r' *\(.*\)', '', d.get('nom','')).title()}".strip()
                          for d in r.get("dirigeants", [])
                          if d.get("type_dirigeant") == "personne physique"
                          and "commissaire" not in (d.get("qualite") or "").lower()), None)
        out.append({
            "siren": r["siren"],
            "nom": (etab.get("liste_enseignes") or [None])[0] or etab.get("nom_commercial") or r["nom_complet"],
            "raison_sociale": r["nom_complet"],
            "adresse": etab.get("adresse"),
            "naf": r.get("activite_principale"),
            "date_creation": r.get("date_creation"),
            "dirigeant": dirigeant,
            "fiche_annuaire": f"https://annuaire-entreprises.data.gouv.fr/entreprise/{r['siren']}",
        })
    return {"total": res.get("total_results"), "page": page, "resultats": out}

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("metier"); a.add_argument("ville")
    a.add_argument("--max", type=int, default=25); a.add_argument("--page", type=int, default=1)
    x = a.parse_args()
    json.dump(chercher(x.metier, x.ville.lower(), x.max, x.page), sys.stdout, ensure_ascii=False, indent=1)
