"""Cherche des entreprises du 06 via Google Places (API New, Text Search).
Usage : python3 places.py "plombier" "Antibes" [--max 20]
Sortie : JSON (une liste), à lire par l'agent. Filtre les agences web et les fermetures."""
import argparse, json, re, sys
from _http import request

EXCLU = re.compile(r"agence|web|digital|freelance|développeur|developpeur|webdesign|seo|communication|marketing", re.I)
FIELDS = ",".join([
    "places.id", "places.displayName", "places.formattedAddress", "places.nationalPhoneNumber",
    "places.websiteUri", "places.primaryTypeDisplayName", "places.businessStatus",
    "places.userRatingCount", "places.rating", "places.googleMapsUri", "places.reviews",
])

def search(metier, ville, max_results=20):
    data = {"textQuery": f"{metier} {ville} Alpes-Maritimes", "languageCode": "fr",
            "regionCode": "FR", "pageSize": min(max_results, 20)}
    headers = {"X-Goog-Api-Key": "injected-by-proxy", "X-Goog-FieldMask": FIELDS}
    res = request("https://places.googleapis.com/v1/places:searchText", data, headers)
    out = []
    for p in res.get("places", []):
        nom = p.get("displayName", {}).get("text", "")
        type_ = (p.get("primaryTypeDisplayName") or {}).get("text", "")
        if p.get("businessStatus") not in (None, "OPERATIONAL") or EXCLU.search(f"{nom} {type_}"):
            continue
        avis = [r.get("text", {}).get("text", "") for r in p.get("reviews", [])][:5]
        out.append({
            "place_id": p["id"], "nom": nom, "type": type_, "adresse": p.get("formattedAddress"),
            "telephone": p.get("nationalPhoneNumber"), "site": p.get("websiteUri"),
            "nb_avis": p.get("userRatingCount", 0), "note": p.get("rating"),
            "fiche_google": p.get("googleMapsUri"), "extraits_avis": avis,
        })
    return out

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("metier"); a.add_argument("ville"); a.add_argument("--max", type=int, default=20)
    args = a.parse_args()
    json.dump(search(args.metier, args.ville, args.max), sys.stdout, ensure_ascii=False, indent=1)
