"""Automated Biblical & Gap-Bridging Historical Research Harvester (Hard Cap: 250 Docs).

Searches Internet Archive (archive.org) public-domain chronicles, king lists,
pioneer comparative genealogies, Exilarch/Second Temple records, Pre-Islamic
Arabian/Ethiopian histories, Byzantine/Caucasus annals, European/Steppe origins,
Sahel/West African chronicles, South/East/Southeast Asian dynastic annals, and
Americas/Pacific origin treatises.

- Strictly enforces MAX_TOTAL_DOCS = 250 across sources/biblical_research_harvest/.
- Deduplicates against BOTH data/biblical_research_catalog.json AND
  data/research_catalog.json (the 125-doc five-surname harvest) so no document
  is downloaded twice.
- Indexes excerpts, bridge mentions, publication years, and local disk paths into
  data/biblical_research_catalog.json for the Atlas 'Biblical Research' tab.
"""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import io
import json
import re
import ssl
import sys
import threading
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES_HARVEST_DIR = ROOT / "sources" / "biblical_research_harvest"
HARVEST_MANIFEST_PATH = SOURCES_HARVEST_DIR / "manifest.json"
WEB_CATALOG_PATH = ROOT / "data" / "biblical_research_catalog.json"
SURNAME_CATALOG_PATH = ROOT / "data" / "research_catalog.json"

MAX_TOTAL_DOCS = 250
DEFAULT_PER_DOMAIN = 25
USER_AGENT = "AncientWorldGenealogyAtlas/35.0 (Biblical Gap-Bridge Research Harvester)"

