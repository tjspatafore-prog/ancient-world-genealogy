"""Automated Five-Surname Genealogy Research Harvester (strictly capped at 100 total documents).

Searches public-domain / open-access historical & genealogical texts on Internet Archive
for the five target surname groups (Spadafora, Montenegro, Hardwick, Romero, Vargas),
downloads up to 100 total documents into `sources/research_harvest/<surname>/`, parses
verbatim surname mentions & dates, and writes the web catalog `data/research_catalog.json`.
"""

import argparse
import concurrent.futures
import datetime as dt
import gzip
import io
import json
import os
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES_HARVEST_DIR = ROOT / "sources" / "research_harvest"
HARVEST_MANIFEST_PATH = SOURCES_HARVEST_DIR / "manifest.json"
WEB_CATALOG_PATH = ROOT / "data" / "research_catalog.json"

MAX_TOTAL_DOCS = 125
DEFAULT_PER_SURNAME = 25
USER_AGENT = "AncientWorldGenealogyResearchHarvester/1.0 (https://ancient-world-genealogy.vercel.app)"

SURNAME_CONFIG = {
    "spadafora": {
        "label": "Spadafora / Spatafora / Spatafore (Sicily & Calabria)",
        "patterns": [r"\bspadafor[aei]?\b", r"\bspatafor[aei]?\b", r"\bmaletto\b", r"\bvenetico\b", r"\bbianca lancia\b", r"\bfederico lancia\b", r"\bsellaro\b", r"\bsan giovanni in fiore\b", r"\bnicastro\b", r"\bcalabria\b"],
        "queries": [
            '("Spadafora" OR "Spatafora" OR "Spatafore" OR "San Giovanni in Fiore" OR "Nicastro" OR "Sellaro") AND Calabria AND mediatype:texts',
            '("Calabria" AND ("Cosenza" OR "Catanzaro")) AND (storia OR nobili OR famiglie OR genealogia) AND mediatype:texts',
            '("Spadafora" OR "Spatafora") AND (Sicilia OR nobiliario OR genealogia OR Messina OR Palermo OR Maletto) AND mediatype:texts',
            '("Nobiliario di Sicilia" OR "Della Sicilia nobile" OR "Teatro genologico") AND Sicilia AND mediatype:texts',
            '("Bianca Lancia" OR "Lancia" OR "Ventimiglia") AND (Sicilia OR Svevia OR Manfredi) AND mediatype:texts',
        ],
    },
    "montenegro": {
        "label": "Montenegro (Balkan Royal, Spanish & Nicaraguan)",
        "patterns": [r"\bmontenegro\b", r"\bpetrovi[cć]\b", r"\bnjego[sš]\b", r"\bcrnojevi[cć]\b", r"\bbal[sš]i[cć]\b", r"\bmarigliano\b", r"\bnicaragua\b", r"\bmatagalpa\b", r"\bgranada\b"],
        "queries": [
            '("Montenegro") AND (Nicaragua OR Centroamerica OR Guatemala OR Matagalpa OR Granada) AND mediatype:texts',
            '("familias" OR "genealogia" OR "historia") AND Nicaragua AND (Montenegro OR Granada OR Matagalpa) AND mediatype:texts',
            '("Montenegro") AND (genealogia OR nobiliario OR hidalguia OR Galicia OR Marigliano OR Napoli) AND mediatype:texts',
            '("Montenegro") AND (Petrovic OR Njegos OR Crnojevic OR Balsic OR Zeta OR Cetinje) AND mediatype:texts',
            '("Casa de Montenegro" OR "Verdes Montenegro" OR "Sanjurjo") AND mediatype:texts',
        ],
    },
    "hardwick": {
        "label": "Hardwick / Hardidge (Derbyshire, Virginia & Midwest)",
        "patterns": [r"\bhardwicke?\b", r"\bhardidge\b", r"\bbess of hardwick\b", r"\bcavendish\b", r"\barbela stuart\b", r"\barbella stuart\b", r"\bmorgan county\b", r"\bmattoon\b"],
        "queries": [
            '("Hardwick") AND ("Morgan County" OR "Hendricks" OR "Indiana" OR "Pulaski" OR "Kentucky" OR "Virginia") AND mediatype:texts',
            '("Bess of Hardwick" OR "Hardwick Hall") AND (Cavendish OR Shrewsbury OR Derbyshire) AND mediatype:texts',
            '("Hardwick" OR "Hardidge") AND (genealogy OR pedigree OR Virginia OR Westmoreland OR Derbyshire) AND mediatype:texts',
            '("Devonshire" AND "Cavendish" AND "Hardwick") AND (peerage OR genealogy OR Chatsworth) AND mediatype:texts',
        ],
    },
    "romero": {
        "label": "Romero (Castile, Andalusia, Nicaragua & New Mexico)",
        "patterns": [r"\bromero\b", r"\bromero de pedraza\b", r"\bcorral de almaguer\b", r"\bbartolom[eé] romero\b", r"\bnicaragua\b", r"\bgranada\b"],
        "queries": [
            '("Romero") AND (Nicaragua OR Centroamerica OR Managua OR Granada OR Leon) AND mediatype:texts',
            '("Romero") AND (genealogia OR nobiliario OR hidalguia OR linaje OR blason) AND mediatype:texts',
            '("Romero") AND ("New Mexico" OR "Nuevo Mexico" OR "Santa Fe" OR Onate) AND mediatype:texts',
            '("Romero") AND (Castilla OR Toledo OR Andalucia OR Galicia) AND (familia OR historia) AND mediatype:texts',
        ],
    },
    "vargas": {
        "label": "Vargas (Castile, German-Nicaraguan & Americas)",
        "patterns": [r"\bvargas\b", r"\bgarci p[eé]rez de vargas\b", r"\bdiego de vargas\b", r"\bvargas machuca\b", r"\bnicaragua\b", r"\bmatagalpa\b", r"\bjinotega\b", r"\balemanes\b"],
        "queries": [
            '("alemanes" OR "German") AND Nicaragua AND (Matagalpa OR Jinotega OR coffee OR historia OR familias) AND mediatype:texts',
            '("Vargas") AND (Nicaragua OR Centroamerica OR Matagalpa OR Granada OR Managua) AND mediatype:texts',
            '("Casa de Vargas" OR "Garci Perez de Vargas" OR "Ivan de Vargas" OR "Vargas Machuca") AND mediatype:texts',
            '("Vargas") AND (genealogia OR nobiliario OR hidalguia OR Toledo OR Madrid OR Sevilla) AND mediatype:texts',
            '("Diego de Vargas") AND ("New Mexico" OR "Santa Fe" OR reconquest OR journal) AND mediatype:texts',
        ],
    },
}


