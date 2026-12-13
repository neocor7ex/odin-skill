# Restructure: tidy the folders of a project that already runs

Used by SKILL.md §6b. Goal: move folders to an agreed layout (see `layouts.md`) **without breaking anything that is running or scheduled**. The cost of a move is not the move itself but everything that remembers the old path.

Rule of thumb: the more the project does on its own (cron jobs, services, queues, uploads, builds), the slower and more rehearsed the move must be. Never move a folder the user is editing right now.

## 0. Agree first (chat, no changes)

1. Show the target tree (from a profile in `layouts.md`) and the move list: old path → new path, one line each.
2. Name what stays where it is and why (for example folders with their own virtual environment, or ones in active use).
3. Get an explicit yes. Record the decision in `05` (`D-xxx`) before touching anything.

## 1. Back up what cannot be re-created

- Copy sources, data, notes and the user's scheduled-job list (`crontab -l` output) to a folder **outside** the project, readable only by the user.
- Skip what can be downloaded again (clones, `node_modules`, virtual environments); record their pinned versions instead.
- Record `git status` of every nested repository: untracked files are the ones that vanish.

## 2. Inventory what is alive

| Look at | How |
|---|---|
| Scheduled jobs | `crontab -l`, systemd timers, CI schedules |
| Running processes | `ps`, and the files they hold open (`lsof +D <folder>`) |
| Open applications | a GUI tool may have a file from the folder open (check its path before moving) |
| Watchers and servers | dev servers, file watchers, sync clients |

If anything is running that uses the folder, wait or ask. Do not stop or restart things you did not start.

## 3. Find every reference to the old path

Search code, configuration, docs **and data**. The data is what people forget:

- ledgers, queues, indexes and lock files that store paths as keys or values (a changed key can make a finished job look new and run twice);
- cron lines, service files, shell aliases;
- scripts that compute their root from their own location (`parents[1]`, `dirname/..`): a deeper folder changes the count;
- scripts run through `exec`/`eval` (no `__file__`), absolute paths in strings, regex that must not double a prefix (use a look-behind such as `(?<![\w/.-])`);
- links: symlinks are relative to where they really live, so compute them from the real path;
- binary files that embed absolute paths (images or libraries inside project files). Open one and check.

Write the list down. Every item gets a fix or a reason to leave it.

## 4. Rehearse on a copy

1. Copy the minimum tree into a temporary folder **without credentials**, so the rehearsal cannot reach real services.
2. Write the move as one script (stage, rewrite, rename), with a dry-run mode.
3. Run the project's real tools in a read-only or dry-run way **before and after** the script, normalise the path prefix in their output, and diff. Identical output is the pass mark.
4. Fix what the rehearsal finds. A failure here costs nothing; the same failure live can cost a duplicate upload.

## 5. Cut over in a quiet window

- Pick the gap between scheduled runs (for example minutes 24 to 22 of the hour for a job at minute 23). The script should refuse to run near a scheduled job or while a matching process runs.
- Stage the new copy, rewrite it, compile or syntax-check it, then swap with two renames milliseconds apart and leave an alias at the old path (a symlink) as a safety net.
- Update the job list in one step from a saved file, keep the old copy, and compare the list afterwards.

## 6. Verify, then clean up

1. Compare data old vs new (normalised prefix): same files, same ledgers.
2. Run the tools through the new path and, once, through the old alias.
3. Wait for **one full scheduled cycle** and read its log; do not clean up before that.
4. Then remove the aliases and move (do not delete) the safety copy into the backup folder.
5. Record the result in `03` (steps) and `05` (decision), and update `04` with the new tree.

## Pitfalls seen in practice

- A virtual environment contains absolute paths: do not move it; link to it instead, or rebuild it.
- `ln -sfn target existing_dir` creates the link *inside* an existing real folder; check the destination is a link first.
- Ignore patterns need an anchor (`/old-name`) or they also hide the new folder with the same name.
- An alias left at the old path hides unfinished work; remove it after the cycle, not never.
- A file that appears during the work (a colleague, an editor, a scheduled job) means the folder is not quiet: stop and check.
- Credentials that are missing or expired before the move are not caused by the move; confirm with the backup, report it, and leave them alone until the owner says otherwise.
