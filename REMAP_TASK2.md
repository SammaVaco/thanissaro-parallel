# Pass 2: verify numbering, fix if wrong, then align

Each line of your batch: `THAN_UID CANDIDATE old_score new_score`. A text-similarity scan or an earlier agent flagged that Thanissaro's text in `/workspace/repo/data/inputs/THAN_UID.json` may not match the Pali paired with it. CANDIDATE is the scan's best guess (`?` = no guess). The guess is often wrong: verify by reading.

For each line:
1. Read Thanissaro's text (`thanissaro`) and the Sujato English in the input's `segments`. If they are the same sutta, it's correct: log `THAN_UID ok`.
2. Otherwise find the right SuttaCentral sutta: check CANDIDATE and neighbours (±1, ±2, ±3; AN/SN numbering often shifts, occasionally by more), e.g. `grep -rh '"an3.62:' /workspace/repo/data/bilara/translation/en/sujato/sutta | head -20`. Search by a distinctive phrase too: `grep -rl 'distinctive words' /workspace/repo/data/bilara/translation/en/sujato/sutta/<collection>`. Then run `python3 -I /workspace/repo/scripts/remap.py THAN_UID CORRECT_SC_UID` and log `THAN_UID -> CORRECT_SC_UID`.
   - If Thanissaro's one text translates several SC suttas, map it to the one it covers most fully, and note it in the log line.
   - If no SC match can be found, log `THAN_UID nomatch <reason>` and write `{"uid":"THAN_UID","units":[],"note":"..."}` to the align file.
3. Unless it's nomatch, align the sutta exactly as described in `/workspace/repo/AGENT_TASK2.md` (PART = `all`). Do this even for `ok` items that have no alignment file with units yet. Output `/workspace/repo/data/align/THAN_UID.json`, then run check.py.
Append log lines to `/workspace/repo/data/remap_log.txt` (shared with other agents; append with `>>`). Reply with one line of counts at the end.
