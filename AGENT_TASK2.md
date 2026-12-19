# Pass 2: word-align Thanissaro's English to the Pali (Sujato segmentation as guide)

Your batch file has one work item per line: `UID PART PARA_START PARA_END WORDS`. Do every item, in order. There is no deadline; keep going until the batch is done.

For each item:
1. Read `/workspace/repo/data/inputs/<UID>.json`:
   - `thanissaro`: list of Thanissaro paragraphs (0-indexed)
   - `segments`: `[segment_id, pali_text, sujato_english]`, the Pali in order with Sujato's segment translation.
   Big files: read only what you need (e.g. with python3 -I -c to print the paragraph range, and the segments that correspond to it).
2. Which paragraphs:
   - PART = `all`: align the whole sutta, write `/workspace/repo/data/align/<UID>.json`.
   - PART = `partNN`: align ONLY paragraphs PARA_START..PARA_END inclusive, write `/workspace/repo/data/align/parts/<UID>__<PART>.json`. Pick out the Pali segments that correspond to those paragraphs (neighbouring parts are done by other agents; a segment may be shared at a boundary, that's fine).
   - PART = `fix`: the existing `/workspace/repo/data/align/<UID>.json` fails `check.py`; run it, fix the reported problems in place.
3. Format (compact JSON, one write per file):
```
{"uid":"mn1","units":[{"seg":["mn1:1.1"],"en":"I have heard that on one occasion","pairs":[["I have heard","sutaṁ"],["on one occasion","ekaṁ samayaṁ"]]}, ...]}
```
   - `units` in reading order. `en` = Thanissaro text copied VERBATIM (exact substring of ONE paragraph, including his punctuation/quotes) that renders the Pali segment(s) in `seg` (one or several consecutive ids; group when he merges/reorders). Prefer one unit per Pali segment or sentence; don't make huge units.
   - Skip pure intro/commentary/notes paragraphs and "* * *".
   - Thanissaro abbreviates with "…" and the Pali with "…pe…": align only what exists on both sides; where he writes out a passage the Pali abbreviates, you may pair his sentence with the abbreviating segment if it contains the matching words, else skip it.
   - `pairs`: [english_substring, pali_substring] for as many content words/phrases as possible (nouns, verbs, adjectives, names, numbers, key particles/negations). english_substring must occur verbatim in `en`; pali_substring must occur verbatim in the concatenated Pali of the unit's segments (exact diacritics, ṁ not ṃ — copy from the input; whole words or a short phrase; no edge punctuation). Pair each English word with the Pali word it actually translates (use your Pali knowledge and Sujato's rendering). Accuracy over quantity: drop a pair if unsure.
4. Run `python3 -I /workspace/repo/scripts/check.py <file>` (exits non-zero on problems). Fix all problems.
5. If Thanissaro's text is clearly a DIFFERENT sutta from the Pali, write `{"uid":"<UID>","units":[],"note":"<what his text is>"}` and move on.

For long, repetitive passages you may build the JSON with a small python3 -I script in your scratchpad, but every pair must be your own judgement; never auto-generate pairs by guessing (e.g. positional matching). Reply at the end with one line: items done / skipped / problems.
