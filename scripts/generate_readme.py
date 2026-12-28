#!/usr/bin/env python3
"""Validate the catalogue and render the GitHub README deterministically."""
import argparse
from pathlib import Path
from urllib.parse import urlparse
from datetime import date
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {
    "released": "Available", "beta": "Beta", "in-development": "In development",
    "prototype": "Prototype", "community-reported": "Community report",
    "announced": "Announced", "commercial": "Commercial", "official": "Official",
}
INSTALLATIONS = {
    "internal-flash": "Internal flash",
    "usb-softmod": "USB softmod",
    "usb-config": "USB configuration",
    "amiga-environment": "Amiga environment",
    "uart": "UART / low-level access",
    "external-hardware": "External hardware",
    "case-opening": "Open case",
    "reference": "Reference",
}

def valid_url(url):
    parsed = urlparse(url)
    return parsed.scheme == "https" and bool(parsed.netloc)

def validate(data):
    sections, projects = data["sections"], data["projects"]
    ids = set()
    for p in projects:
        required = {"id", "name", "categories", "url", "status", "installation", "description", "checked"}
        missing = required - p.keys()
        if missing:
            raise ValueError(f"Missing fields: {missing}")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", p["id"]) or p["id"] in ids:
            raise ValueError(f"Invalid or duplicate id: {p['id']}")
        ids.add(p["id"])
        cats = p["categories"]
        if not cats or len(cats) != len(set(cats)) or set(cats) - sections.keys():
            raise ValueError(f"Invalid categories for {p['id']}")
        if p["status"] not in STATUSES or p["installation"] not in INSTALLATIONS:
            raise ValueError(f"Invalid status / installation for {p['id']}")
        if not all(valid_url(url) for url in [p["url"], *p.get("evidence", [])]):
            raise ValueError(f"Invalid HTTPS URL for {p['id']}")
        date.fromisoformat(str(p["checked"]))
    return sections, projects

def render(data):
    sections, projects = validate(data)
    lines = [
        "# awesome-thea1200", "",
        "A community-maintained index of projects, modifications, accessories and resources for Retro Games Ltd.'s **THEA1200**.", "",
        "This list focuses on the 2026 recreation, not the original Commodore Amiga 1200. General Amiga projects are included only when there is documented THEA1200 relevance.", "",
        "Unofficial and independent. Listings are not endorsements or assurances of compatibility, safety or warranty coverage. Back up your own data and consult the project documentation before making changes.", "",
        "## How to read this list", "",
        "**Status** indicates the evidence available, not independent testing by this catalogue. **Installation** describes the primary installation method, not a guarantee of safety. USB softmods can run privileged code; internal flash and physical modifications require particular care.", "",
        "Projects may appear in several sections, but are maintained once in [the YAML catalogue](data/projects.yaml). [Research candidates](CANDIDATES.md) are separate until their relevance is verified. See [contributing](CONTRIBUTING.md).", "",
        "## Contents", "",
    ]
    active = [(key, name) for key, name in sections.items() if any(key in p["categories"] for p in projects)]
    for key, name in active:
        lines.append(f"- [{name}](#{key})")
    lines.extend(["", f"Catalogue: **{len(projects)} unique entries** (including reference and community resources).", ""])
    for key, name in active:
        lines.extend([f'<a id="{key}"></a>', f"## {name}", ""])
        for p in sorted((p for p in projects if key in p["categories"]), key=lambda p: p["name"].casefold()):
            sources = p.get("evidence", [])
            evidence = " " + " ".join(f"[Source {i}]({url})" for i, url in enumerate(sources, 1)) if sources else ""
            lines.append(f"- **[{p['name']}]({p['url']})** — {p['description']} "
                         f"\n  *{STATUSES[p['status']]} · {INSTALLATIONS[p['installation']]} · checked {p['checked']}.*{evidence}")
        lines.append("")
    lines.extend(["## Contributing", "", "New projects, corrections and hardware reports are welcome via issues and pull requests. Please include a primary source and distinguish a tested result from a proposal. See [CONTRIBUTING.md](CONTRIBUTING.md).", ""])
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the README does not match the catalogue")
    args = parser.parse_args()
    data = yaml.safe_load((ROOT / "data/projects.yaml").read_text(encoding="utf-8"))
    rendered = render(data)
    target = ROOT / "README.md"
    if args.check:
        if not target.exists() or target.read_text(encoding="utf-8") != rendered:
            raise SystemExit("README.md is out of date. Run python3 scripts/generate_readme.py")
        print(f"Catalogue validated: {len(data['projects'])} unique entries")
    else:
        target.write_text(rendered, encoding="utf-8")
        print(f"README generated: {len(data['projects'])} unique entries")

if __name__ == "__main__":
    main()
