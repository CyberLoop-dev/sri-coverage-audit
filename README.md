<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,50:0f766e,100:38bdf8&height=170&section=header&text=SRI%20Coverage%20Audit&fontSize=34&fontColor=ffffff&animation=fadeIn" width="100%" alt="SRI Coverage Audit animated header"/>
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=19&pause=900&color=38BDF8&center=true&vCenter=true&width=680&lines=Find+external+assets+missing+integrity+metadata" alt="Animated project tagline"/>
<p><img src="https://img.shields.io/github/license/CyberLoop-dev/sri-coverage-audit"/> <img src="https://img.shields.io/github/languages/top/CyberLoop-dev/sri-coverage-audit"/> <img src="https://img.shields.io/github/stars/CyberLoop-dev/sri-coverage-audit?style=social"/> <img src="https://img.shields.io/github/last-commit/CyberLoop-dev/sri-coverage-audit"/></p>
<img src="assets/mark.svg" width="112" alt="SRI Coverage Audit project mark"/>
</div>

## 🧭 Overview
A read-only Python CLI that scans local HTML files for external script and stylesheet references, then reports missing Subresource Integrity metadata and incomplete `crossorigin` settings. It never fetches referenced URLs.

## ✨ Features
- 🛡️ Finds external `<script src>` and stylesheet `<link href>` references.
- 🔐 Flags external assets without an `integrity` attribute.
- 🧭 Reviews `crossorigin` when integrity metadata is present.
- 📍 Reports file paths and source line numbers.
- 🔒 Scans local HTML only and never contacts referenced hosts.

## 🖥️ Demo
No hosted demo is configured. Run the project locally using the steps below.

## 🚀 Quick Start
1. Install with `python -m pip install -e .`.
2. Run `python -m sri_coverage_audit ./site`.
3. Add `--json` for a machine-readable report.

## 🧰 Tech Stack
- Python 3.10+ standard library
- html.parser, pathlib, argparse

## 🗂️ Folder Structure
- `pyproject.toml`
- `src/sri_coverage_audit/cli.py`
- `tests/`

## 🛣️ Roadmap
- Add more documented edge-case examples.
- Improve machine-readable output and small workflow integrations.

## 🤝 Contributing
Issues and pull requests are welcome. Keep sample data small and document any behavior that changes output.

## 📄 License
MIT. See [LICENSE](LICENSE).
<div align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:38bdf8,50:0f766e,100:111827&height=100&section=footer" width="100%" alt="Animated footer wave"/></div>