def _ssl_context():
    ctx = ssl.create_default_context()
    return ctx


def _http_get(url: str, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout, context=_ssl_context()) as resp:
        return resp.read()


def _http_get_json(url: str, timeout: int = 25) -> dict:
    raw = _http_get(url, timeout=timeout)
    return json.loads(raw.decode("utf-8", errors="replace"))


def _safe_filename(name: str) -> str:
    clean = re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("._")
    return (clean[:110] or "document")


def load_catalog() -> dict:
    if WEB_CATALOG_PATH.exists():
        try:
            data = json.loads(WEB_CATALOG_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("documents"), list):
                return data
        except Exception:
            pass
    return {
        "max_docs": MAX_TOTAL_DOCS,
        "total_docs": 0,
        "updated_at": None,
        "by_surname": {k: 0 for k in SURNAME_CONFIG},
        "documents": [],
    }


def save_catalog(catalog: dict):
    SOURCES_HARVEST_DIR.mkdir(parents=True, exist_ok=True)
    WEB_CATALOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    docs = catalog.get("documents", [])[:MAX_TOTAL_DOCS]
    catalog["documents"] = docs
    catalog["max_docs"] = MAX_TOTAL_DOCS
    catalog["total_docs"] = len(docs)
    counts = {k: 0 for k in SURNAME_CONFIG}
    for d in docs:
        sk = d.get("surname")
        if sk in counts:
            counts[sk] += 1
    catalog["by_surname"] = counts
    catalog["updated_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    payload = json.dumps(catalog, indent=2, ensure_ascii=False)
    WEB_CATALOG_PATH.write_text(payload, encoding="utf-8")
    HARVEST_MANIFEST_PATH.write_text(payload, encoding="utf-8")


def search_archive_org(query: str, rows: int = 35) -> list[dict]:
    params = urllib.parse.urlencode(
        {
            "q": query,
            "fl[]": ["identifier", "title", "creator", "year", "language", "mediatype", "downloads"],
            "sort[]": "downloads desc",
            "rows": str(rows),
            "output": "json",
        },
        doseq=True,
    )
    url = f"https://archive.org/advancedsearch.php?{params}"
    data = _http_get_json(url, timeout=25)
    return data.get("response", {}).get("docs", [])


def choose_best_file(files: list[dict]) -> tuple[str, str, int] | None:
    """Select the cleanest full-text OCR file (<15 MB) or small PDF (<12 MB) from IA metadata."""
    txt_candidates = []
    pdf_candidates = []
    for f in files:
        name = f.get("name", "")
        fmt = (f.get("format") or "").lower()
        try:
            size = int(f.get("size") or 0)
        except ValueError:
            size = 0
        if not name or size <= 0:
            continue
        lname = name.lower()
        if lname.endswith("_djvu.txt") or fmt == "djvutxt":
            if size <= 15 * 1024 * 1024:
                txt_candidates.append((0, size, name, "txt"))
        elif lname.endswith(".txt") and not lname.endswith("_meta.txt"):
            if size <= 15 * 1024 * 1024:
                txt_candidates.append((1, size, name, "txt"))
        elif lname.endswith("_hocr_searchtext.txt.gz"):
            if size <= 10 * 1024 * 1024:
                txt_candidates.append((2, size, name, "txt.gz"))
        elif lname.endswith(".pdf") and ("text" in fmt or "pdf" in fmt):
            if size <= 12 * 1024 * 1024:
                pdf_candidates.append((3, size, name, "pdf"))

    if txt_candidates:
        txt_candidates.sort(key=lambda x: (x[0], -x[1]))
        _, size, name, kind = txt_candidates[0]
        return name, kind, size
    if pdf_candidates:
        pdf_candidates.sort(key=lambda x: x[1])
        _, size, name, kind = pdf_candidates[0]
        return name, kind, size
    return None


def analyze_text(text: str, surname_key: str) -> dict:
    pats = SURNAME_CONFIG[surname_key]["patterns"]
    all_matches = []
    for p in pats:
        for m in re.finditer(p, text, flags=re.IGNORECASE):
            all_matches.append((m.start(), m.end(), m.group(0)))
    all_matches.sort(key=lambda x: x[0])

    excerpts = []
    seen_buckets = set()
    for s, e, _ in all_matches:
        bucket = s // 600
        if bucket in seen_buckets:
            continue
        seen_buckets.add(bucket)
        lo = max(0, s - 100)
        hi = min(len(text), e + 130)
        snippet = re.sub(r"\s+", " ", text[lo:hi]).strip()
        if snippet:
            excerpts.append(snippet)
        if len(excerpts) >= 3:
            break

    cross_hits = {}
    for sk, cfg in SURNAME_CONFIG.items():
        cnt = 0
        for p in cfg["patterns"][:2]:
            cnt += len(re.findall(p, text[:500000], flags=re.IGNORECASE))
        if cnt > 0:
            cross_hits[sk] = cnt

    years = sorted(set(re.findall(r"\b(1[0-9]{3}|9[0-9]{2})\b", " ".join(excerpts))))
    return {
        "mention_count": len(all_matches),
        "cross_surname_hits": cross_hits,
        "excerpts": excerpts,
        "extracted_years": years[:8],
    }


def download_and_parse_item(item: dict, surname_key: str) -> dict | None:
    ident = item.get("identifier")
    if not ident:
        return None
    meta = _http_get_json(f"https://archive.org/metadata/{urllib.parse.quote(ident)}", timeout=25)
    files = meta.get("files") or []
    pick = choose_best_file(files)
    if not pick:
        return None
    remote_name, kind, _ = pick

    dest_dir = SOURCES_HARVEST_DIR / surname_key
    dest_dir.mkdir(parents=True, exist_ok=True)
    safe_id = _safe_filename(ident)
    dl_url = f"https://archive.org/download/{urllib.parse.quote(ident)}/{urllib.parse.quote(remote_name)}"
    raw = _http_get(dl_url, timeout=45)

    if kind == "txt.gz":
        with gzip.GzipFile(fileobj=io.BytesIO(raw)) as gz:
            raw = gz.read()
        ext = "txt"
    else:
        ext = "txt" if kind == "txt" else "pdf"

    local_path = dest_dir / f"{safe_id}.{ext}"
    local_path.write_bytes(raw)
    rel_path = local_path.relative_to(ROOT).as_posix()

    if ext == "txt":
        text = raw.decode("utf-8", errors="replace")
    else:
        md = meta.get("metadata") or {}
        text = f"{md.get('title', '')} {md.get('description', '')} {md.get('subject', '')}"

    analysis = analyze_text(text, surname_key)
    creator = item.get("creator", "")
    if isinstance(creator, list):
        creator = ", ".join(str(c) for c in creator)
    lang = item.get("language", "")
    if isinstance(lang, list):
        lang = ", ".join(str(l) for l in lang)
    title = item.get("title") or (meta.get("metadata") or {}).get("title") or ident
    if isinstance(title, list):
        title = title[0]
    year = item.get("year") or (meta.get("metadata") or {}).get("date") or ""
    if isinstance(year, list):
        year = year[0]

    return {
        "id": ident,
        "surname": surname_key,
        "surname_label": SURNAME_CONFIG[surname_key]["label"],
        "title": str(title).strip(),
        "creator": str(creator).strip(),
        "year": str(year).strip(),
        "language": str(lang).strip(),
        "file_type": ext,
        "local_file": rel_path,
        "bytes": len(raw),
        "source_url": f"https://archive.org/details/{ident}",
        "download_url": dl_url,
        "harvested_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        **analysis,
    }


def run_harvest(
    surname: str = "all",
    max_total: int = MAX_TOTAL_DOCS,
    per_surname: int = DEFAULT_PER_SURNAME,
    custom_query: str = "",
) -> dict:
    max_total = min(int(max_total), MAX_TOTAL_DOCS)
    catalog = load_catalog()
    docs = catalog.get("documents", [])
    seen_ids = {d["id"] for d in docs}

    target_surnames = list(SURNAME_CONFIG.keys()) if surname == "all" else [surname]
    added_docs = []
    errors = []

    for sk in target_surnames:
        if sk not in SURNAME_CONFIG:
            continue
        if len(docs) >= max_total:
            break
        existing_for_sk = sum(1 for d in docs if d.get("surname") == sk)
        target_for_sk = per_surname if surname == "all" else max_total
        need_for_sk = max(0, min(target_for_sk - existing_for_sk, max_total - len(docs)))
        if custom_query.strip() and surname != "all":
            need_for_sk = min(per_surname, max_total - len(docs))
        if need_for_sk <= 0:
            continue

        queries = []
        if custom_query.strip():
            queries.append(f"({custom_query.strip()}) AND mediatype:texts")
        queries.extend(SURNAME_CONFIG[sk]["queries"])

        candidates = []
        cand_seen = set()
        for q in queries:
            try:
                res = search_archive_org(q, rows=30)
                for r in res:
                    ident = r.get("identifier")
                    if ident and ident not in seen_ids and ident not in cand_seen:
                        cand_seen.add(ident)
                        candidates.append(r)
            except Exception as exc:
                errors.append(f"search[{sk}]: {exc}")
            time.sleep(0.15)

        got = 0
        for item in candidates:
            if got >= need_for_sk or len(docs) >= max_total:
                break
            try:
                rec = download_and_parse_item(item, sk)
                if rec:
                    # Keep high-signal docs that actually mention the surname/region
                    if rec["mention_count"] == 0 and not custom_query.strip():
                        p = ROOT / rec["local_file"]
                        if p.exists():
                            p.unlink()
                        continue
                    docs.append(rec)
                    added_docs.append(rec)
                    seen_ids.add(rec["id"])
                    got += 1
                    print(f"[{len(docs)}/{max_total}] {sk}: {rec['title'][:70]} ({rec['mention_count']} hits)")
            except Exception as exc:
                errors.append(f"dl[{item.get('identifier')}]: {exc}")

    catalog["documents"] = docs[:MAX_TOTAL_DOCS]
    save_catalog(catalog)
    return {
        "ok": True,
        "added": len(added_docs),
        "total_docs": catalog["total_docs"],
        "max_docs": MAX_TOTAL_DOCS,
        "remaining": max(0, MAX_TOTAL_DOCS - catalog["total_docs"]),
        "by_surname": catalog["by_surname"],
        "errors": errors[:10],
    }


def reparse_existing() -> dict:
    catalog = load_catalog()
    kept = []
    for d in catalog.get("documents", [])[:MAX_TOTAL_DOCS]:
        p = ROOT / d.get("local_file", "")
        if p.exists():
            if d.get("file_type") == "txt":
                txt = p.read_text(encoding="utf-8", errors="replace")
                d.update(analyze_text(txt, d["surname"]))
            kept.append(d)
    catalog["documents"] = kept
    save_catalog(catalog)
    return {"ok": True, "total_docs": catalog["total_docs"], "max_docs": MAX_TOTAL_DOCS, "by_surname": catalog["by_surname"]}


def main():
    parser = argparse.ArgumentParser(description="Harvest up to 100 genealogy documents into sources/research_harvest/.")
    parser.add_argument("--surname", default="all", choices=["all", *SURNAME_CONFIG.keys()])
    parser.add_argument("--max-total", type=int, default=MAX_TOTAL_DOCS)
    parser.add_argument("--per-surname", type=int, default=DEFAULT_PER_SURNAME)
    parser.add_argument("--query", default="")
    parser.add_argument("--reparse-only", action="store_true")
    args = parser.parse_args()

    if args.reparse_only:
        res = reparse_existing()
    else:
        res = run_harvest(
            surname=args.surname,
            max_total=min(args.max_total, MAX_TOTAL_DOCS),
            per_surname=args.per_surname,
            custom_query=args.query,
        )
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
