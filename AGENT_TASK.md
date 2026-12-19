# Task: word-align Thanissaro's English to the Pali (using Sujato's segmentation as guide)

HARD DEADLINE: stop starting new suttas at 02:52 UTC (check with `date`). Finish the file you are on, then reply with a one-line count.

Your batch file lists sutta uids (smallest first). For each uid, in order:
1. Read `/workspace/repo/data/inputs/<uid>.json`. It has:
   - `thanissaro`: list of Thanissaro paragraphs (his translation; may include a short intro line or "* * *" — skip pure intro/commentary lines)
   - `segments`: list of `[segment_id, pali_text, sujato_english]` — Pali segmented (Sujato's English is aligned to each Pali segment; use it to understand which Pali matches which part of Thanissaro).
2. Write `/workspace/repo/data/align/<uid>.json` (use the Write tool, one file per sutta, compact JSON, no indentation):
```
{"uid":"mn1","units":[{"seg":["mn1:1.1"],"en":"I have heard that on one occasion","pairs":[["I have heard","sutaṃ"],["on one occasion","ekaṃ samayaṃ"]]}, ...]}
```
   - `units` in order cover Thanissaro's translation text. Each unit = the Thanissaro text (copied VERBATIM as a contiguous substring of one paragraph) that renders the Pali segment(s) in `seg` (one or several consecutive segment ids; group segments when Thanissaro merges/reorders them). Title/heading segments (`:0.x`) may be paired with his title.
   - Thanissaro abbreviates repetitions with "…" — just align what he has; skip Pali segments he omits.
   - `pairs`: [english_substring, pali_substring] for as many content words/phrases as possible (nouns, verbs, adjectives, names, key particles). english_substring must occur verbatim in `en`; pali_substring must occur verbatim in the concatenated Pali text of the unit's segments (keep diacritics exactly; one or a few Pali words; no punctuation at edges). Accuracy matters: pair English with the Pali word it actually translates (use your Pali knowledge + Sujato's rendering).
3. Validate: `python3 -I /workspace/repo/scripts/check.py /workspace/repo/data/align/<uid>.json` — fix problems if quick (drop bad pairs otherwise).
Don't wait for perfection: throughput across the batch matters, but pairs must be correct. Don't read other files or create scripts that fake alignments. For very long suttas (>4000 words) align them fully anyway if time allows, writing the file once at the end of the sutta.