DOMAIN_CONFIG = {
    "biblical_ane": {
        "label": "Biblical & Ancient Near East",
        "bridge_focus": "Noah, Table of Nations, Sumer/Assyria/Babylon King Lists, Bochart, Josephus, Eusebius",
        "queries": [
            '("Josephus" OR "Eusebius" OR "Bochart" OR "Syncellus" OR "Berossus") AND ("Table of Nations" OR genealogy OR chronology OR Noah) AND mediatype:texts',
            '("Assyrian" OR "Babylonian" OR "Sumerian") AND ("king list" OR chronology OR inscriptions) AND mediatype:texts',
        ],
        "patterns": [
            r"\bNoah\b",
            r"\bShem\b",
            r"\bHam\b",
            r"\bJapheth\b",
            r"\bNimrod\b",
            r"\bCanaan\b",
            r"\bSargon\b",
            r"\bAsshur\b",
            r"\bDavid\b",
            r"\bMeshech\b",
        ],
    },
    "second_temple_exilarchs": {
        "label": "Second Temple & Exilarchs",
        "bridge_focus": "Zerubbabel, Exilarchs (Bostanai, Mar Zutra), Seder Olam, Hasmoneans, Herodians",
        "queries": [
            '("Exilarch" OR "Seder Olam" OR "Bostanai" OR "Zerubbabel") AND (history OR genealogy OR Jewish) AND mediatype:texts',
            '("Maccabees" OR "Hasmonean" OR "Herod" OR "Sanhedrin") AND (genealogy OR lineage OR chronology) AND mediatype:texts',
        ],
        "patterns": [
            r"\bZerubbabel\b",
            r"\bExilarch\b",
            r"\bBostanai\b",
            r"\bMar Zutra\b",
            r"\bMaccab(?:ee|ees)?\b",
            r"\bDavid\b",
            r"\bJudah\b",
            r"\bHillel\b",
        ],
    },
    "classical_levant_phoenicia": {
        "label": "Phoenician, Punic & Levantine",
        "bridge_focus": "Sidon, Ahiram of Byblos, Hiram of Tyre, Dido/Elissa, Philo of Byblos, Edom/Moab/Ammon",
        "queries": [
            '("Phoenicia" OR "Phoenician" OR "Sanchoniathon" OR "Philo of Byblos") AND (history OR kings OR inscriptions) AND mediatype:texts',
            '("Tyre" OR "Sidon" OR "Carthage" OR "Moab" OR "Edom") AND (kings OR dynasty OR genealogy) AND mediatype:texts',
        ],
        "patterns": [
            r"\bSidon\b",
            r"\bTyre\b",
            r"\bHiram\b",
            r"\bAhiram\b",
            r"\bPhoenician\b",
            r"\bCarthage\b",
            r"\bMoab\b",
            r"\bEdom\b",
        ],
    },
    "preislamic_arabia_ethiopia": {
        "label": "Pre-Islamic Arabia & Ethiopia",
        "bridge_focus": "Qahtan/Yoktan, Adnan/Ishmael, Saba/Himyar, Tubba, Aksum & Kebra Nagast",
        "queries": [
            '("Kebra Nagast" OR "Axum" OR "Aksum" OR "Himyarite" OR "Sabaean") AND (kings OR history OR chronicle) AND mediatype:texts',
            '("Tabari" OR "Ibn Ishaq" OR "Qahtan" OR "Himyar" OR "Yemen") AND (genealogy OR kings OR history) AND mediatype:texts',
        ],
        "patterns": [
            r"\bIshmael\b",
            r"\bQahtan\b",
            r"\bAdnan\b",
            r"\bSaba\b",
            r"\bHimyar\b",
            r"\bSolomon\b",
            r"\bSheba\b",
            r"\bAksum\b",
        ],
    },
    "byzantine_caucasus": {
        "label": "Byzantine & Caucasus Chronicles",
        "bridge_focus": "Komnenoi (Isaac I, Romanos IV), Irene, Palaiologoi, Khorenatsi Armenia, Georgian Kartli",
        "queries": [
            '("Moses of Chorene" OR "Khorenatsi" OR "Bagratid" OR "Georgian" OR "Armenia") AND (chronicle OR kings OR genealogy) AND mediatype:texts',
            '("Byzantine" OR "Comnenus" OR "Palaeologus" OR "Theophanes" OR "Psellus") AND (history OR chronicle OR dynasty) AND mediatype:texts',
        ],
        "patterns": [
            r"\bComnenus\b",
            r"\bKomnenos\b",
            r"\bPalaeologus\b",
            r"\bHeraclius\b",
            r"\bTogarmah\b",
            r"\bArmenia\b",
            r"\bConstantine\b",
            r"\bRomanus\b",
        ],
    },
    "european_steppe_bridges": {
        "label": "Europe, Gothic, Burgundian & Steppe",
        "bridge_focus": "Gundahar/Burgundy, Jordanes Goths, Gregory of Tours, Nennius/British, Magyar/Arpad, Slavic/Rus",
        "queries": [
            '("Jordanes" OR "Gregory of Tours" OR "Fredegar" OR "Nennius" OR "Geoffrey of Monmouth") AND (kings OR Goths OR history) AND mediatype:texts',
            '("Burgundians" OR "Arpad" OR "Magyar" OR "Primary Chronicle" OR "Nestor" OR "Piast") AND (history OR chronicle OR kings) AND mediatype:texts',
        ],
        "patterns": [
            r"\bJapheth\b",
            r"\bGog\b",
            r"\bMagog\b",
            r"\bGoths?\b",
            r"\bBurgund(?:ian|ians|y)?\b",
            r"\bWoden\b",
            r"\bBrutus\b",
            r"\bArpad\b",
        ],
    },
    "sahel_west_north_africa": {
        "label": "Sahel, West Africa & Amazigh",
        "bridge_focus": "Ibn Khaldun Berbers, Ghana/Kaya Magan/Tunka Manin, Mali/Sundiata, Songhai, Kano/Rumfa",
        "queries": [
            '("Ibn Khaldun" AND ("Berbers" OR "Berbères")) AND mediatype:texts',
            '("Tarikh" OR "Kano Chronicle" OR "Ghana" OR "Songhai" OR "Bornu" OR "Timbuktu" OR "Sundiata") AND (history OR chronicle OR kings) AND mediatype:texts',
        ],
        "patterns": [
            r"\bBerber\b",
            r"\bGhana\b",
            r"\bMali\b",
            r"\bSonghai\b",
            r"\bKano\b",
            r"\bBornu\b",
            r"\bTimbuktu\b",
            r"\bHam\b",
        ],
    },
    "india_south_asia": {
        "label": "India & South Asia Chronicles",
        "bridge_focus": "Pargiter Puranas, Solar/Lunar Dynasties, Manu, Kalhana Rajatarangini, Mahavamsa",
        "queries": [
            '("Pargiter" OR "Vishnu Purana" OR "Rajatarangini" OR "Mahavamsa") AND (dynasty OR kings OR genealogy OR chronicle) AND mediatype:texts',
            '("Suryavansha" OR "Chandravansha" OR "Harivamsa" OR "Indian Historical Tradition") AND (kings OR dynasty) AND mediatype:texts',
        ],
        "patterns": [
            r"\bManu\b",
            r"\bIkshvaku\b",
            r"\bBharata\b",
            r"\bPurana\b",
            r"\bKashmir\b",
            r"\bSolar\b",
            r"\bLunar\b",
            r"\bNoah\b",
        ],
    },
    "east_southeast_asia": {
        "label": "East & Southeast Asia Chronicles",
        "bridge_focus": "Sima Qian/Shiji, Kojiki/Nihongi, Samguk Sagi, Javanese Pararaton/Majapahit, Glass Palace Chronicle",
        "queries": [
            '("Sima Qian" OR "Shiji" OR "Bamboo Annals" OR "Kojiki" OR "Nihongi") AND (dynasty OR emperor OR chronicle) AND mediatype:texts',
            '("Majapahit" OR "Java" OR "Burma" OR "Malay Annals" OR "Korea") AND (chronicle OR kings OR dynasty) AND mediatype:texts',
        ],
        "patterns": [
            r"\bDynasty\b",
            r"\bEmperor\b",
            r"\bKojiki\b",
            r"\bNihongi\b",
            r"\bJava\b",
            r"\bMajapahit\b",
            r"\bKorea\b",
            r"\bChronicle\b",
        ],
    },
    "americas_pacific_origins": {
        "label": "Americas & Pacific Origins",
        "bridge_focus": "Polynesian Fornander/Tregear, Andean Garcilaso/Poma, Mesoamerican Sahagun/Ixtlilxochitl/Popol Vuh",
        "queries": [
            '("Fornander" "Polynesian Race" OR "Tregear" OR "Polynesian Society") AND (genealogy OR origin OR traditions) AND mediatype:texts',
            '("Popol Vuh" OR "Sahagun" OR "Garcilaso de la Vega" OR "Ixtlilxochitl" OR "Mexican" "Antiquities") AND (kings OR flood OR origin OR history) AND mediatype:texts',
        ],
        "patterns": [
            r"\bNoah\b",
            r"\bFlood\b",
            r"\bDeluge\b",
            r"\bPolynesi(?:a|an)?\b",
            r"\bInca\b",
            r"\bToltec\b",
            r"\bGenealog(?:y|ies)\b",
            r"\bOrigin\b",
        ],
    },
}


