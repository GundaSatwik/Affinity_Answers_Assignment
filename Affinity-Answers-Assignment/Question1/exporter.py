import json
from pathlib import Path

def save_json(data, out_path):
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open('w', encoding='utf8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    print('Exporter stub — use `save_json(data, out_path)` to write results.')
