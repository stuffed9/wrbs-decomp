---
name: decomp-parallel
description: Run several decompilation agents at once, one per git worktree (wrbs-decomp-wt1..wtN), each on N queue picks from its own TU; merge their branches as they finish and record the queue at the end.
disable-model-invocation: true
---

# Parallel decompilation in worktrees

You are the coordinator: you pick the work, start one agent per worktree, merge each branch when its agent reports, and update `decompilation_queue.md` once at the end.
The agents decompile; they never touch the queue.

Arguments: the number of agents (default: every free worktree) and N, the functions per agent (default 4).
Run every command from `wrbs-decomp` with `../venv/Scripts/python.exe` and `../venv/Scripts/ninja.exe`.

## 1. Prepare the worktrees

1. `git status` in the main tree must be clean, on `main`.
2. `git worktree list` shows the worktrees `../wrbs-decomp-wt1`, `../wrbs-decomp-wt2`... on branches `wt/wt1`, `wt/wt2`...
   If there are fewer than the agents you need, create them with `tools/setup_worktree.py wt6 ...` (see its docstring).
3. For each worktree you will use: check that its tree is clean and that `git log main..wt/<name>` is empty (its work is merged), then `git -C ../wrbs-decomp-<name> merge --ff-only main`.
   Never reset or delete a worktree's unmerged commits: ask the user.

## 2. Pick the work

1. `tools/decomp_queue.py refresh` in the main tree.
2. Walk `tools/decomp_queue.py show` from the top and take the units of its rows in that order, one unit per agent, until you have enough.
   Skip a unit that another running agent has, and prefer units that don't include each other's own headers (`wr/<unit>.h`).
   Shared headers like `jetski.h` can't be avoided and are fine: agents may edit them, and you resolve conflicts at merge time.
3. For each unit, its picks are the first N rows of `tools/decomp_queue.py show --unit <unit>` (a group counts as one pick and comes whole).
   When a unit has fewer than N pickable rows, give the same agent a second small unit to do after the first (wrMain then wrMemCard worked well).

Don't give an agent a whole TU: big TUs then run for 45 minutes on shallow attempts and skip the queue's order.

## 3. Start the agents

Start one background agent per worktree with the Agent tool, `subagent_type: general-purpose`, `model: opus` (or what the user asked), and the prompt below with the blanks filled.
The agents run inside a worktree, so they have a different Claude memory dir: the prompt must tell them to read the user's memories.

