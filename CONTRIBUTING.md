# Contributing

Help make this a useful, accurate catalogue for Retro Games Ltd.'s THEA1200.

## What belongs here

- Projects with documented relevance to THEA1200, including open-source software, hardware designs, commercial accessories, experiments and useful reference material.
- Announced or experimental projects are welcome when linked to a primary source and clearly labelled.
- General Amiga 1200 projects require evidence of adaptation to or compatibility with the RGL recreation.
- Do not link directly to unofficial bundles of copyrighted games, ROMs or operating system images. Link to project homepages, source code, documentation and authorised downloads.
- Report observed firmware and hardware compatibility, not assumptions. Keep stock firmware and replacement firmware test results separate.
- Disclose relevant commercial affiliations. Do not turn entries into advertising.

## Submit an entry

Open an issue with the project name, URL, evidence, status and a short description, or open a pull request editing `data/projects.yaml`.

Required fields:

- `id`: unique, stable lowercase slug.
- `name`: project name.
- `categories`: one or more keys from the YAML section map.
- `url`: canonical HTTPS project page or documentation.
- `status`: one of the status keys in the generator.
- `installation`: primary installation method from the generator.
- `description`: concise, factual summary including significant limitations.
- `checked`: date the source was checked (YYYY-MM-DD).
- `evidence`: optional list of additional HTTPS sources.
  
If a claim is not verifiable, put it in CANDIDATES.md instead. Never infer a license from a public GitHub repository. License, source availability, versions, firmware support and reversibility may be added to descriptions when supported by evidence.

## Regenerate the README

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python3 scripts/generate_readme.py
python3 scripts/generate_readme.py --check
```

Commit both the catalogue and generated README. Keep new category proposals in a separate issue when practical. The generator checks data structure and URL syntax; it does not test external links or hardware.
