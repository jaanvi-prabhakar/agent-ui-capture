import json
import time
from pathlib import Path


def capture_checkpoint(page, out_dir: Path, step: int, note: str):
    stamp = f"{step:02d}_{note}"
    png = out_dir / f"{stamp}.png"
    dom = out_dir / f"{stamp}.dom.html"
    meta = out_dir / f"{stamp}.json"

    page.screenshot(path=str(png), full_page=True)
    html = page.content()
    dom.write_text(html, encoding="utf-8")

    data = {
        "step": step,
        "note": note,
        "url": page.url,
        "timestamp": time.time(),
    }

    meta.write_text(json.dumps(data, indent=2), encoding="utf-8")
