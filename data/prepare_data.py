"""Prepare the public UCI credit-card-default dataset for this project.

Example:
    python data/prepare_data.py --input "default of credit card clients.xls" --output data/credit_risk_data.csv --sqlite-db data/credit_risk.db

The script deliberately refuses inputs that do not match the original
30,000-record UCI dataset.
"""
import argparse
from pathlib import Path
import re
import sqlite3
import pandas as pd

EXPECTED_COLUMNS = [
    'ID', 'LIMIT_BAL', 'SEX', 'EDUCATION', 'MARRIAGE', 'AGE',
    'PAY_0', 'PAY_2', 'PAY_3', 'PAY_4', 'PAY_5', 'PAY_6',
    'BILL_AMT1', 'BILL_AMT2', 'BILL_AMT3', 'BILL_AMT4',
    'BILL_AMT5', 'BILL_AMT6', 'PAY_AMT1', 'PAY_AMT2',
    'PAY_AMT3', 'PAY_AMT4', 'PAY_AMT5', 'PAY_AMT6',
    'DEFAULT_NEXT_MONTH',
]

def normalize_header(value: str) -> str:
    raw = str(value).strip()
    compact = re.sub(r'[^a-z0-9]', '', raw.lower())
    if compact in {'defaultpaymentnextmonth', 'defaultnextmonth'}:
        return 'DEFAULT_NEXT_MONTH'
    return raw.upper()

def prepare(path: Path) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix == '.xls':
        # The original UCI spreadsheet has variable codes above its descriptive headers.
        frame = pd.read_excel(path, sheet_name='Data', header=1, engine='xlrd')
    elif suffix == '.csv':
        frame = pd.read_csv(path)
    else:
        raise ValueError('Expected the original UCI .xls file or a cleaned .csv file.')

    frame.columns = [normalize_header(col) for col in frame.columns]
    if list(frame.columns) != EXPECTED_COLUMNS:
        raise ValueError(
            'Unexpected column names/order. Verify the original UCI dataset '
            'or a cleaned 25-column CSV. Got: ' + repr(list(frame.columns))
        )
    if frame.shape != (30_000, 25):
        raise ValueError(f'Expected (30000, 25), got {frame.shape}.')
    if frame.isna().any().any():
        raise ValueError('Unexpected missing values.')

    for col in EXPECTED_COLUMNS:
        frame[col] = pd.to_numeric(frame[col], errors='raise').astype('int64')
    if not frame['ID'].is_unique:
        raise ValueError('Customer IDs are not unique.')
    counts = frame['DEFAULT_NEXT_MONTH'].value_counts().to_dict()
    if counts != {0: 23364, 1: 6636}:
        raise ValueError(f'Unexpected class counts: {counts}.')
    return frame

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True, type=Path)
    parser.add_argument('--output', type=Path, default=Path('data/credit_risk_data.csv'))
    parser.add_argument('--sqlite-db', type=Path,
                        help='Also create a SQLite credit_clients table for the SQL analysis')
    args = parser.parse_args()

    if not args.input.is_file():
        parser.error(f'File not found: {args.input}')
    if args.input.resolve() == args.output.resolve():
        parser.error('Input and output paths must differ.')
    frame = prepare(args.input)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(args.output, index=False, encoding='utf-8')
    print(f'Wrote {len(frame):,} customers to {args.output}.')

    if args.sqlite_db is not None:
        args.sqlite_db.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(args.sqlite_db) as conn:
            frame.to_sql('credit_clients', conn, if_exists='replace', index=False)
            total = conn.execute('SELECT COUNT(*) FROM credit_clients').fetchone()[0]
        if total != 30_000:
            raise RuntimeError(f'SQLite table has {total} rows, expected 30,000.')
        print(f'Wrote credit_clients ({total:,} rows) to {args.sqlite_db}.')

if __name__ == '__main__':
    main()
