"""Local HTTP Server & Automated Research Harvester API for Ancient World Genealogy Atlas.

Serves the static web app plus CORS-enabled `/api/research/*` endpoints so the UI's
Research tab can trigger `research_harvester.py` (capped at 100 total docs in `sources/`)
and rebuild `data/world_genealogy.json` directly on localhost.
"""

import json
import subprocess
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import research_harvester as rh
import biblical_gap_harvester as bgh


class AtlasResearchHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def _send_json(self, status: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send_json(200, {"ok": True})

    def do_GET(self):
        route = self.path.split("?")[0]
        if route == "/api/research/status":
            cat = rh.load_catalog()
            total = len(cat.get("documents", []))
            self._send_json(
                200,
                {
                    "ok": True,
                    "mode": "local-api",
                    "total_docs": total,
                    "max_docs": rh.MAX_TOTAL_DOCS,
                    "remaining": max(0, rh.MAX_TOTAL_DOCS - total),
                    "by_surname": cat.get("by_surname", {}),
                    "updated_at": cat.get("updated_at"),
                },
            )
            return
        if route == "/api/biblical-research/status":
            cat = bgh.load_catalog()
            total = len(cat.get("documents", []))
            self._send_json(
                200,
                {
                    "ok": True,
                    "mode": "local-api",
                    "total_docs": total,
                    "max_docs": bgh.MAX_TOTAL_DOCS,
                    "remaining": max(0, bgh.MAX_TOTAL_DOCS - total),
                    "by_domain": cat.get("by_domain", {}),
                    "updated_at": cat.get("updated_at"),
                },
            )
            return
        super().do_GET()

    def do_POST(self):
        route = self.path.split("?")[0]
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            body = json.loads(raw.decode("utf-8"))
        except Exception:
            body = {}

        if route == "/api/research/harvest":
            surname = str(body.get("surname") or "all").strip().lower()
            max_new = max(1, min(int(body.get("max_new") or 10), rh.MAX_TOTAL_DOCS))
            custom_query = str(body.get("custom_query") or "")
            cat = rh.load_catalog()
            current_n = len(cat.get("documents", []))
            if current_n >= rh.MAX_TOTAL_DOCS:
                self._send_json(
                    400,
                    {
                        "ok": False,
                        "error": f"Harvest cap reached ({current_n}/{rh.MAX_TOTAL_DOCS} max documents in sources/research_harvest/).",
                        "total_docs": current_n,
                        "max_docs": rh.MAX_TOTAL_DOCS,
                    },
                )
                return
            per_surname = max(1, max_new // 5) if surname == "all" else max_new
            res = rh.run_harvest(
                surname=surname,
                max_total=min(current_n + max_new, rh.MAX_TOTAL_DOCS),
                per_surname=per_surname,
                custom_query=custom_query,
            )
            self._send_json(200, res)
            return

        if route == "/api/biblical-research/harvest":
            domain = str(body.get("domain") or "all").strip().lower()
            max_new = max(1, min(int(body.get("max_new") or 20), bgh.MAX_TOTAL_DOCS))
            custom_query = str(body.get("custom_query") or "")
            cat = bgh.load_catalog()
            current_n = len(cat.get("documents", []))
            if current_n >= bgh.MAX_TOTAL_DOCS:
                self._send_json(
                    400,
                    {
                        "ok": False,
                        "error": f"Biblical harvest cap reached ({current_n}/{bgh.MAX_TOTAL_DOCS} max documents in sources/biblical_research_harvest/).",
                        "total_docs": current_n,
                        "max_docs": bgh.MAX_TOTAL_DOCS,
                    },
                )
                return
            per_domain = max(1, max_new // len(bgh.DOMAIN_CONFIG)) if domain == "all" else max_new
            res = bgh.run_harvest(
                domain=domain,
                max_total=min(current_n + max_new, bgh.MAX_TOTAL_DOCS),
                per_domain=per_domain,
                custom_query=custom_query,
            )
            self._send_json(200, res)
            return

        if route == "/api/research/rebuild":
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "build_dataset.py")],
                cwd=str(ROOT),
                capture_output=True,
                text=True,
            )
            self._send_json(
                200 if proc.returncode == 0 else 500,
                {"ok": proc.returncode == 0, "returncode": proc.returncode, "stdout": proc.stdout[-4000:], "stderr": proc.stderr[-2000:]},
            )
            return

        self._send_json(404, {"ok": False, "error": f"Unknown API endpoint: {route}"})


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    server = ThreadingHTTPServer(("127.0.0.1", port), AtlasResearchHandler)
    print(f"Ancient World Genealogy Atlas + Research Harvester Server running at http://127.0.0.1:{port}/")
    server.serve_forever()


if __name__ == "__main__":
    main()
