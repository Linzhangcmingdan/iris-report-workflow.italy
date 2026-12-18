"""Validate one normalized project scenario. See references/analysis.md."""
import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation


def check(row):
    def num(key, optional=False):
        raw = (row[key] or '').strip()
        if optional and not raw:
            return Decimal(0)
        value = Decimal(raw)
        if not value.is_finite():
            raise ValueError(key)
        return value

    e, g, b, l, c = (num(k) for k in (
        'export_mwh', 'green_mwh', 'gray_mwh', 'curtail_mwh', 'purchase_eur'))
    d = e - g - b
    if min(d, g, b, l, c) < 0 or (not b and c):
        raise ValueError('check energy allocation or purchase sign/timing')
    sales = sum(q * num(k, q == 0) for q, k in
                [(d, 'pv_price'), (g, 'green_price'), (b, 'gray_spread')])
    net = num('gross_eur') - c
    return d, net / (e + l) if e + l else '', sales - net, net + num('other_eur') - num('total_eur')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    parser.add_argument('--years', type=int, default=30)
    args = parser.parse_args()
    if args.years < 1:
        parser.error('years must be positive')
    with open(args.file, encoding='utf-8-sig', newline='') as source:
        rows = list(csv.DictReader(source))
    if len(rows) != args.years:
        parser.error(f'expected {args.years} rows, got {len(rows)}')
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['year', 'pv_mwh', 'net_capture_incl_curtail', 'sales_diff_eur', 'total_diff_eur'])
    failed = False
    for i, row in enumerate(rows, 1):
        try:
            if None in row or int(row['year']) != i:
                raise ValueError('column count or operating year sequence')
            values = check(row)
        except (KeyError, InvalidOperation, ValueError, TypeError) as exc:
            parser.error(f'row {i+1}: {exc}')
        writer.writerow([i, *values])
        if max(map(abs, values[-2:])) > Decimal('0.01'):
            print(f'year {i}: reconciliation failed', file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
