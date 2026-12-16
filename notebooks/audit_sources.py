"""Profile only the new website downloads; never reads neighboring folders."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw_web'
OUT = ROOT / 'results' / 'preparation'
OUT.mkdir(parents=True, exist_ok=True)
inventory = []
schemas = {}
for path in sorted(RAW.rglob('*.csv')):
    label = str(path.relative_to(RAW)).replace('/', '__').replace('.csv', '')
    rows = 0
    missing = None
    for chunk in pd.read_csv(path, encoding='utf-8-sig', dtype='string', chunksize=100000):
        rows += len(chunk)
        counts = chunk.isna().sum()
        missing = counts if missing is None else missing.add(counts, fill_value=0)
        schemas[str(path.relative_to(RAW))] = list(chunk.columns)
    profile = missing.rename('missing').to_frame()
    profile['missing_fraction'] = profile['missing'] / max(rows, 1)
    profile.to_csv(OUT / f'{label}_profile.csv', index_label='column')
    inventory.append({'file': str(path.relative_to(RAW)), 'rows': rows,
                      'columns': len(missing), 'bytes': path.stat().st_size})
    print(path.name, rows, len(missing), flush=True)
pd.DataFrame(inventory).to_csv(OUT / 'file_inventory.csv', index=False)
(OUT / 'schemas.json').write_text(json.dumps(schemas, indent=2))
