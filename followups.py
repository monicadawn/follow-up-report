#!/usr/bin/env python3
"""List overdue and upcoming follow-ups from a CSV. No data is sent or changed."""
import argparse
import csv
import json
import sys
from datetime import date, timedelta
from pathlib import Path

REQUIRED = {'task', 'due_date', 'status'}
DONE = {'done', 'complete', 'completed', 'closed', 'cancelled', 'canceled'}

def build_report(path, today, days):
    if days < 0:
        raise ValueError('days must be non-negative')
    items, errors = [], []
    with Path(path).open(encoding='utf-8-sig', newline='') as source:
        reader = csv.DictReader(source)
        if not REQUIRED.issubset(reader.fieldnames or []):
            raise ValueError('CSV requires task, due_date, and status columns')
        for line, row in enumerate(reader, 2):
            if None in row:
                errors.append({'line': line, 'error': 'extra columns'})
                continue
            task = (row.get('task') or '').strip()
            status = (row.get('status') or '').strip()
            if status.casefold() in DONE:
                continue
            if not task:
                errors.append({'line': line, 'error': 'missing task'})
                continue
            try:
                due = date.fromisoformat((row.get('due_date') or '').strip())
            except ValueError:
                errors.append({'line': line, 'error': 'invalid due_date; use YYYY-MM-DD'})
                continue
            if due <= today + timedelta(days=days):
                items.append({'task': task, 'due_date': due.isoformat(), 'status': status,
                              'owner': (row.get('owner') or '').strip(),
                              'days_until_due': (due - today).days})
    items.sort(key=lambda item: (item['due_date'], item['task'].casefold()))
    return {'as_of': today.isoformat(), 'days_ahead': days, 'items': items, 'errors': errors}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file', help='CSV with task, due_date, status, optional owner')
    parser.add_argument('--days', type=int, default=7, help='Days ahead (default: 7)')
    parser.add_argument('--today', help='Optional YYYY-MM-DD for reproducible reports')
    args = parser.parse_args()
    try:
        report = build_report(args.csv_file, date.fromisoformat(args.today) if args.today else date.today(), args.days)
    except (ValueError, OSError, csv.Error) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 2 if report['errors'] else 0

if __name__ == '__main__':
    sys.exit(main())
