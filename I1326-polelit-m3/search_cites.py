"""What cites Lechner et al. 2002 or Aichelburg et al. 2006 since 2024, and three words on arXiv in all years."""
import json, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "generic-research-client"}), timeout=90).read()

q = "date>=2024 and (refersto:recid:567911 or refersto:recid:701210)"
hits = json.loads(get("https://inspirehep.net/api/literature?" + urllib.parse.urlencode(
    {"q": q, "size": 50, "fields": "arxiv_eprints,control_number"})))["hits"]
print("I6", hits["total"], q)
for h in hits["hits"]:
    m = h["metadata"]
    print("I6", m["control_number"], m.get("arxiv_eprints", [{}])[0].get("value", "-"))
time.sleep(4)
q = '(abs:"episodic self-similarity" OR abs:Shilnikov OR abs:"heteroclinic loop") AND (abs:collapse OR abs:"self-similar")'
es = ET.fromstring(get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
    {"search_query": q, "max_results": 50}))).findall("{http://www.w3.org/2005/Atom}entry")
print("A5", len(es), q)
for e in es:
    print("A5", e.find("{http://www.w3.org/2005/Atom}id").text.split("/abs/")[-1])
