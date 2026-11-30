"""Immutable per-invocation evidence, separate from latest-result convenience files."""
from datetime import datetime, timezone
import json
from pathlib import Path
from uuid import uuid4


def archive_run(root, name, data):
    timestamp = datetime.now(timezone.utc).isoformat()
    run_id = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ') + '-' + uuid4().hex[:8]
    directory = Path(root) / 'results' / 'runs' / run_id
    directory.mkdir(parents=True, exist_ok=False)
    output = directory / Path(name).name
    output.write_text(json.dumps(data, indent=2), encoding='utf-8')
    (directory / 'manifest.json').write_text(json.dumps({
        'run_id': run_id, 'recorded_at_utc': timestamp,
        'artifact': output.name, 'original_path': name,
        'review_status': 'unreviewed',
    }, indent=2), encoding='utf-8')
    return output
