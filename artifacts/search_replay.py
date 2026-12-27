"""Repeat the dated primary-index queries. Prints JSON lines with result IDs and titles."""
import json
import time
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen
from xml.etree import ElementTree as ET

IDS = ("2504.09096", "2505.21460", "2610.07740", "2406.13116", "2605.17665")
CATS = ("cs.LG", "cs.DS", "cs.GT", "stat.ML")


def get(url, params):
    address = url + "?" + urlencode(params)
    for attempt in range(6):
        try:
            with urlopen(address, timeout=60) as response:
                return response.read()
        except HTTPError as exc:
            if exc.code != 429 or attempt == 5:
                raise
            delay = exc.headers.get("Retry-After", "25")
            time.sleep(int(delay) if delay.isdigit() else 25)


def emit(index, query, rows):
    print(json.dumps({"index": index, "query": query, "count": len(rows), "records": rows}))


def arxiv(query):
    offset, rows = 0, []
    while True:
        raw = get("https://export.arxiv.org/api/query", {
            "search_query": query, "start": offset, "max_results": 1000})
        feed = ET.fromstring(raw)
        batch = [(entry.find("{*}id").text, " ".join(entry.find("{*}title").text.split()))
                 for entry in feed.findall("{*}entry")]
        rows.extend(batch)
        offset += len(batch)
        if offset >= int(feed.find("{*}totalResults").text) or not batch:
            break
        time.sleep(3)
    emit("arXiv", query, rows)


period = "submittedDate:[202601010000 TO 202612152359]"
subjects = " OR ".join("cat:" + cat for cat in CATS)
for cat in CATS:
    arxiv("cat:" + cat + " AND " + period + ' AND (ti:calibration OR ti:"swap regret"'
          ' OR abs:"high-dimensional calibration" OR abs:"swap regret lower bound")')
    time.sleep(3)
arxiv("(" + subjects + ") AND " + period + ' AND (abs:"online calibration"'
      ' OR abs:"sequential calibration" OR abs:"calibrated forecasting"'
      ' OR abs:"high-dimensional online calibration" OR abs:"swap regret lower bound"'
      ' OR abs:"lower bound on swap regret")')

for identifier in IDS:
    work = json.loads(get("https://api.openalex.org/works/https://doi.org/10.48550/arXiv."
                          + identifier, {}))
    wid = work["id"].split("/")[-1]
    batch = json.loads(get("https://api.openalex.org/works", {
        "filter": "cites:" + wid + ",from_publication_date:2026-01-01",
        "per_page": 100, "select": "id,title,doi,publication_date"}))
    rows = [(r["id"], r["title"]) for r in batch["results"]
            if r["publication_date"] <= "2026-12-15"]
    # On the search date, all five queries fit on one page.
    if batch["meta"]["count"] > len(batch["results"]):
        raise ValueError("Citation index has grown beyond the original single page")
    emit("OpenAlex citing works", identifier, rows)

terms = ("simplex", "multiclass", "multi-class", "high-dimensional", "swap regret", *IDS[:3])
for term in terms:
    query = '"' + term + '"' if term[0].isdigit() else 'calibration AND "' + term + '"'
    page, rows = 1, []
    while True:
        data = json.loads(get("https://zenodo.org/api/records", {
            "q": query, "size": 25, "page": page, "sort": "bestmatch"}))["hits"]
        rows.extend((item["id"], item["metadata"]["title"]) for item in data["hits"])
        if len(rows) >= data["total"] or not data["hits"]:
            break
        page += 1
        time.sleep(1)
    emit("Zenodo", query, rows)
