# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A personal archive of LeetCode / NeetCode solutions, one directory per problem (273+ and growing). It is **not** a buildable application — there is no package manifest, test runner, or entry point. Each solution is written to run inside LeetCode's online judge, not locally.

## Layout convention

Every problem lives in a directory named `<leetcode-id>-<slug>` (e.g. `1-two-sum/`, `1036-rotting-oranges/`). The id is the numeric LeetCode problem number; directories are **not** zero-padded, so lexical sorting does not match numeric order. A directory typically contains:

- `<slug>.py` — the solution (same slug as the directory, minus the id prefix).
- `README.md` — the problem statement, scraped as raw HTML (`<h2>`, `<pre>`, difficulty badge `<img>`), not Markdown prose.
- `Notes.md` — optional; a short HTML snippet, usually just time-taken.

All solutions are Python and follow the LeetCode `class Solution:` method format.

## Important: solutions are not standalone-runnable

Solution files assume LeetCode's preamble and **omit imports that the judge provides implicitly**. For example `List[int]` annotations appear with no `from typing import List`, and `TreeNode` / `ListNode` are referenced without definition. Running a file directly with `python file.py` will raise `NameError`. Do not "fix" these by adding imports unless explicitly asked — it would diverge from the LeetCode-submitted form. To execute one locally you must supply the missing definitions and call the method yourself.

## Workflow

This repo is populated by the **LeetSync** tool, which auto-commits solutions after a LeetCode submission (see commit messages like `Time: 0 ms (100.00%) | Memory: ... - LeetSync`). Treat existing files as records of accepted submissions. When adding a new problem by hand, mirror the existing structure: create `<id>-<slug>/<slug>.py` plus a `README.md`.

## Notes

- `__pycache__/` at the repo root is stray build output and is gitignored; ignore it.
- The `.gitignore` is the standard GitHub Python template — broader than this repo needs.
