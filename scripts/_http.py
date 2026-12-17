"""Petit client HTTP commun (stdlib). Les clés sont injectées par le proxy de l'environnement :
le script envoie une valeur factice, jamais la vraie clé."""
import json, os, ssl, urllib.request

_CA = "/root/.ccr/ca-bundle.crt"
CTX = ssl.create_default_context(cafile=_CA) if os.path.exists(_CA) else ssl.create_default_context()

def request(url, data=None, headers=None, timeout=60):
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers or {}, method="POST" if body else "GET")
    if body:
        req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, context=CTX, timeout=timeout) as r:
        return json.loads(r.read().decode())
