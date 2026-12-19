# Ṭhānissaro Bhikkhu's suttas, word-aligned to the Pāli

Open `site/index.html`. Each page shows Ṭhānissaro Bhikkhu's translation (dhammatalks.org) beside the Pāli (Mahāsaṅgīti edition, SuttaCentral bilara-data); hovering a dotted word highlights its counterpart.

## Pipeline
1. `scripts/crawl.py` – download Ṭhānissaro's sutta pages to `data/thanissaro_html/`
2. clone bilara-data (`root/pli/ms/sutta`, `translation/en/sujato/sutta`) to `data/bilara/` (sparse, branch `published`)
3. `scripts/prep.py` – extract text and pair each page with its Pāli segments → `data/inputs/<uid>.json`, `data/index.json`
4. Alignments (written by Claude agents, see `AGENT_TASK*.md`, `REMAP_TASK*.md`) → `data/align/<uid>.json` (long suttas in `data/align/parts/`)
5. `scripts/check.py <file>` – validate an alignment; `scripts/remap.py THAN_UID SC_UID` – re-point a sutta whose numbering differs from SuttaCentral's (decisions in `data/remap_log.txt`)
6. `scripts/render.py` – build `site/`

Sujato's segment translations were used as a guide for alignment; they are not displayed.
