"""arXiv and INSPIRE queries for item 5; writes every hit to api/search5.tsv and counts to stdout."""
import json, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "generic-research-client"})
    return urllib.request.urlopen(req, timeout=90).read()

DATE = "submittedDate:[202401010000 TO 202701020000]"
CRIT = '(abs:"critical collapse" OR abs:"discretely self-similar" OR abs:"discrete self-similarity" OR abs:Choptuik)'
ARXIV = {
    "A1": CRIT + " AND (abs:static OR abs:plateau OR abs:quasistatic OR abs:\"quasi-static\")",
    "A2": CRIT + " AND (abs:heteroclinic OR abs:homoclinic OR abs:\"limit cycle\" OR abs:intermittent OR abs:intermittency)",
    "A3": CRIT + " AND (abs:\"self-similar solutions\" OR abs:transition OR abs:transitions OR abs:bounce OR abs:Kasner)",
    "A4": CRIT,
}
INSPIRE = {
    "I1": 'date>=2024 and "critical collapse" and (static or plateau or "quasi-static")',
    "I2": 'date>=2024 and "discretely self-similar"',
    "I3": 'date>=2024 and (refersto:recid:397709 or refersto:recid:417456)',
    "I5": 'date>=2024 and refersto:recid:33714',
    "I4": 'date>=2024 and "critical collapse" and (heteroclinic or "limit cycle" or Kasner or intermittent)',
}
out = open("api/search5.tsv", "w")
ns = {"a": "http://www.w3.org/2005/Atom"}
for key, q in ARXIV.items():
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": f"({q}) AND {DATE}", "max_results": 600, "sortBy": "submittedDate"})
    raw = get(url)
    open(f"api/search5_{key}.xml", "wb").write(raw)
    es = ET.fromstring(raw).findall("a:entry", ns)
    for e in es:
        f = lambda t: " ".join(e.find(f"a:{t}", ns).text.split())
        out.write("\t".join([key, f("id").split("/abs/")[-1], f("title"), f("summary")]) + "\n")
    print(key, len(es), q)
    time.sleep(4)
for key, q in INSPIRE.items():
    url = "https://inspirehep.net/api/literature?" + urllib.parse.urlencode(
        {"q": q, "size": 500, "fields": "titles,arxiv_eprints,abstracts,control_number"})
    try:
        d = json.loads(get(url))
    except Exception as exc:
        print(key, "ERROR", exc, q)
        continue
    for h in d["hits"]["hits"]:
        m = h["metadata"]
        ident = m.get("arxiv_eprints", [{}])[0].get("value", str(m.get("control_number")))
        ab = " ".join(m.get("abstracts", [{}])[0].get("value", "").split())
        out.write("\t".join([key, ident, " ".join(m["titles"][0]["title"].split()), ab]) + "\n")
    print(key, d["hits"]["total"], q)
    time.sleep(2)
