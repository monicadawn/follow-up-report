# Follow-up report from CSV

Create a list of overdue and upcoming tasks from a CSV file. Useful for client follow-ups, project tasks, or application deadlines.

## What it does

The script reads a local CSV, skips completed items, and prints a sorted JSON report with the number of days until each due date. Negative numbers mean overdue. Invalid dates and malformed rows are listed as errors, and the command exits with status 2 if any are found.

It does not send emails, contact clients, change your CSV, or connect to an AI service. Results are generated on your computer and may contain sensitive information.

## Requirements

Python 3.9 or later. No extra packages or API keys are required.

## Try the example

```bash
python followups.py example.csv --today 2027-01-05 --days 7
```

Use your own file: `python followups.py YOUR_FILE.csv --days 7`.

Required columns are `task`, `due_date` in `YYYY-MM-DD` format, and `status`. An `owner` column is optional. Completed statuses include `done`, `complete`, `completed`, `closed`, `cancelled`, and `canceled`, without regard to capitalization. Other statuses are treated as open. `--days` must be zero or greater; overdue tasks are always included. Without `--today`, the local computer date is used.

To save a report, run `python followups.py YOUR_FILE.csv > report.json`. Check the exit status and the report's `errors` list before relying on the output. Keep files containing personal or business information private.

## Run tests

```bash
python -m unittest -v
```
