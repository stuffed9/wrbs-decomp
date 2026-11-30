#!/usr/bin/env python3
"""Build selected Git commits and plot Ninja-reported matching progress.

By default, processes commits from the fourth-oldest commit through HEAD.
Raw combined Ninja output is cached per commit under the repository's Git
metadata directory, so subsequent runs reuse it unless --force is specified.
"""

from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Optional


SECTIONS = ("all", "game", "sdk")
METRICS = ("fuzzy", "matched", "linked")
SECTION_LABELS = {
    "All": "all",
    "Game Code": "game",
    "SDK Code": "sdk",
}

PROGRESS_RE = re.compile(
    r"^\s*(All|Game Code|SDK Code):\s*"
    r"([\d.]+)%\s*fuzzy,\s*"
    r"([\d.]+)%\s*matched,\s*"
    r"([\d.]+)%\s*linked\b",
    re.IGNORECASE,
)


@dataclass
class CommitResult:
    commit: str
    date: datetime
    values: dict[str, Optional[float]]


def run_git(args: list[str], *, cwd: Path, check: bool = True) -> str:
    result = subprocess.run(
        ["git", *args], cwd=cwd, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if check and result.returncode != 0:
        raise RuntimeError(
            f"git {' '.join(args)} failed ({result.returncode}):\n{result.stderr.strip()}"
        )
    return result.stdout.strip()


def parse_progress(raw_output: str) -> dict[str, Optional[float]]:
    values: dict[str, Optional[float]] = {
        f"{section}_{metric}": None
        for section in SECTIONS
        for metric in METRICS
    }

    for line in raw_output.splitlines():
        match = PROGRESS_RE.match(line)
        if not match:
            continue
        label = match.group(1)
        section = SECTION_LABELS.get(label.title())
        # Preserve the exact known labels while making matching case-insensitive.
        if section is None:
            section = next(
                (value for key, value in SECTION_LABELS.items()
                 if key.casefold() == label.casefold()),
                None,
            )
        if section is None:
            continue
        for metric, value in zip(METRICS, match.groups()[1:]):
            values[f"{section}_{metric}"] = float(value)

    return values


def get_commits(repo: Path, start_ref: Optional[str], end_ref: str) -> list[tuple[str, datetime]]:
    end_hash = run_git(["rev-parse", "--verify", f"{end_ref}^{{commit}}"], cwd=repo)
    # One git call for every hash and date: a `git show` per commit costs ~30 ms
    # each on Windows, which adds up to many seconds on a long history.
    dates: dict[str, datetime] = {}
    hashes: list[str] = []
    log = run_git(["log", "--reverse", "--topo-order", "--format=%H %cI", end_hash], cwd=repo)
    for line in log.splitlines():
        commit, iso_date = line.split(" ", 1)
        hashes.append(commit)
        dates[commit] = datetime.fromisoformat(iso_date)
    if not hashes:
        raise RuntimeError(f"No commits found for end revision {end_ref!r}.")

    if start_ref is None:
        if len(hashes) < 4:
            raise RuntimeError(
                f"The history contains only {len(hashes)} commits; at least four are needed "
                "for the default start (fourth-oldest commit). Use --start to choose another."
            )
        start_index = 3
    else:
        start_hash = run_git(
            ["rev-parse", "--verify", f"{start_ref}^{{commit}}"], cwd=repo
        )
        try:
            start_index = hashes.index(start_hash)
        except ValueError as exc:
            raise RuntimeError(
                f"Start revision {start_ref!r} is not an ancestor of end revision {end_ref!r}."
            ) from exc

    selected = hashes[start_index:]
    if not selected:
        raise RuntimeError("The selected commit interval is empty.")

    return [(commit, dates[commit]) for commit in selected]


def build_commit(repo: Path, commit: str, cache_dir: Path,
                 ninja_command: str, ninja_args: list[str]) -> str:
    log_path = cache_dir / f"{commit}.log"

    print(f"\n[{commit[:12]}] Checking out and building...", flush=True)
    checkout = subprocess.run(
        ["git", "checkout", "--detach", "--recurse-submodules", commit],
        cwd=repo, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    if checkout.returncode != 0:
        raise RuntimeError(f"Could not check out {commit}:\n{checkout.stdout}")

    build = subprocess.run(
        [ninja_command, *ninja_args], cwd=repo,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, errors="replace",
    )
    raw_output = build.stdout
    log_path.write_text(raw_output, encoding="utf-8", errors="replace")
    if build.returncode != 0:
        print(
            f"WARNING: Ninja exited with status {build.returncode}; "
            f"output was cached at {log_path}", file=sys.stderr,
        )
    else:
        print(f"Build output cached: {log_path}")
    return raw_output


def write_csv(path: Path, results: list[CommitResult]) -> None:
    fields = ["commit", "date"] + [
        f"{section}_{metric}" for section in SECTIONS for metric in METRICS
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for result in results:
            row = {
                "commit": result.commit,
                "date": result.date.isoformat(),
                **result.values,
            }
            writer.writerow(row)


def make_plot(path: Path, results: list[CommitResult]) -> None:
    try:
        import matplotlib.dates as mdates
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise RuntimeError(
            "matplotlib is required for plotting. Install it with: python -m pip install matplotlib"
        ) from exc

    dates = [result.date for result in results]
    fig, axes = plt.subplots(3, 1, figsize=(13, 10), sharex=True)

    for axis, section, title in zip(
        axes, SECTIONS, ("All", "Game Code", "SDK Code")
    ):
        for metric in METRICS:
            key = f"{section}_{metric}"
            series = [result.values[key] for result in results]
            axis.plot(dates, series, marker=".", linewidth=1.5, label=metric.title())
        axis.set_title(title)
        axis.set_ylabel("Progress (%)")
        axis.set_ylim(0, 100)
        axis.grid(True, alpha=0.3)
        axis.legend(loc="best")

    axes[-1].set_xlabel("Commit date (committer timestamp)")
    axes[-1].xaxis.set_major_locator(mdates.AutoDateLocator())
    axes[-1].xaxis.set_major_formatter(mdates.ConciseDateFormatter(axes[-1].xaxis.get_major_locator()))
    fig.suptitle("Matching progress over commit history")
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build commits and plot Ninja fuzzy/matched/linked progress."
    )
    parser.add_argument("--repo", default=".", help="Git repository (default: current directory)")
    parser.add_argument("--start", help="Inclusive starting commit/ref (default: fourth-oldest commit)")
    parser.add_argument("--end", default="HEAD", help="Inclusive ending commit/ref (default: HEAD)")
    parser.add_argument("--ninja", default="ninja", help="Ninja executable (default: ninja)")
    parser.add_argument(
        "--ninja-arg", action="append", default=[],
        help="Extra argument passed to Ninja; may be specified multiple times.",
    )
    parser.add_argument("--force", action="store_true", help="Rebuild even if a commit has cached output")
    parser.add_argument(
        "--cache-dir", help="Cache/output directory (default: <git-dir>/ninja-progress-cache)"
    )
    args = parser.parse_args()

    repo = Path(args.repo).resolve()
    if not (repo / ".git").exists() and run_git(
        ["rev-parse", "--show-toplevel"], cwd=repo, check=False
    ) == "":
        print(f"Error: {repo} is not inside a Git repository.", file=sys.stderr)
        return 2
    repo = Path(run_git(["rev-parse", "--show-toplevel"], cwd=repo)).resolve()

    # Refuse to overwrite or discard user changes when switching between commits.
    status = run_git(["status", "--porcelain", "--untracked-files=normal"], cwd=repo)
    if status:
        print(
            "Error: working tree is not clean. Commit, stash, or remove your changes "
            "before running this script.\n\n" + status,
            file=sys.stderr,
        )
        return 2

    original_branch = run_git(["symbolic-ref", "--quiet", "--short", "HEAD"], cwd=repo, check=False)
    original_commit = run_git(["rev-parse", "HEAD"], cwd=repo)
    git_dir = Path(run_git(["rev-parse", "--git-path", "."], cwd=repo)).resolve()
    cache_dir = Path(args.cache_dir).expanduser().resolve() if args.cache_dir else git_dir / "ninja-progress-cache"
    cache_dir.mkdir(parents=True, exist_ok=True)

    try:
        commits = get_commits(repo, args.start, args.end)
        print(f"Processing {len(commits)} commits: {commits[0][0][:12]} .. {commits[-1][0][:12]}")
        results: list[CommitResult] = []

        for commit, commit_date in commits:
            log_path = cache_dir / f"{commit}.log"
        
            if log_path.exists() and not args.force:
                print(f"[{commit[:12]}] Using cached output")
                raw_output = log_path.read_text(encoding="utf-8", errors="replace")
            else:
                raw_output = build_commit(
                    repo, commit, cache_dir, args.ninja, args.ninja_arg
                )

            values = parse_progress(raw_output)
            missing = [key for key, value in values.items() if value is None]
            if missing:
                print(
                    f"WARNING: {commit[:12]}: could not parse: {', '.join(missing)}",
                    file=sys.stderr,
                )
            results.append(CommitResult(commit, commit_date, values))

        # Commit timestamps can be non-monotonic (e.g. after cherry-picks or
        # rebases), so order the exported time series by the actual x-axis.
        results.sort(key=lambda result: result.date)

        # Commits whose build failed have no progress; skip them so the lines
        # continue across the gap instead of breaking.
        total_count = len(results)
        results = [
            result for result in results
            if any(value is not None for value in result.values.values())
        ]
        if not results:
            raise RuntimeError("No commit produced any progress values.")

        csv_path = cache_dir / "progress.csv"
        plot_path = cache_dir / "progress.png"
        write_csv(csv_path, results)
        make_plot(plot_path, results)

        parsed_count = len(results)
        print(f"\nParsed progress for {parsed_count}/{total_count} commits.")
        print(f"CSV:  {csv_path}")
        print(f"Plot: {plot_path}")
        if parsed_count != total_count:
            print(
                f"Skipped {total_count - parsed_count} commits without progress values "
                "(failed builds); see warnings above.", file=sys.stderr,
            )
        return 0
    finally:
        # Return to the exact original branch/commit, including on Ctrl+C or errors.
        if original_branch:
            restore = subprocess.run(
                ["git", "switch", original_branch], cwd=repo,
                text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            )
        else:
            restore = subprocess.run(
                ["git", "checkout", "--detach", original_commit], cwd=repo,
                text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            )
        if restore.returncode != 0:
            print(
                "ERROR: failed to restore the original Git checkout. "
                f"Please restore {original_branch or original_commit} manually.\n{restore.stdout}",
                file=sys.stderr,
            )


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)
        raise SystemExit(130)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)
