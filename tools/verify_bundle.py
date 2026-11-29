from pathlib import Path
import csv, hashlib, json
root=Path(__file__).resolve().parents[1]
with (root/'docs/artifact_manifest.csv').open(newline='',encoding='utf-8') as f:
    rows=list(csv.DictReader(f))
for r in rows:
    p=root/r['path']
    assert p.is_file(), f'Missing {p}'
    assert p.stat().st_size==int(r['bytes']), f'Wrong size {p}'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'], f'Hash mismatch {p}'
for p in (root/'notebooks').glob('*.ipynb'):
    data=json.loads(p.read_text(encoding='utf-8'))
    print(p.name, 'executed code cells:', sum(c.get('execution_count') is not None for c in data['cells'] if c['cell_type']=='code'))
print(f'Verified {len(rows)} manifest entries.')
