---
name: upstream-pr
description: Use when preparing a pull request from this Team Turtlebots fork to the upstream nasa-jpl repo, e.g. "send this upstream", "open a PR against nasa-jpl", "contribute X back to NASA".
---

# Upstream PR workflow

The remotes are `origin` (the Team-Turtlebots fork) and `upstream` (nasa-jpl). Both use the `master` branch. The PR branch starts from `upstream/master`. It is pushed to `origin` and **never merged into origin `master`**. Once upstream accepts the PR, the daily `sync_upstream.yaml` job brings the change back into the fork.

The same workflow is used in `open-source-rover` and `osr-rover-code`. Only the **Repo specifics** section at the end differs.

## 1. Before starting

```sh
git fetch upstream && git fetch origin
gh issue list -R nasa-jpl/<repo> --state all --search "<keywords>"
gh pr list    -R nasa-jpl/<repo> --state all --search "<keywords>"
```

Tell the user about any matching issue or PR before writing anything. Link a related issue in the PR body.

## 2. Create the worktree

```sh
mkdir -p .worktree                      # at the repo root, gitignored
git worktree add .worktree/<short-name> -b <branch-name> upstream/master
```

Use plain `git worktree add`, not the EnterWorktree tool, because that tool always creates worktrees in `.claude/worktrees/`. Make every edit inside `.worktree/<short-name>/`.

## 3. Make the change

Use two sources: what the user asked for in the prompt, and the current state of origin `master`. Fork files often describe the pending change, for example notes, lists or code the team already uses. Read them as **reference only**:

```sh
git diff upstream/master origin/master -- <paths>
git show origin/master:<path>
```

Copy only the general-purpose change, **by hand**, so that it fits upstream's version of each file.
- Never cherry-pick, merge or rebase origin commits.
- Never copy a fork-only file into the PR (see **Repo specifics**).
- Write for every OSR builder, not just our rover.

## 4. Verify

Run the checks listed in **Repo specifics**. Then confirm that the diff contains only what was intended:

```sh
git diff --stat upstream/master...HEAD   # no fork-only paths may appear
```

## 5. Squash

Squash everything into one commit with a message in upstream's style (imperative mood, short subject):

```sh
git reset --soft $(git merge-base upstream/master HEAD) && git commit
```

## 6. Show the summary and details, then stop for coach review

Show the user:
- **Summary:** what changed and why, the files touched, which origin content was used as reference, and what fork content was deliberately left out.
- **Details:** the full `git diff upstream/master...HEAD`, the check results, and the proposed PR title and body.

Then push the branch to the fork. **Never push to `upstream`, and never push to origin `master`.**

```sh
git push -u origin <branch-name>
```

Give the user the compare link to send to their coach:
`https://github.com/nasa-jpl/<repo>/compare/master...Team-Turtlebots:<repo>:<branch-name>`

**Stop here.** Ask the user to get the coach's review, and do not create the PR until the user explicitly says the coach approved.

If the coach asks for changes, make them, then run `git commit --amend` and `git push --force-with-lease`, and repeat step 6.

## 7. Create the PR, only after the coach approves

```sh
gh pr create -R nasa-jpl/<repo> --base master --head Team-Turtlebots:<branch-name> \
  --title "<title>" --body "<body>"
```

`.claude/settings.json` makes `gh pr create` always ask for permission. That prompt is the final check. Give the user the PR URL.

## 8. After upstream merges or closes the PR

With the user's OK, clean up:

```sh
git worktree remove .worktree/<short-name>
git branch -D <branch-name>
git push origin --delete <branch-name>
```

## Repo specifics: open-source-rover

**Checks**
- If `parts_list/parts_list.csv`, `digikey_bom.csv` or `extra_parts.md` changed, run `cd parts_list && python3 csv_to_md.py` and include the regenerated `parts_list/README.md` in the commit. Upstream CI fails the PR if it is out of date.
- If the docs or `mkdocs.yml` nav changed and a venv is available, run `mkdocs build` and confirm it finishes without warnings about the changed pages.
- Image paths must be relative, and line endings must be LF.

**Fork-only content that must stay out of the PR**
- `TTB-README.md`, `CLAUDE.md`, `.claude/`, `.github/workflows/sync_upstream.yaml`
- `parts_list/customized_parts.md`, `extra_parts_shopping_list.csv`, `missing_parts_list.csv`
- The purchase columns: the last `purchased` column of `parts_list.csv`, and the last `Purchased` column of `digikey_bom.csv`. When you copy rows from origin, drop that column. Also keep upstream's `digikey_bom.csv` formatting (quoted values, five-decimal prices) rather than the fork's reformatted version.
- The fork's `.gitignore` lines (for example `/.worktree/`).
