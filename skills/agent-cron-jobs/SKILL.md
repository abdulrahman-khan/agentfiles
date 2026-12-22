---
name: agent-cron-jobs
description: Creates, verifies and debugs scheduled jobs that run a script or an agent. Use when setting up a recurring job, when a scheduled job fails, or when something runs on a timer and nobody knows why.
---

# Scheduled agent jobs

## Create

1. Use a plain script when the output is predictable. Use an agent only when the job needs judgment.
2. Keep the logic in the repo. If the scheduler needs its own file, make it a thin wrapper that calls the repo's script and passes on its exit code.
3. Set where the output goes. A job without a delivery target can succeed without anyone seeing the result.
4. When pausing a job, record why.

## Verify

1. Run the exact command outside the scheduler, with the same interpreter and working folder.
2. Check the script's own exit code. A pipe into `head` or `tail` hides it.
3. Trigger the job once through the scheduler.
4. Confirm the exit code and the expected output. For a watchdog, empty output can be the correct result.

Do not call a job fixed without a successful run.

## Debug

Read the last error, then sort the failure before changing anything.

| Failure | What to do |
|---|---|
| The model or endpoint no longer exists | List what the service offers now, then update every job that uses the old name |
| A credential is missing or expired | Pause the job and give the user the sign-in step |
| The script exited with an error | Run it outside the scheduler. The wrapper can fail even when the script worked |
| A file is not found | Check the working folder and whether paths are relative to the wrapper |

A common Python wrapper bug is `sys.exit(subprocess.run(...)).returncode`.
It exits before reading the return code.
Save the result first, then call `sys.exit(result.returncode)`.

## Watchdogs

- On the first run, record the current position in the log without scanning old lines. Otherwise old errors trigger alerts.
- Keep state in a file next to the script, not in its output.
- Alert when a service goes from up to down, not on every check while it is down.

## Something runs on a timer and it is not your job

1. List the operating system's scheduled tasks as well: Task Scheduler on Windows, cron and systemd timers on Linux, launchd on macOS.
2. Save the list to a file and search for the interval you observed.
3. Show the user the task and what it runs.
4. Ask before disabling or deleting it.
