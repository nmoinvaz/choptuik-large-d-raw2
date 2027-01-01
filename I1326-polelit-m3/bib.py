import json, sys, time, urllib.request, urllib.parse
UA = {"User-Agent": "generic-research-client"}
out = sys.argv[1]
recs = {}
def get(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            return json.load(r)
    except Exception as e:
        return {"error": str(e)}
for a in ["gr-qc/9409035", "gr-qc/0004038", "gr-qc/0202069", "gr-qc/0112008", "gr-qc/0512136", "2204.09891", "2507.07636"]:
    d = get("https://inspirehep.net/api/arxiv/" + a); m = d.get("metadata", {})
    recs[a] = {"url": "https://inspirehep.net/api/arxiv/" + a, "error": d.get("error"),
               "title": m.get("titles", [{}])[0].get("title"), "authors": [x["full_name"] for x in m.get("authors", [])],
               "pub": m.get("publication_info"), "dois": [x["value"] for x in m.get("dois", [])]}
    time.sleep(1)
for doi in ["10.1103/PhysRevD.51.4168", "10.1002/cpa.3160460803", "10.2307/2118619", "10.1016/0021-9991(83)90045-1",
            "10.1137/16M1106122", "10.1007/s000230200000"]:
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
    d = get(url); m = d.get("message", {})
    recs[doi] = {"url": url, "error": d.get("error"), "title": m.get("title"),
                 "authors": [x.get("given", "") + " " + x.get("family", "") for x in m.get("author", [])],
                 "journal": m.get("container-title"), "volume": m.get("volume"), "issue": m.get("issue"),
                 "page": m.get("page"), "article": m.get("article-number"), "year": m.get("issued", {}).get("date-parts")}
    time.sleep(1)
d = get("http://export.arxiv.org/api/query?id_list=2204.09891") if False else None
json.dump(recs, open(out, "w"), indent=1)
for k, v in recs.items():
    print(k, json.dumps({x: y for x, y in v.items() if x != "url" and y}, ensure_ascii=False)[:420])
