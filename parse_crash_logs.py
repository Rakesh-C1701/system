
#!/usr/bin/env python3
"""Parse an Android-style crash log and extract crash signatures.
This is a simplified parser for demo purposes.
Outputs:
- crashes.csv : csv with signature,count,last_seen
- signatures.txt : human-readable list
"""
import sys, re, csv
from datetime import datetime
LOG_DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})")

def extract_signatures(path):
    # Heuristic: group stack trace by 'FATAL EXCEPTION' blocks and take top 3 stack lines as signature
    with open(path) as f:
        content = f.read()
    blocks = content.split('\n\n')  # crude
    sigmap = {}
    for b in blocks:
        if 'FATAL EXCEPTION' in b or 'SIGSEGV' in b or 'Fatal signal' in b:
            lines = [L for L in b.splitlines() if L.strip()]
            # find timestamp if present
            ts = None
            for L in lines[:3]:
                m = LOG_DATE_RE.search(L)
                if m:
                    ts = m.group(1)
                    break
            # find stack lines (contain at least one '/')
            stacks = [L.strip() for L in lines if '/' in L or 'at ' in L]
            signature = '\\n'.join(stacks[:3]) if stacks else lines[0]
            key = signature.strip()
            rec = sigmap.get(key, {'count':0, 'last_seen':ts})
            rec['count'] += 1
            rec['last_seen'] = ts or rec['last_seen']
            sigmap[key]=rec
    return sigmap

def write_outputs(sigmap):
    rows = []
    for sig,info in sigmap.items():
        rows.append((info['count'], info['last_seen'] or '', sig.replace('\n',' | ')[:200]))
    rows.sort(reverse=True)
    with open('crashes.csv','w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['count','last_seen','signature_preview'])
        w.writerows(rows)
    with open('signatures.txt','w') as f:
        for sig,info in sigmap.items():
            f.write(f"--\nCount: {info['count']}, Last: {info['last_seen']}\n{sig}\n\n")
    print('Wrote crashes.csv and signatures.txt')

if __name__ == '__main__':
    path = 'sample_crash.log'
    if len(sys.argv)>1:
        path = sys.argv[1]
    sigmap = extract_signatures(path)
    write_outputs(sigmap)
