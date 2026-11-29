import json, urllib.parse, urllib.request
UA = "nosbazar-tracker (personal price history, github.com/SantaCF/nosbazar-tracket)"
for q in ["Pergamena protettiva SP", "protettiva", "drago"]:
    u = "https://nosbazar.com/api/items/name-search?" + urllib.parse.urlencode({"q": q, "lang": "IT"})
    try:
        r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=60))
        print("TROVATO", q, "=>", [(m["vnum"], m["name"]) for m in r.get("matches", []) if "erga" in m["name"] or "carta" in m["name"].lower()], flush=True)
    except Exception as e: print("TROVATO", q, "ERR", e, flush=True)
