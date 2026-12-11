#!/usr/bin/env python3
"""원작 최신 목록(읽기 전용)으로 data/tiers.json 을 다시 만듭니다. 사람이 가끔 돌려서 스냅샷을 갱신할 때만 씁니다."""
import datetime, json, os, tempfile
from pathlib import Path
from pick_model import LIVE_URL, SNAPSHOT, TIERS, fetch_live, select


def refresh(path=SNAPSHOT):
    models, digest = fetch_live()
    tiers = [select(models, tier) for tier in TIERS]
    if not any(tier["models"] for tier in tiers):
        raise ValueError("source catalog has no usable candidates")
    out = {
        "_note": "all-uncensored-ai (MIT, 51bodila). 파일 크기 GB, 메모리 예산 GiB. 적합 여부와 기억 길이는 근사치.",
        "source": "https://github.com/51bodila/all-uncensored-ai",
        "source_data_url": LIVE_URL,
        "source_sha256": digest,
        "snapshot": datetime.date.today().isoformat(),
        "tiers": tiers,
    }
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
            temp = Path(f.name)
            json.dump(out, f, ensure_ascii=False, indent=1)
            f.write("\n")
        os.replace(temp, path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        refresh()
    except (OSError, ValueError) as exc:
        raise SystemExit(f"스냅샷 갱신 실패. 기존 목록을 유지합니다. ({exc})")
    print("saved", SNAPSHOT)
