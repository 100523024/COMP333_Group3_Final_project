"""Download original data directly from Football-Data and Kaggle.

Run from the repository root. Standard-library Python only.
Scope assumption: completed seasons 2015/16 through 2025/26.
"""
from pathlib import Path
from urllib.request import urlopen, Request
from datetime import datetime, timezone
import hashlib
import json
import shutil
import zipfile
import ssl

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw_web'
RAW.mkdir(parents=True, exist_ok=True)
manifest = []
# Use macOS's CA bundle when Python's separate certificate bundle is unavailable.
context = ssl.create_default_context(cafile='/etc/ssl/cert.pem') if Path('/etc/ssl/cert.pem').exists() else ssl.create_default_context()

def download(url, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    if not destination.exists():
        temporary = destination.with_suffix(destination.suffix + '.part')
        request = Request(url, headers={'User-Agent': 'COMP333-course-project/1.0'})
        with urlopen(request, timeout=180, context=context) as response, temporary.open('wb') as out:
            shutil.copyfileobj(response, out)
        temporary.replace(destination)
    digest = hashlib.sha256()
    with destination.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    manifest.append({'source_url': url, 'file': str(destination.relative_to(ROOT)),
                     'bytes': destination.stat().st_size, 'sha256': digest.hexdigest(),
                     'recorded_at_utc': datetime.now(timezone.utc).isoformat()})
    (RAW / 'download_manifest.json').write_text(json.dumps(manifest, indent=2))
    print(destination.name, destination.stat().st_size, flush=True)

for year in range(2015, 2026):
    season = f'{year % 100:02d}{(year + 1) % 100:02d}'
    for division in ['E0', 'F1', 'SP1', 'D1', 'I1']:
        download(f'https://www.football-data.co.uk/mmz4281/{season}/{division}.csv',
                 RAW / 'football_data' / season / f'{division}.csv')
download('https://www.football-data.co.uk/notes.txt', RAW / 'football_data_notes.txt')
archive = RAW / 'player-scores.zip'
download('https://www.kaggle.com/api/v1/datasets/download/davidcariboo/player-scores', archive)
with zipfile.ZipFile(archive) as zipped:
    print('Kaggle archive:', [(x.filename, x.file_size) for x in zipped.infolist()], flush=True)
    # Extract only CSV files, and reject paths outside this download directory.
    folder = RAW / 'transfermarkt'
    folder.mkdir(exist_ok=True)
    for item in zipped.infolist():
        if item.filename.endswith('.csv'):
            target = (folder / item.filename).resolve()
            if not target.is_relative_to(folder.resolve()):
                raise ValueError('Unsafe archive path')
            zipped.extract(item, folder)
