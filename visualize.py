
#!/usr/bin/env python3
"""Simple visualization of crashes.csv produced by parse_crash_logs.py
Produces visualize.png
""" 
import sys, csv
import matplotlib.pyplot as plt

def load_csv(path):
    rows=[]
    with open(path) as f:
        r=csv.DictReader(f)
        for row in r:
            rows.append({'count':int(row['count']), 'last_seen':row['last_seen'], 'sig':row['signature_preview']})
    return rows

def plot(rows, out='visualize.png', topk=10):
    rows = sorted(rows, key=lambda x: x['count'], reverse=True)[:topk]
    labels = [r['sig'][:40]+'...' for r in rows]
    counts = [r['count'] for r in rows]
    plt.figure(figsize=(10,4))
    plt.bar(range(len(counts)), counts)
    plt.xticks(range(len(counts)), labels, rotation=45, ha='right')
    plt.ylabel('Occurrences')
    plt.title('Top recurring crash signatures')
    plt.tight_layout()
    plt.savefig(out)
    print('Wrote', out)

if __name__ == '__main__':
    path='crashes.csv'
    if len(sys.argv)>1:
        path=sys.argv[1]
    rows = load_csv(path)
    plot(rows)
