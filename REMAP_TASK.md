# Task: fix sutta numbering mismatches, then align
Each line of your batch: `THAN_UID CANDIDATE_SC_UID old_score new_score` (a script guessed that Thanissaro's sutta THAN_UID is really SuttaCentral's CANDIDATE; often off by one, but the guess can be wrong).
For each line:
1. Read /workspace/repo/data/inputs/THAN_UID.json (Thanissaro's text) and check the Sujato English for the candidate and its neighbours, e.g. `grep -h '"CANDIDATE:' -r /workspace/repo/data/bilara/translation/en/sujato/sutta | head -30` (try ±1, ±2 too). Decide which SC sutta Thanissaro's text actually translates (same content). If the current mapping is already correct, skip it.
2. If remapping: `python3 -I /workspace/repo/scripts/remap.py THAN_UID CORRECT_SC_UID` (it rewrites the input's segments and deletes any stale alignment).
3. Then align it exactly as described in /workspace/repo/AGENT_TASK.md (output file stays /workspace/repo/data/align/THAN_UID.json; segment ids will be the new SC ids), and run check.py.
Also append a line `THAN_UID -> CORRECT_SC_UID` (or `THAN_UID ok`) to /workspace/repo/data/remap_log.txt.
Stop starting new items at 02:53 UTC (check `date`). Reply with a one-line summary.
