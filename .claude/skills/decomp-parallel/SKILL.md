---
name: decomp-parallel
description: Run several decompilation agents at once, one per git worktree (wrbs-decomp-wt1..wtN), each on one cause shared by several queued functions, or on one large function; merge their branches as they finish and record the queue at the end.
disable-model-invocation: true
---

# Parallel decompilation in worktrees

You are the coordinator: you pick the work, start one agent per worktree, merge each branch when its agent reports, and update `decompilation_queue.md` once at the end.
The agents decompile; they never touch the queue.

Arguments: the number of agents (default: every free worktree), and the model and effort if the user names them.
Run every command from `wrbs-decomp` with `../venv/Scripts/python.exe` and `../venv/Scripts/ninja.exe`.

## Why by cause

Every queued function has had several attempts, and most are left with one compiler decision that no spelling tried reproduces: a CSE the original didn't do, a copy it kept, a scheduler pick, a frame gap, a parameter's colouring.
A fifth short attempt at such a function rarely finds anything; one rule found for a decision that several functions share fixes all of them.
So each agent gets one cause, with the functions whose `TODO`s show it, or one large function that still has many lines wrong with registers masked.
Functions that are registers-only or frame-only, without a cause that other functions share, wait until an agent finds a rule that applies to them.

## 1. Prepare the worktrees

1. `git status` in the main tree must be clean, on `main`.
2. `git worktree list` shows the worktrees `../wrbs-decomp-wt1`, `../wrbs-decomp-wt2`... on branches `wt/wt1`, `wt/wt2`...
   If there are fewer than the agents you need, create them with `tools/setup_worktree.py wt6 ...` (see its docstring).
3. For each worktree you will use: check that its tree is clean and that `git log main..wt/<name>` is empty (its work is merged), then `git -C ../wrbs-decomp-<name> merge --ff-only main`.
   Never reset or delete a worktree's unmerged commits: ask the user.

## 2. Pick the work

1. `tools/decomp_queue.py refresh` in the main tree.
2. Read every row of `tools/decomp_queue.py show`: its `note`, `kind`, `left` and `group`.
   For the rows whose notes look alike, read their `TODO`s with `tools/show_todos.py UNIT:FUNCTION ...` (or `--group NAME`).
