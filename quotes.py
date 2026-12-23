import json, time, urllib.parse, urllib.request

SYMBOLS = ["VWCE.DE", "WEBN.DE", "SXR8.DE", "EURPLN=X"]
quotes = {}
for s in SYMBOLS:
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/"
           + urllib.parse.quote(s) + "?range=1d&interval=15m")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            m = json.load(r)["chart"]["result"][0]["meta"]
        price, prev = m["regularMarketPrice"], m.get("chartPreviousClose")
        quotes[s] = {"price": price,
                     "change": (price / prev - 1) * 100 if prev else None}
    except Exception as e:
        print(s, e)

if not quotes:
    raise SystemExit("Brak danych")
with open("quotes.json", "w") as f:
    json.dump({"updated": int(time.time()), "quotes": quotes}, f)
