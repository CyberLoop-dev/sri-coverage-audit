from __future__ import annotations

import argparse
import json
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

def external(url: str) -> bool:
    value = url.strip().lower()
    return value.startswith("https://") or value.startswith("http://") or value.startswith("//")

class AssetParser(HTMLParser):
    def __init__(self, file: Path):
        super().__init__(convert_charrefs=True)
        self.file = file
        self.findings: list[dict[str, object]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key.lower(): (value or "") for key, value in attrs}
        url = ""
        kind = ""
        if tag.lower() == "script" and data.get("src"):
            url, kind = data["src"], "script"
        elif tag.lower() == "link" and data.get("href") and "stylesheet" in data.get("rel", "").lower().split():
            url, kind = data["href"], "stylesheet"
        if not url or not external(url):
            return
        integrity = data.get("integrity", "").strip()
        crossorigin = data.get("crossorigin", "").strip().lower()
        if "crossorigin" in data and not crossorigin:
            crossorigin = "anonymous"
        if not integrity:
            status = "missing-integrity"
            detail = "External asset has no integrity attribute."
        elif crossorigin not in {"anonymous", "use-credentials"}:
            status = "review-crossorigin"
            detail = "Integrity is present; set an explicit crossorigin mode for cross-origin SRI."
        else:
            status = "covered"
            detail = "Integrity and crossorigin attributes are present."
        self.findings.append({"file": str(self.file), "line": self.getpos()[0], "kind": kind, "url": url, "status": status, "detail": detail})

def scan(root: Path) -> list[dict[str, object]]:
    root = root.resolve(strict=True)
    findings = []
    for file in sorted(root.rglob("*.html")):
        if file.is_symlink() or not file.is_file():
            continue
        parser = AssetParser(file.relative_to(root))
        parser.feed(file.read_text(encoding="utf-8", errors="replace"))
        findings.extend(parser.findings)
    return findings

def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit local HTML for external scripts and stylesheets missing SRI.")
    parser.add_argument("root", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        findings = scan(args.root)
    except OSError as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(findings, indent=2))
    else:
        for item in findings:
            print(f"{item['status']:20} {item['file']}:{item['line']} [{item['kind']}] {item['url']}")
        print(f"\n{len(findings)} external asset references checked")
    return 1 if any(item["status"] != "covered" for item in findings) else 0

if __name__ == "__main__":
    raise SystemExit(main())
