#!/usr/bin/env python3
"""Passengers screened at US airports each day since 2019, from the Transportation Security Administration.

python3 scripts/build.py            fetch the TSA's pages, save them in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, datetime, gzip, html, re, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://www.tsa.gov/travel/passenger-volumes'
FIRST = 2019

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: return urllib.request.urlopen(req, timeout=60).read()
        except OSError as e:
            if i == 4 or 400 <= getattr(e, 'code', 500) < 500: raise
            time.sleep(10 * (i + 1))

if '--offline' not in sys.argv:
    front = fetch(URL)   # the current year; earlier years have a page each, linked from this one
    pages = {'current': front}
    for y in sorted(set(re.findall(r'/travel/passenger-volumes/(\d{4})', front.decode('utf-8', 'replace')))):
        pages[y] = fetch(f'{URL}/{y}'); time.sleep(1)
    assert '2019' in pages and '2025' in pages, sorted(pages)
    for name, body in pages.items():
        rows = re.findall(rb'<tr[^>]*>.*?</tr>', body, re.S)   # keep only the table: the rest of the page changes daily
        (ROOT / 'archive' / f'{name}.html.gz').write_bytes(gzip.compress(b'\n'.join(rows), mtime=0))
day = {}
for f in sorted((ROOT / 'archive').glob('*.html.gz')):
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>', gzip.decompress(f.read_bytes()).decode('utf-8', 'replace'), re.S):
        c = [html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)]
        if not c: continue
        m, d, y = map(int, c[0].split('/')); k = datetime.date(y, m, d); v = int(c[1].replace(',', ''))
        assert len(c) == 2 and 50_000 < v < 6_000_000, c
        assert day.get(k, v) == v, (k, day[k], v)
        day[k] = v
days = sorted(day); assert days[0] == datetime.date(FIRST, 1, 1) and len(days) > 2910, len(days)
gaps = [(a, b) for a, b in zip(days, days[1:]) if (b - a).days != 1]; assert len(gaps) <= 3, gaps
out = []
for i, k in enumerate(days):
    week = days[max(0, i - 6):i + 1]
    out.append([k, day[k], round(sum(day[x] for x in week) / 7) if len(week) == 7 and (k - week[0]).days == 6 else ''])
with open(ROOT / 'data' / 'daily.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['date', 'passengers', 'seven_day_average']); w.writerows(out)
last = days[-1]
with open(ROOT / 'data' / 'yearly.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['year', 'passengers', 'days', 'average_per_day', 'passengers_to_same_date'])
    for y in range(FIRST, last.year + 1):
        ks = [k for k in days if k.year == y]; t = sum(day[k] for k in ks)
        w.writerow([y, t, len(ks), round(t / len(ks)), sum(day[k] for k in ks if (k.month, k.day) <= (last.month, last.day))])
print('daily', len(out), 'to', last, 'gaps', gaps)