```
You are one of several agents decompiling Wave Race: Blue Storm (GameCube) in parallel, each in its own git worktree. Your TU is **<unit>** (`src/<unit>.c`).

Your worktree: `C:/Users/USER/Coding/Wave Race decomp/wrbs-decomp-<name>` (branch `wt/<name>`, up to date with main). Do ALL work there, using absolute paths or `cd` into it in each shell command. Never touch `C:/Users/USER/Coding/Wave Race decomp/wrbs-decomp` (the main tree) or the other worktrees, and don't run ninja anywhere but your worktree. Build with `../venv/Scripts/ninja.exe` and run tools with `../venv/Scripts/python.exe` from inside your worktree.

Before starting:
1. Read `C:/Users/USER/Coding/Wave Race decomp/CLAUDE.md` and your worktree's `CLAUDE.md` (all of it) and `docs/matching-notes.md`.
2. Read the user's memories, which you don't get by default: `C:/Users/USER/.claude/projects/c--Users-USER-Coding-Wave-Race-decomp-wrbs-decomp/memory/MEMORY.md` and every file it links to in that directory. Follow them. (The rules about branches and the queue are handled by the coordinator: you commit on your worktree branch.)
3. Invoke the `decompile` skill with these functions as its target and follow its loop.

Your functions, in this order: <fn1>, <fn2>, ... Read each function's `TODO` first so you don't repeat what was tried. Give each a fair try; when one stalls with no new idea, update its `TODO` and go to the next. When a fix may also fix other functions of the TU (the same snippet, the same kind of difference, a `TODO` naming the same symptom), try it on them too and report them apart from your list. Recording new MWCC patterns in `docs/matching/` is fine, as the skill says.

<leads: a finding from an agent of this session that may apply here, with the docs/matching/ note that records it; or nothing>

Practical tips from earlier agents:
- With several agents compiling at once, `tools/rewrite_search.py` can crash in its parallel compile step; pass `-j 6` if it does.
  `tools/mwcc_whatif.py` uses every CPU by default: pass it `-j 6` too, and expect `--greedy` to take minutes on a large function.
- Don't use `sed -i` on sources (it turns CRLF files into LF); write a Python script file for scripted edits and check `git diff --stat`.
- Don't use `git stash`: the stash is shared by all worktrees. Copy a file to `build/scratchpad/` instead.

Rules:
- Do NOT update `decompilation_queue.md` and do NOT run `tools/decomp_queue.py record/refresh`. The coordinator updates the queue after merging.
- When finished, make sure the full build passes and nothing that matched before regresses, then commit your work on `wt/<name>` (commit message ending with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`). Don't merge, push, or switch branches.
- Your final report must include: the commit hash; for every function you tried, its unit and result as one of matched / improved / stuck / data-blocked, with the before and after wrong-line counts (symbol names masked) and a one-line note of the kind the queue's `note` column uses (e.g. "registers only"); any Ghidra renames (address, old name, new name); hard calls the user should know about.
- In the report, list every spelling you kept mainly because it lowered the count, each with: the line as committed, the plain spelling you would write without the score, the count with each, and the evidence for the kept one beyond the score (or "none"). Examples: an assignment in a condition, a new local or helper, a statement or declaration order with no other reason, `x = x + c` for `x += c`, a cast, `PAD_STACK`. If there are none, say so. A spelling with no evidence beyond the score that reads worse than the plain one is a fakematch: commit the plain one and leave a `TODO` instead.
```

Say nothing else about scope: not which units the other agents have, not to avoid other files or shared headers.
The agent may edit any file its functions need; conflicts that this causes are the coordinator's to resolve at merge time.

Then tell the user which unit and functions each worktree has.

While the agents run, the user may ask you to work on a unit yourself: use the main tree, pick a unit no agent has, and commit before the next merge so the tree is clean.

## 4. Merge each agent as it reports

A notification that an agent "is waiting on its own background work" is not its report: wait for the hand-back message.
When the report arrives:

1. Read its hard calls and its list of spellings kept for the score against `CLAUDE.md` (Fakematches, comment markers) before merging, and pass that list on to the user with the plain alternatives.
   Things that came up before: `x = cond ? x : y`, a variable modified twice in one statement, an assignment nested in a ternary or in arithmetic, a pointless cast, an invented helper or local with no evidence beyond the score, `PAD_STACK` or `u8 _[n]` (allowed, but report them).
   Merge anyway unless something breaks a rule outright, and tell the user what to decide; revert on main only what the user asks.
2. `git diff --stat main...wt/<name>` shows every file the branch changed; note the ones outside its unit for the user.
3. `git merge --no-edit wt/<name>`, then `../venv/Scripts/ninja.exe` and check that it passes.
   Conflicts are yours to fix, wherever they are (shared headers, other TUs, `config/GWRE01/symbols.txt`, `configure.py`, `docs/matching/` notes): keep both sides' intent, then build and check with `tools/score_unit.py` that the units on both sides still score as their branches did.
4. `git stash list`: an agent may have left an entry despite the tip; check what it holds and tell the user, don't drop it without asking.
5. Report to the user: the per-function table, the notes added, the files changed outside the unit, Ghidra renames, the hard calls, and which worktrees are free.
6. Keep the agent's per-function results for step 5.

When the user asks for another agent on a free worktree, go back to step 1.3 and 2 for that one worktree (fast-forward it to the new main first).

## 5. Record the queue at the end

After the last merge:

1. `tools/decomp_queue.py refresh`: it removes the functions that match now; mention them.
2. Record every other function that was tried, by you or an agent, with the agent's status and note.
   Write the commands to a script in `build/scratchpad/` and run it, one `record` per function, with `UNIT:FUNCTION` names:
   `tools/decomp_queue.py record improved wrStatus:UpdateHeadIconGridAnim --note "see TODO"`.
   A function whose count went up from a change kept under "The count is a guide" is `improved` with a note saying what it fixed; one that got worse with no idea left is `stuck`.
3. `tools/decomp_queue.py refresh` once more, then commit `decompilation_queue.md` alone: `Queue session: <k> TUs in parallel worktrees`, listing the units and the counts of matched, improved and stuck.
