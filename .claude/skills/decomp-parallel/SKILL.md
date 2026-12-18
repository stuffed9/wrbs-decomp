---
name: decomp-parallel
description: Run several decompilation agents at once, one per git worktree (wrbs-decomp-wt1..wtN), taking only the queue's pickable functions (open with a lead, or improved) and never filling a session with parked stuck ones, each agent on a cause shared by several queued functions, a large function or a batch from one unit; rebase their branches onto main as they finish, record the queue and the leads agents found at the end, and summarize the session with links.
disable-model-invocation: true
---

# Parallel decompilation in worktrees

You are the coordinator: you pick the work, start one agent per worktree, rebase each branch onto main and fast-forward when its agent reports, update `decompilation_queue.md` once at the end, and give the user a summary of the session.
The agents decompile; they never touch the queue.

Arguments: the most agents to run (default: every free worktree), and the model and effort if the user names them.
Start fewer when there is less pickable work than that (step 2).
Run every command from `wrbs-decomp` with `../venv/Scripts/python.exe` and `../venv/Scripts/ninja.exe`.

## Why only pickable work, and why by cause

Every queued function has had many attempts, and a session of 8 agents on stuck functions with nothing new to try matched none and improved none.
The matches since came from sweeps (`print_probe.py`) and from rules that applied to several functions at once.
So `pick` returns only `open` functions, which have a lead (a one-line reason to try again that the last attempt didn't have), and `improved` ones; stuck functions are parked until a lead reopens them.
Take the work in pick order, and don't reorder it by size or by what a fix would gain.
When the picks don't fill every free worktree, run fewer agents: an idle worktree costs nothing, an agent on a parked function costs quota and finds nothing.

Every queued function has had several attempts, and most are left with one compiler decision that no spelling tried reproduces: a CSE the original didn't do, a copy it kept, a scheduler pick, a frame gap, a parameter's colouring.
One rule found for a decision that several functions share fixes all of them, so when the functions at the front of the queue share a cause, they go to one agent together.
But a cause is only worth it when the `TODO`s show the same mechanism: most groups formed from notes that looked alike were split by their agent.

## 1. Prepare the worktrees

1. `git status` in the main tree must be clean, on `main`.
2. `git worktree list` shows the worktrees `../wrbs-decomp-wt1`, `../wrbs-decomp-wt2`... on branches `wt/wt1`, `wt/wt2`...
   If there are fewer than the agents you need, create them with `tools/setup_worktree.py wt6 ...` (see its docstring).
3. For each worktree you will use: check that its tree is clean and that `git log main..wt/<name>` is empty (its work is merged), then `git -C ../wrbs-decomp-<name> merge --ff-only main`.
   Never reset or delete a worktree's unmerged commits: ask the user.

## 2. Pick the work

1. `tools/decomp_queue.py refresh` in the main tree.
2. `tools/decomp_queue.py pick <3 times the number of agents>` lists the pickable functions in order (a group counts as one pick), each with its lead if it has one.
   Read the `TODO`s of those picks with `tools/show_todos.py UNIT:FUNCTION ...` (or `--group NAME`).
   When it says `nothing to pick`, start no agents: tell the user, with the parked count, and stop.
3. Go down the picks from the first and make each one an assignment, until every agent has one or the picks run out.
   When they run out first, start only as many agents as there are assignments.
   A pick already taken into an earlier assignment is skipped.
   Each assignment is one of these:
   - **A group**: an existing group comes whole.
   - **A cause**: the pick with 2 to 5 other queued functions, from any unit, whose `TODO`s show the same mechanism.
     The others may be stuck: the shared mechanism is their lead, so reopen each with it in step 4.
     The bar below is what keeps a cause from bringing parked functions back without a reason.
     Look for what `mwcc_whatif.py` named (an IR CSE the original didn't do, a value-numbering copy it kept, a propagation, a scheduler pick), the same frame gap (often a missing inline), the same parameter colouring, or the same code (a shared inline or idiom).
     A note alike is not enough: the `TODO`s must show the same mechanism.
     A shared `mwcc_whatif.py` label alone is not a cause either: reversing that decision often reproduces the asm without being what the original did.
     A cause needs shared code, or the same symptom in the asm or the frame, with or without the label.
   - **A large function**: a pick with a large `left` (about 100 lines or more with registers masked) goes alone.
   - **A batch**: otherwise, the pick with the next picks of the same unit, up to 4 functions, which the agent works through in order.
     Only picks go in a batch, never a stuck function of the same unit.
     Don't give an agent a whole unit.
   Two agents may share a unit or a header; you resolve the conflicts at merge time.
   No function goes to two agents.
4. Record each new cause as a group before starting, so that later sessions see it: `tools/decomp_queue.py record keep UNIT:F1 UNIT:F2 ... --no-attempt --group <name>`, with a short kebab-case name for the mechanism (`ir-cse-not-done`, `pose-param-colouring`).
   `keep` and `--no-attempt` leave their status and attempts as they were.
   Then reopen its stuck members with the cause as their lead: `tools/decomp_queue.py reopen UNIT:F3 --lead "<group>: <the mechanism>"`.

## 3. Start the agents

Start one background agent per worktree with the Agent tool, `subagent_type: general-purpose`, `model: opus` (or what the user asked), with `effort` only if the user asked for one, and the prompt below with the blanks filled.
The agents run inside a worktree, so they have a different Claude memory dir: the prompt must tell them to read the user's memories.

```
You are one of several agents decompiling Wave Race: Blue Storm (GameCube) in parallel, each in its own git worktree. <assignment>

Your worktree: `<root>/wrbs-decomp-<name>` (branch `wt/<name>`, up to date with main). Do ALL work there, using absolute paths or `cd` into it in each shell command. Never touch `<root>/wrbs-decomp` (the main tree) or the other worktrees, and don't run ninja anywhere but your worktree. Build with `../venv/Scripts/ninja.exe` and run tools with `../venv/Scripts/python.exe` from inside your worktree.

Before starting:
1. Read `<root>/CLAUDE.md` and your worktree's `CLAUDE.md` and `docs/matching-notes.md`.
2. Read the user's memories, which you don't get by default: `<memory dir>/MEMORY.md`, the index of the memory files in that directory; open a file it links to when its line bears on what you are doing, and follow them. (The rules about branches and the queue are handled by the coordinator: you commit on your worktree branch.)
3. When a function's assignment names a version other than GWRE01 (GWRJ01, WR0925KUS, GWRP01), read `docs/versions.md`: one source builds every version, with `#if VERSION` blocks for what changed. `build.ninja` holds one version at a time: run `configure.py --version V` before `tools/func_diff.py <unit> <fn> --version V` (or use `tools/near_misses.py --version V <unit>`, which configures and restores by itself), and `configure.py` to go back. A function named `fn_<address>` has no name yet: name it in `config/V/symbols.txt` first.
4. Invoke the `decompile` skill with your functions as its target and follow its loop.

Every function here has had several attempts. When the assignment gives a function a lead, the lead is why it was picked: start with it. Read its `TODO` first (`tools/show_todos.py UNIT:FUNCTION`), then run `tools/variant_ledger.py replay UNIT FUNCTION`, which scores the spellings earlier agents tried, alone and in pairs, on today's source. What a `TODO` lists as tried was measured one change at a time, on the source of that day: don't spend time repeating one of those alone, but do combine it with your new changes (`replay --with <your variants.py>`), because many recent matches were two changes that each did nothing alone (MoveTumblingParticles, ResetJetSki, DrawChampionshipResultsVariant, SolveKneesMaybe). Spellings that are fakematches under CLAUDE.md stay out, however well they score.

<how to work>

When what you find also applies to other functions (the same snippet, the same decision, a `TODO` naming the same symptom), try it on them too and report them apart from your list.
When it may apply to a queued function that you don't have time to try, list it in your report under "Leads" as `UNIT:FUNCTION: <what to try, and where it comes from>`: the coordinator reopens it for the next session. A lead says what is new ("pointer-cast store stops the load CSE, as in wrMain main"); "might work now" is not a lead.

Practical tips from earlier agents:
- To compare spellings or statement orders, use `tools/try_variants.py` (a VARIANTS file, `--decl-orders`, or `--permute-block A B` for every legal order of a block of statements), not a scratch evaluator of your own: it compiles in parallel outside `src/`, caches, scores like `func_diff.py` and `near_misses.py`, takes an old version with `--src` and a part of the function with `--region` (see "Trying variants" in `docs/matching/tools.md`).
- `tools/rewrite_search.py` and `tools/try_variants.py` are safe to run while other agents compile.
  `tools/mwcc_whatif.py` uses every CPU by default: pass it `-j 6` too, and expect `--greedy` to take minutes on a large function.
- Don't use `sed -i` on sources (it turns CRLF files into LF); write a Python script file for scripted edits and check `git diff --stat`.
- Don't use `git stash`: the stash is shared by all worktrees. Copy a file to `build/scratchpad/` instead.
- Before any search over statement orders (a permutation script, `try_variants.py`), run `tools/mwcc_sched.py <unit> <function>`: it tries every order in its model in seconds, with the registers each gives, and each block's `VERDICT` (first) says whether one helps, none does, or it can't tell; compile only its best (`--compile K`).

Rules:
- Do NOT update `decompilation_queue.md` and do NOT run `tools/decomp_queue.py record/refresh`. The coordinator updates the queue after merging.
- Before you commit, add the spellings you tried on each function that still doesn't match to its ledger: `tools/variant_ledger.py add UNIT FUNCTION <variants.py>` for each variants file you used (`--only a,b` to pick entries, `--fakematch` for the ones left out as fakematches), and write a variants file for a hand edit worth keeping. `--decl-orders` and `--permute-block` need no entries. Commit the `variants/` files with your work.
- When finished, make sure the full build passes and nothing that matched before regresses (`tools/check_versions.py` builds every version and checks its DOL), then commit your work on `wt/<name>` (commit message ending with `Co-Authored-By: Claude <yourname> <noreply@anthropic.com>`). Don't merge, push, or switch branches.
- Report as the `decompile` skill's "End of turn" says, and add the commit hash and, for every function you tried, its status as one of matched / improved / stuck / data-blocked with a one-line note of the kind the queue's `note` column uses (e.g. "registers only"): the coordinator records the queue from these. List the hard calls apart (an ambiguous structure, an uncertain name, a change to a shared header, a spelling kept under "The count is a guide", a fakematch you left out), each with its file and line number as `path:line`. <report addition>
```

For every agent:

- `<root>`: the absolute path of the directory that holds `wrbs-decomp` and the worktrees, with forward slashes.
- `<memory dir>`: the absolute path of your own memory directory, as your system prompt gives it, with forward slashes.

For a cause:

- `<assignment>`: `Your work is one cause shared by several functions: **<group>**. <the mechanism in two or three sentences, from the TODOs, with what mwcc_whatif or mwcc_explain said>. The functions, with their queue notes and leads: <UNIT:FUNCTION (src/<unit>.c): note; lead: lead>, ...`
- `<how to work>`: `Find the rule first: start with the function where the evidence is clearest, and find out from the compiler (mwcc_whatif.py, mwcc_explain.py, the MWCC source in ../refs/mwcc and the explain build described in ../CLAUDE.md) when it makes the decision the original made, then look for a spelling a person would write that makes it. Then apply it to the others. If the functions turn out not to share a cause, say so and go on with each on its own. Record the rule, or what you ruled out, in the docs/matching/ topic file it belongs to.`
- `<report addition>`: `Also say whether the cause was confirmed, the rule you found or ruled out, and whether the group should stay together.`

For a large function:

- `<assignment>`: `Your work is one large function: **<UNIT:FUNCTION>** (src/<unit>.c), <its queue note>. <Lead: its lead, if it has one.>`
- `<how to work>`: `Work through the diff in the order the decompile skill gives, biggest cluster first, and take the time it needs: this is the only function you have.`
- `<report addition>`: nothing.

In every assignment, write each function as `VERSION:UNIT:FUNCTION` for each version it is queued in (a pick of one function in several versions lists them all).

For a batch:

- `<assignment>`: `Your work is a batch of functions from one unit, in this order: <UNIT:FUNCTION (src/<unit>.c): note; lead: lead>, ...`
- `<how to work>`: `Work through them in order. Give each a fair try with the tools added since its last attempt (its TODO says what was tried), and when it stalls with no new idea, update its TODO and go to the next.`
- `<report addition>`: nothing.

Say nothing else about scope: not which work the other agents have, not to avoid other files or shared headers.
The agent may edit any file its functions need; conflicts that this causes are the coordinator's to resolve at merge time.

Then tell the user which assignment each worktree has, and why.

While the agents run, the user may ask you to work on something yourself: use the main tree, pick functions no agent has, and commit before the next merge so the tree is clean.

## 4. Rebase each agent's branch onto main as it reports

Integrate with a rebase and a fast-forward, never a merge commit: the user wants a linear history on `main`.

A notification that an agent "is waiting on its own background work" is not its report: wait for the hand-back message.
When the report arrives:

1. Take the branch as it is, without reviewing its code first; revert on main only what the user asks.
2. `git diff --stat main...wt/<name>` shows every file the branch changed; note the ones outside its functions' units for the user.
3. `git -C ../wrbs-decomp-<name> rebase main`, then `git merge --ff-only wt/<name>` in the main tree, then `../venv/Scripts/ninja.exe` and check that it passes.
   Conflicts are yours to fix, in the worktree during the rebase, wherever they are (shared headers, other TUs, `config/GWRE01/symbols.txt`, `configure.py`, `docs/matching/` notes): keep both sides' intent, `git -C ../wrbs-decomp-<name> rebase --continue`, then build and check with `tools/score_unit.py` that the units on both sides still score as their branches did.
   If the main tree has uncommitted changes (such as the queue file), `--ff-only` still works as long as the branch doesn't touch them.
4. `git stash list`: an agent may have left an entry despite the tip; check what it holds and tell the user, don't drop it without asking.
5. Give the user the agent's report as it wrote it, then add the files changed outside its units, the rebase conflicts and how you fixed them, the stash entries, and which worktrees are free.
6. Keep the agent's per-function results, its hard calls, its leads, and what it said about its cause, for steps 5 and 6.

When the user asks for another agent on a free worktree, go back to step 1.3 and 2 for that one worktree (fast-forward it to the new main first).

## 5. Record the queue at the end

After the last merge:

1. `tools/decomp_queue.py refresh`: it removes the functions that match now; mention them.
   Delete the ledger file of each with `git rm variants/<unit>/<function>.py` (if it has one): a matched function's tried spellings have no further use.
2. Record every other function that was tried, by you or an agent, with the agent's status and note.
   Write the commands to a script in `build/scratchpad/` and run it, one `record` per function, with `UNIT:FUNCTION` names:
   `tools/decomp_queue.py record improved wrStatus:UpdateHeadIconGridAnim --note "see TODO"`.
   A matched function needs no command: the refresh removed it.
   A function whose count went up from a change kept under "The count is a guide" is `improved` with a note saying what it fixed; one that got worse with no idea left is `stuck`.
   When an agent says that a group's functions don't share a cause, take them out of it with `--group ""`.
3. Reopen every function that an agent listed under "Leads", or that a rule found this session applies to, with what to try as its lead, in the same script after the `record`s (a `record` clears the lead): `tools/decomp_queue.py reopen wrReplay:UpdateCameraMode13 --lead "pointer-cast store stops the load CSE (wrMain main)"`.
   For a rule that applies to several, also add them to a group with `record keep ... --no-attempt --group <name>`.
   A lead an agent already tried this session is not a lead: skip it.
4. `tools/decomp_queue.py refresh` once more, then commit `decompilation_queue.md` and the deleted ledger files alone: `Queue session: <k> agents in parallel worktrees`, listing the groups, causes, large functions and batches, the counts of matched, improved and stuck, and the functions reopened with leads.

## 6. Summarize the session for the user

End the session with a summary message that has:

1. **The tally**: the counts of matched, improved, stuck and data-blocked functions, then a table of every function tried, with its status, the agent's one-line note, and a link to the function.
2. **The hard calls**: every hard call that the agents (and you) reported, one per item, with what was decided or left open and a link to the line it is about.
3. **The queue for next time**: the functions reopened with leads, each with its lead and a link, and how many are left pickable (`pick` with a large N).
   When none are, say that the next session has nothing to pick until a new tool, sweep or rule reopens something.
4. **Other things worth the user's attention**, each with a link: the files changed outside the agents' units, the rebase conflicts and how you fixed them, the rules recorded or ruled out in `docs/matching/`, the causes confirmed or split, the functions found for other groups, possible game bugs added to `../docs/maybe bugs.md`, and stash entries left behind.

Every file, function or line you name gets a markdown link relative to the workspace root, with the line number when there is one: `[waveBG.c:2319](src/waveBG.c#L2319)`.
Take the line numbers from `main` after the last merge, not from the agents' reports: a rebase or a later merge moves the lines, so look each one up again (`git grep -n` for the function or the `TODO`).