def _ssl_context():
    return ssl.create_default_context()


def _http_get(url: str, timeout: int = 25, retries: int = 2) -> bytes:
    last_err = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout, context=_ssl_context()) as resp:
                return resp.read()
        except Exception as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(1.0 + attempt)
    raise last_err


def _http_get_json(url: str, timeout: int = 25) -> dict:
    raw = _http_get(url, timeout=timeout)
    return json.loads(raw.decode("utf-8", errors="replace"))


def _safe_filename(name: str) -> str:
    clean = re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("._")
    return clean[:110] or "document"


def load_surname_identifiers() -> set[str]:
    if not SURNAME_CATALOG_PATH.exists():
        return set()
    try:
        data = json.loads(SURNAME_CATALOG_PATH.read_text(encoding="utf-8"))
        return {d.get("identifier") for d in data.get("documents", []) if d.get("identifier")}
    except Exception:
        return set()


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
        "by_domain": {k: 0 for k in DOMAIN_CONFIG},
        "documents": [],
    }


def save_catalog(catalog: dict):
    SOURCES_HARVEST_DIR.mkdir(parents=True, exist_ok=True)
    WEB_CATALOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    docs = catalog.get("documents", [])[:MAX_TOTAL_DOCS]
    catalog["documents"] = docs
    catalog["max_docs"] = MAX_TOTAL_DOCS
    catalog["total_docs"] = len(docs)
    counts = {k: 0 for k in DOMAIN_CONFIG}
    for d in docs:
        dk = d.get("domain")
        if dk in counts:
            counts[dk] += 1
    catalog["by_domain"] = counts
    catalog["updated_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    payload = json.dumps(catalog, indent=2, ensure_ascii=False)
    WEB_CATALOG_PATH.write_text(payload, encoding="utf-8")
    HARVEST_MANIFEST_PATH.write_text(payload, encoding="utf-8")


def search_archive_org(query: str, rows: int = 50) -> list[dict]:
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
    """Select cleanest full-text OCR (<12 MB) or compact PDF (<10 MB) from IA metadata."""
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
            if size <= 12 * 1024 * 1024:
                txt_candidates.append((0, size, name, "txt"))
        elif lname.endswith(".txt") and not lname.endswith("_meta.txt"):
            if size <= 12 * 1024 * 1024:
                txt_candidates.append((1, size, name, "txt"))
        elif lname.endswith("_hocr_searchtext.txt.gz"):
            if size <= 10 * 1024 * 1024:
                txt_candidates.append((2, size, name, "txt.gz"))
        elif lname.endswith(".pdf") and ("text" in fmt or "pdf" in fmt):
            if size <= 10 * 1024 * 1024:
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


def analyze_text(text: str, domain_key: str) -> dict:
    pats = DOMAIN_CONFIG[domain_key]["patterns"]
    all_matches = []
    for p in pats:
        for m in re.finditer(p, text[:700000], flags=re.IGNORECASE):
            all_matches.append((m.start(), m.end(), m.group(0)))
    all_matches.sort(key=lambda x: x[0])

    excerpts = []
    seen_buckets = set()
    for s, e, _ in all_matches:
        bucket = s // 700
        if bucket in seen_buckets:
            continue
        seen_buckets.add(bucket)
        lo = max(0, s - 100)
        hi = min(len(text), e + 135)
        snippet = re.sub(r"\s+", " ", text[lo:hi]).strip()
        if snippet:
            excerpts.append(snippet)
        if len(excerpts) >= 3:
            break

    cross_hits = {}
    for dk, cfg in DOMAIN_CONFIG.items():
        cnt = 0
        for p in cfg["patterns"][:2]:
            cnt += len(re.findall(p, text[:350000], flags=re.IGNORECASE))
        if cnt > 0:
            cross_hits[dk] = cnt

    years = sorted(set(re.findall(r"\b(1[0-9]{3}|[5-9][0-9]{2})\b", " ".join(excerpts))))
    return {
        "mention_count": len(all_matches),
        "cross_domain_hits": cross_hits,
        "excerpts": excerpts,
        "extracted_years": years[:8],
    }


def download_and_parse_item(item: dict, domain_key: str) -> dict | None:
    ident = item.get("identifier")
    if not ident:
        return None
    meta = _http_get_json(f"https://archive.org/metadata/{urllib.parse.quote(ident)}", timeout=25)
    files = meta.get("files") or []
    pick = choose_best_file(files)
    if not pick:
        return None
    filename, kind, _size = pick
    dl_url = f"https://archive.org/download/{urllib.parse.quote(ident)}/{urllib.parse.quote(filename)}"
    raw_bytes = _http_get(dl_url, timeout=45)
    if len(raw_bytes) < 512:
        return None

    domain_dir = SOURCES_HARVEST_DIR / domain_key
    domain_dir.mkdir(parents=True, exist_ok=True)
    safe_id = _safe_filename(ident)

    text_content = ""
    if kind == "txt.gz":
        with gzip.GzipFile(fileobj=io.BytesIO(raw_bytes)) as gz:
            text_content = gz.read().decode("utf-8", errors="replace")
        local_name = f"{safe_id}.txt"
        (domain_dir / local_name).write_text(text_content, encoding="utf-8")
        disk_bytes = len(text_content.encode("utf-8"))
    elif kind == "txt":
        text_content = raw_bytes.decode("utf-8", errors="replace")
        local_name = f"{safe_id}.txt"
        (domain_dir / local_name).write_text(text_content, encoding="utf-8")
        disk_bytes = len(raw_bytes)
    else:
        local_name = f"{safe_id}.pdf"
        (domain_dir / local_name).write_bytes(raw_bytes)
        disk_bytes = len(raw_bytes)

    if not text_content and kind == "pdf":
        analysis = {
            "mention_count": 0,
            "cross_domain_hits": {},
            "excerpts": [f"PDF archived ({disk_bytes:,} bytes): {item.get('title', ident)}"],
            "extracted_years": [],
        }
    else:
        analysis = analyze_text(text_content, domain_key)
        if analysis["mention_count"] == 0:
            # Skip OCR files with zero relevant terms
            try:
                (domain_dir / local_name).unlink(missing_ok=True)
            except Exception:
                pass
            return None

    creator = item.get("creator")
    if isinstance(creator, list):
        creator = ", ".join(str(c) for c in creator[:3])
    lang = item.get("language")
    if isinstance(lang, list):
        lang = ", ".join(str(l) for l in lang[:3])

    rel_path = f"sources/biblical_research_harvest/{domain_key}/{local_name}"
    return {
        "identifier": ident,
        "domain": domain_key,
        "domain_label": DOMAIN_CONFIG[domain_key]["label"],
        "title": str(item.get("title") or ident).strip(),
        "creator": str(creator or "Unknown / Historical Archive"),
        "year": str(item.get("year") or ""),
        "language": str(lang or "en"),
        "downloads": int(item.get("downloads") or 0),
        "file_type": "pdf" if kind == "pdf" else "txt",
        "local_path": rel_path,
        "size_bytes": disk_bytes,
        "archive_url": f"https://archive.org/details/{ident}",
        "source_file_name": filename,
        "mention_count": analysis["mention_count"],
        "cross_domain_hits": analysis["cross_domain_hits"],
        "extracted_years": analysis["extracted_years"],
        "excerpts": analysis["excerpts"],
        "harvested_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


def run_harvest(
    domain: str = "all",
    max_total: int = MAX_TOTAL_DOCS,
    per_domain: int = DEFAULT_PER_DOMAIN,
    custom_query: str = "",
    workers: int = 4,
) -> dict:
    effective_cap = min(int(max_total), MAX_TOTAL_DOCS)
    catalog = load_catalog()
    existing_ids = {d.get("identifier") for d in catalog.get("documents", []) if d.get("identifier")}
    existing_ids |= load_surname_identifiers()
    lock = threading.Lock()

    targets = list(DOMAIN_CONFIG.keys()) if domain == "all" else [domain]
    added = []
    errors = []

    for dk in targets:
        if dk not in DOMAIN_CONFIG:
            errors.append(f"Unknown domain: {dk}")
            continue
        with lock:
            if len(catalog["documents"]) >= effective_cap:
                break
            current_for_dom = sum(1 for d in catalog["documents"] if d.get("domain") == dk)
        if current_for_dom >= per_domain:
            continue

        cfg = DOMAIN_CONFIG[dk]
        queries = [custom_query.strip()] + cfg["queries"] if custom_query.strip() else list(cfg["queries"])

        candidate_items = []
        seen_batch = set()
        for q in queries:
            try:
                hits = search_archive_org(q, rows=55)
            except Exception as exc:
                errors.append(f"{dk} search error: {exc}")
                continue
            for item in hits:
                ident = item.get("identifier")
                if not ident or ident in existing_ids or ident in seen_batch:
                    continue
                seen_batch.add(ident)
                candidate_items.append(item)

        # Fetch in small batches concurrently so we don't exceed per_domain or effective_cap
        idx = 0
        while idx < len(candidate_items):
            with lock:
                need_global = effective_cap - len(catalog["documents"])
                need_dom = per_domain - sum(1 for d in catalog["documents"] if d.get("domain") == dk)
                need = min(need_global, need_dom)
            if need <= 0:
                break
            batch = candidate_items[idx : idx + max(need, workers)]
            idx += len(batch)

            with ThreadPoolExecutor(max_workers=workers) as pool:
                future_map = {pool.submit(download_and_parse_item, item, dk): item for item in batch}
                for fut in as_completed(future_map):
                    item = future_map[fut]
                    ident = item.get("identifier")
                    try:
                        doc = fut.result()
                    except Exception as exc:
                        errors.append(f"{dk}/{ident}: {exc}")
                        continue
                    if not doc:
                        continue
                    with lock:
                        if len(catalog["documents"]) >= effective_cap or sum(1 for d in catalog["documents"] if d.get("domain") == dk) >= per_domain or ident in existing_ids:
                            try:
                                (ROOT / doc["local_path"]).unlink(missing_ok=True)
                            except Exception:
                                pass
                            continue
                        existing_ids.add(ident)
                        catalog["documents"].append(doc)
                        added.append(doc)

        save_catalog(catalog)
        print(f"  [{dk}] total={len(catalog['documents'])}/{effective_cap} (domain={sum(1 for d in catalog['documents'] if d.get('domain') == dk)}/{per_domain})")

    save_catalog(catalog)
    return {
        "ok": True,
        "added_count": len(added),
        "total_docs": catalog["total_docs"],
        "max_docs": MAX_TOTAL_DOCS,
        "by_domain": catalog["by_domain"],
        "added": added,
        "errors": errors[:25],
    }


def main():
    parser = argparse.ArgumentParser(description="Automated 250-Doc Biblical & Gap-Bridging Research Harvester")
    parser.add_argument("--domain", default="all", help="Domain key or 'all'")
    parser.add_argument("--max-total", type=int, default=MAX_TOTAL_DOCS, help="Maximum total docs (capped at 250)")
    parser.add_argument("--per-domain", type=int, default=DEFAULT_PER_DOMAIN, help="Max docs per domain")
    parser.add_argument("--query", default="", help="Optional custom Internet Archive query")
    parser.add_argument("--workers", type=int, default=4, help="Concurrent download workers")
    args = parser.parse_args()

    res = run_harvest(
        domain=args.domain,
        max_total=min(args.max_total, MAX_TOTAL_DOCS),
        per_domain=args.per_domain,
        custom_query=args.query,
        workers=max(1, min(args.workers, 6)),
    )
    print(
        f"Biblical Harvest finished: +{res['added_count']} added -> "
        f"{res['total_docs']}/{res['max_docs']} total docs in sources/biblical_research_harvest/"
    )
    print("Counts by domain:", res["by_domain"])
    if res["errors"]:
        print("Sample warnings:", res["errors"][:5])


if __name__ == "__main__":
    main()
