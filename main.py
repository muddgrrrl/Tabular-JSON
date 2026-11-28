import argparse
import sys
from pathlib import Path
import csv
import io
import json

parser = argparse.ArgumentParser(description='Convert a headered TSV file to a JSON array, preserving quoted fields and Unicode.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    rows = csv.reader(io.StringIO(data), delimiter='\t')
    header = next(rows, [])
    if len(set(header)) != len(header) or '' in header:
        raise ValueError('Column names must be unique and nonempty')
    records = []
    for row in rows:
        if len(row) != len(header):
            raise ValueError(f'Unexpected column count at line {rows.line_num}')
        records.append(dict(zip(header, row)))
    print(json.dumps(records, ensure_ascii=False, indent=2))
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
