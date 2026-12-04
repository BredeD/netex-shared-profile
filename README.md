# Shared NeTEx profile documentation

A proposal and working demo for **one shared NeTEx profile documentation**, maintained together in one place and extended to more countries one by one.

**Status: draft for discussion.** This is not an agreed profile. The demo uses descriptions, element cardinalities and examples from the Nordic NeTEx documentation and ontology as a working starting point, because that material was available in machine-readable form. We expect the shared profile to differ from today's Nordic profile.

## View the page

Open the published page on GitHub Pages: `https://breded.github.io/netex-shared-profile/`

The page has three tabs:

- **Overview** — the idea for decision makers: why one shared documentation, what changes for a country, how it is run, roadmap and the decisions we need.
- **Explorer** — a working demo. Pick use cases and country layers; the page shows the relevant documentation, examples, XSD locations and ontology links.
- **Technical design** — for developers and standards experts: layers and inheritance, repository structure, file formats, build, versioning and migration.

## What is in this repository

| Path | What it is |
|---|---|
| `index.html` | The page (single file, no build step needed to view it) |
| `data/profile-index.json` | The data the page reads: use cases, country layers, objects |
| `data/source-extract.json` | Raw extract from the trusted sources |
| `scripts/sync_references.sh` | Clones the trusted sources into `_references/` |
| `scripts/extract_sources.py` | Reads `_references/` and writes `data/source-extract.json` |
| `scripts/build_index.py` | Combines use cases and country layers with the extract into `data/profile-index.json` |
| `CLAUDE.md` | Briefing for AI assistants working in this repository |
| `SOURCES.md` | Trusted and rejected sources |

## Rebuild the data

```bash
./scripts/sync_references.sh
python3 scripts/extract_sources.py
python3 scripts/build_index.py
```

To view locally, run `python3 -m http.server` in the repository root and open `http://localhost:8000`. Opening `index.html` directly from disk does not work, because the page loads its data file.

## Contributing

Comments and proposals are welcome as GitHub issues. Changes go through pull requests on a `feat/…` or `fix/…` branch; nothing is committed directly to `main`.

## Sources

- [TransmodelEcosystem/NeTEx](https://github.com/TransmodelEcosystem/NeTEx) — NeTEx XSD (CEN)
- [entur/nordic-netex-documentation](https://github.com/entur/nordic-netex-documentation) — object descriptions, guides, examples
- [entur/nordic-netex-ontology](https://github.com/entur/nordic-netex-ontology) — profile scope, element cardinalities, Transmodel alignment, SIRI links

NeTEx is published by CEN. This documentation explains how to use it day to day; the formal CEN specification remains the reference for tenders and regulatory filings.