3. Make each assignment one of these:
   - **A cause**: 3 to 6 functions, from any units, whose `TODO`s name the same decision or symptom.
     Look for what `mwcc_whatif.py` named (an IR CSE the original didn't do, a value-numbering copy it kept, a propagation, a scheduler pick), the same frame gap (often a missing inline), the same parameter colouring, or the same code (a shared inline or idiom).
     A note alike is not enough: the `TODO`s must show the same mechanism.
     A shared `mwcc_whatif.py` label alone is not a cause either: reversing that decision often reproduces the asm without being what the original did.
     A cause needs shared code, or the same symptom in the asm or the frame, with or without the label.
     An existing group is a cause and comes whole.
   - **A large function**: one function with a large `left` (about 100 lines or more with registers masked), alone or with a sibling that shares its code.
4. Order the candidates by what a rule would gain: functions times their `left` (or `wrong` for `regs`), and fewer attempts first among equals.
   Two agents may share a unit or a header; you resolve the conflicts at merge time.
   No function goes to two agents.
5. Record each new cause as a group before starting, so that later sessions see it: `tools/decomp_queue.py record keep UNIT:F1 UNIT:F2 ... --no-attempt --group <name>`, with a short kebab-case name for the mechanism (`ir-cse-not-done`, `pose-param-colouring`).
   `keep` and `--no-attempt` leave their status and attempts as they were.

## 3. Start the agents

Start one background agent per worktree with the Agent tool, `subagent_type: general-purpose`, `model: opus` (or what the user asked), with `effort` only if the user asked for one, and the prompt below with the blanks filled.
The agents run inside a worktree, so they have a different Claude memory dir: the prompt must tell them to read the user's memories.

```
You are one of several agents decompiling Wave Race: Blue Storm (GameCube) in parallel, each in its own git worktree. <assignment>

Your worktree: `<root>/wrbs-decomp-<name>` (branch `wt/<name>`, up to date with main). Do ALL work there, using absolute paths or `cd` into it in each shell command. Never touch `<root>/wrbs-decomp` (the main tree) or the other worktrees, and don't run ninja anywhere but your worktree. Build with `../venv/Scripts/ninja.exe` and run tools with `../venv/Scripts/python.exe` from inside your worktree.

Before starting:
1. Read `<root>/CLAUDE.md` and your worktree's `CLAUDE.md` and `docs/matching-notes.md`.
2. Read the user's memories, which you don't get by default: `<memory dir>/MEMORY.md`, the index of the memory files in that directory; open a file it links to when its line bears on what you are doing, and follow them. (The rules about branches and the queue are handled by the coordinator: you commit on your worktree branch.)
3. Invoke the `decompile` skill with your functions as its target and follow its loop.

Every function here has had several attempts: read its `TODO` first (`tools/show_todos.py UNIT:FUNCTION`) and don't repeat what it says was tried. Spellings that are fakematches under CLAUDE.md stay out, however well they score.

<how to work>

When what you find also applies to other functions (the same snippet, the same decision, a `TODO` naming the same symptom), try it on them too and report them apart from your list.

Practical tips from earlier agents:
- To compare spellings or statement orders, use `tools/try_variants.py` (a VARIANTS file, `--decl-orders`, or `--permute-block A B` for every legal order of a block of statements), not a scratch evaluator of your own: it compiles in parallel outside `src/`, caches, scores like `func_diff.py` and `near_misses.py`, takes an old version with `--src` and a part of the function with `--region` (see "Trying variants" in `docs/matching/tools.md`).
- `tools/rewrite_search.py` and `tools/try_variants.py` are safe to run while other agents compile.
  `tools/mwcc_whatif.py` uses every CPU by default: pass it `-j 6` too, and expect `--greedy` to take minutes on a large function.
- Don't use `sed -i` on sources (it turns CRLF files into LF); write a Python script file for scripted edits and check `git diff --stat`.
- Don't use `git stash`: the stash is shared by all worktrees. Copy a file to `build/scratchpad/` instead.
- Before any search over statement orders (a permutation script, `try_variants.py`), run `tools/mwcc_sched.py <unit> <function>`: it tries every order in its model in seconds, with the registers each gives, and each block's `VERDICT` (first) says whether one helps, none does, or it can't tell; compile only its best (`--compile K`).

Rules:
- Do NOT update `decompilation_queue.md` and do NOT run `tools/decomp_queue.py record/refresh`. The coordinator updates the queue after merging.
- When finished, make sure the full build passes and nothing that matched before regresses, then commit your work on `wt/<name>` (commit message ending with `Co-Authored-By: Claude <yourname> <noreply@anthropic.com>`). Don't merge, push, or switch branches.
- Report as the `decompile` skill's "End of turn" says, and add the commit hash and, for every function you tried, its status as one of matched / improved / stuck / data-blocked with a one-line note of the kind the queue's `note` column uses (e.g. "registers only"): the coordinator records the queue from these. <report addition>
```

For every agent:

- `<root>`: the absolute path of the directory that holds `wrbs-decomp` and the worktrees, with forward slashes.
- `<memory dir>`: the absolute path of your own memory directory, as your system prompt gives it, with forward slashes.

For a cause:

- `<assignment>`: `Your work is one cause shared by several functions: **<group>**. <the mechanism in two or three sentences, from the TODOs, with what mwcc_whatif or mwcc_explain said>. The functions, with their queue notes: <UNIT:FUNCTION (src/<unit>.c): note>, ...`
- `<how to work>`: `Find the rule first: start with the function where the evidence is clearest, and find out from the compiler (mwcc_whatif.py, mwcc_explain.py, the MWCC source in ../refs/mwcc and the explain build described in ../CLAUDE.md) when it makes the decision the original made, then look for a spelling a person would write that makes it. Then apply it to the others. If the functions turn out not to share a cause, say so and go on with each on its own. Record the rule, or what you ruled out, in the docs/matching/ topic file it belongs to.`
- `<report addition>`: `Also say whether the cause was confirmed, the rule you found or ruled out, and whether the group should stay together.`

For a large function:

- `<assignment>`: `Your work is one large function: **<UNIT:FUNCTION>** (src/<unit>.c), <its queue note>.`
- `<how to work>`: `Work through the diff in the order the decompile skill gives, biggest cluster first, and take the time it needs: this is the only function you have.`
- `<report addition>`: nothing.

Say nothing else about scope: not which work the other agents have, not to avoid other files or shared headers.
The agent may edit any file its functions need; conflicts that this causes are the coordinator's to resolve at merge time.

Then tell the user which cause or function each worktree has, and why.

While the agents run, the user may ask you to work on something yourself: use the main tree, pick functions no agent has, and commit before the next merge so the tree is clean.

## 4. Merge each agent as it reports

A notification that an agent "is waiting on its own background work" is not its report: wait for the hand-back message.
When the report arrives:

1. Merge the branch as it is, without reviewing its code first; revert on main only what the user asks.
2. `git diff --stat main...wt/<name>` shows every file the branch changed; note the ones outside its functions' units for the user.
3. `git merge --no-edit wt/<name>`, then `../venv/Scripts/ninja.exe` and check that it passes.
   Conflicts are yours to fix, wherever they are (shared headers, other TUs, `config/GWRE01/symbols.txt`, `configure.py`, `docs/matching/` notes): keep both sides' intent, then build and check with `tools/score_unit.py` that the units on both sides still score as their branches did.
4. `git stash list`: an agent may have left an entry despite the tip; check what it holds and tell the user, don't drop it without asking.
5. Give the user the agent's report as it wrote it, then add the files changed outside its units, the merge conflicts and how you fixed them, the stash entries, and which worktrees are free.
6. Keep the agent's per-function results, and what it said about its cause, for step 5.

When the user asks for another agent on a free worktree, go back to step 1.3 and 2 for that one worktree (fast-forward it to the new main first).

## 5. Record the queue at the end

After the last merge:

1. `tools/decomp_queue.py refresh`: it removes the functions that match now; mention them.
2. Record every other function that was tried, by you or an agent, with the agent's status and note.
   Write the commands to a script in `build/scratchpad/` and run it, one `record` per function, with `UNIT:FUNCTION` names:
   `tools/decomp_queue.py record improved wrStatus:UpdateHeadIconGridAnim --note "see TODO"`.
   A function whose count went up from a change kept under "The count is a guide" is `improved` with a note saying what it fixed; one that got worse with no idea left is `stuck`.
   When an agent says that a group's functions don't share a cause, take them out of it with `--group ""`; when it found a rule that applies to other queued functions, add those to the group and set them `open` with `--no-attempt`.
3. `tools/decomp_queue.py refresh` once more, then commit `decompilation_queue.md` alone: `Queue session: <k> causes in parallel worktrees`, listing the causes and large functions and the counts of matched, improved and stuck.
