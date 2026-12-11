#!/usr/bin/env python3
"""내 사양 단계(tier)에 맞는 로컬 LLM 후보를 보여 줍니다. 다운로드/설치는 하지 않습니다.

  python pick_model.py --list                  # 단계 목록
  python pick_model.py --tier gpu8             # 내장 목록(data/tiers.json)에서 8GB GPU 후보
  python pick_model.py --vram 8 --vram-used 1.8 # 총량과 사용량으로 예산 계산 (GiB)
  python pick_model.py --mac 16                # Apple Silicon 통합 메모리 16GB
  python pick_model.py --ram 8                 # GPU 없이 CPU만, RAM 8GB
  python pick_model.py --tier gpu8 --live      # 원작 저장소의 최신 목록(읽기 전용)으로 다시 계산

계산 방식은 원작 all-uncensored-ai(MIT, 51bodila)를 따릅니다.
  GPU 예산: 총 VRAM에서 실제 사용량과 1 GiB 중 큰 값을 뺍니다.
  Apple Silicon은 통합 메모리의 75%, CPU는 RAM의 60%를 예산으로 씁니다.
  파일 크기는 원본 목록의 GB 값입니다. GiB로 바꾸고 실행용 1.5 GiB를 더해 비교합니다.
  기억 길이는 근사치입니다. 모델을 실행한 뒤 ollama ps로 확인합니다.
"""
import argparse, hashlib, json, math, re, sys, urllib.request
from pathlib import Path
from i18n import detect_lang

LIVE_URL = "https://raw.githubusercontent.com/51bodila/all-uncensored-ai/main/data/models.json"
SNAPSHOT = Path(__file__).resolve().parent.parent / "data" / "tiers.json"
GB_TO_GIB = 10**9 / 2**30
RUNTIME_RESERVE_GIB = 1.5
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
QUANT = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")

# id, 이름, 종류, 용량(GB), 예산 비율(GPU는 None), 느림 허용
TIERS = [
    ("cpu8", "CPU만 / RAM 8GB", "cpu", 8, 0.60, False),
    ("cpu16", "CPU만 / RAM 16GB 이상", "cpu", 16, 0.60, False),
    ("gpu4", "GPU 4GB", "gpu", 4, None, True),
    ("gpu6", "GPU 6GB", "gpu", 6, None, False),
    ("gpu8", "GPU 8GB (RTX 4060 등)", "gpu", 8, None, False),
    ("gpu12", "GPU 12GB", "gpu", 12, None, False),
    ("gpu16", "GPU 16GB", "gpu", 16, None, False),
    ("gpu24", "GPU 24GB 이상", "gpu", 24, None, False),
    ("mac8", "Mac 8GB", "mac", 8, 0.75, False),
    ("mac16", "Mac 16GB", "mac", 16, 0.75, False),
    ("mac32", "Mac 32GB", "mac", 32, 0.75, False),
    ("mac64", "Mac 64GB 이상", "mac", 64, 0.75, False),
]
LOW = ("Q2", "IQ2", "UD-Q2")
SKIP_NAME = ("criminal",)

TIER_LABELS = {
    "cpu8": {"ko": "CPU만 / RAM 8GB", "en": "CPU only / 8 GB RAM", "ja": "CPUのみ / RAM 8GB"},
    "cpu16": {"ko": "CPU만 / RAM 16GB 이상", "en": "CPU only / 16 GB+ RAM", "ja": "CPUのみ / RAM 16GB以上"},
    "gpu4": {"ko": "GPU 4GB", "en": "GPU 4 GB", "ja": "GPU 4GB"},
    "gpu6": {"ko": "GPU 6GB", "en": "GPU 6 GB", "ja": "GPU 6GB"},
    "gpu8": {"ko": "GPU 8GB (RTX 4060 등)", "en": "GPU 8 GB (e.g. RTX 4060)", "ja": "GPU 8GB（RTX 4060 など）"},
    "gpu12": {"ko": "GPU 12GB", "en": "GPU 12 GB", "ja": "GPU 12GB"},
    "gpu16": {"ko": "GPU 16GB", "en": "GPU 16 GB", "ja": "GPU 16GB"},
    "gpu24": {"ko": "GPU 24GB 이상", "en": "GPU 24 GB+", "ja": "GPU 24GB以上"},
    "mac8": {"ko": "Mac 8GB", "en": "Mac 8 GB", "ja": "Mac 8GB"},
    "mac16": {"ko": "Mac 16GB", "en": "Mac 16 GB", "ja": "Mac 16GB"},
    "mac32": {"ko": "Mac 32GB", "en": "Mac 32 GB", "ja": "Mac 32GB"},
    "mac64": {"ko": "Mac 64GB 이상", "en": "Mac 64 GB+", "ja": "Mac 64GB以上"},
}

MSG = {
    "head": {"ko": "[{label}] 메모리 예산 {b} GiB, 파일 {m} GB 이하", "en": "[{label}] memory budget {b} GiB, files up to {m} GB", "ja": "[{label}] メモリ予算 {b} GiB、ファイル {m} GB 以下"},
    "slow": {"ko": " (VRAM이 모자라 일부 CPU로 넘어가 느릴 수 있음)", "en": " (VRAM is tight; part may run on the CPU and be slower)", "ja": "（VRAMが足りず一部がCPUで動くため遅くなる可能性あり）"},
    "line": {"ko": "- {name} {params} {quant} {size} GB, 기억 약 {ctx}K{slow}", "en": "- {name} {params} {quant} {size} GB, estimated context {ctx}K{slow}", "ja": "- {name} {params} {quant} {size} GB、推定コンテキスト {ctx}K{slow}"},
    "ref": {"ko": "    모델 ID", "en": "    Model ID", "ja": "    モデルID"},
    "gpu": {"ko": "GPU VRAM", "en": "GPU VRAM", "ja": "GPU VRAM"},
    "mac": {"ko": "Mac 통합 메모리", "en": "Mac unified memory", "ja": "Mac 統合メモリ"},
    "cpu": {"ko": "CPU 전용 RAM", "en": "CPU-only RAM", "ja": "CPU のみの RAM"},
    "snapshot": {"ko": "번들 목록 기준일", "en": "Bundled catalog date", "ja": "同梱リストの基準日"},
    "fallback": {"ko": "최신 목록을 읽을 수 없어 번들 목록을 씁니다.", "en": "Could not load the live catalog. Using the bundled catalog.", "ja": "最新リストを読めなかったため、同梱リストを使います。"},
    "broken": {"ko": "번들 목록을 읽을 수 없어요. 설치 파일이 온전한지 확인해 주세요.", "en": "Could not read the bundled catalog. Check that the package is intact.", "ja": "同梱リストを読めません。パッケージを確認してください。"},
    "empty": {"ko": "현재 메모리 예산에 맞는 후보가 없어요. 여유 메모리나 CPU 단계(--ram)를 확인해 주세요.", "en": "No candidate fits this budget. Check available memory or the CPU tier (--ram).", "ja": "この予算に合う候補がありません。空きメモリまたは CPU 区分（--ram）を確認してください。"},
    "verify": {"ko": "실행 후 ollama ps에서 GPU 사용과 실제 기억 길이를 확인하세요.", "en": "After launch, check GPU usage and the actual context in ollama ps.", "ja": "起動後に ollama ps で GPU 使用率と実際のコンテキスト長を確認してください。"},
    "score": {"ko": "    점수 UGI {u} / NatInt {n} / 답변율 {w}/10", "en": "    scores UGI {u} / NatInt {n} / answered {w}/10", "ja": "    スコア UGI {u} / NatInt {n} / 回答率 {w}/10"},
    "src": {"ko": "    받는 곳: {repo} / 만든 사람: {author} / 바탕 모델 제작: {maker} / 받은 횟수: {dl}",
            "en": "    download: {repo} / made by: {author} / base model by: {maker} / downloads: {dl}",
            "ja": "    入手先: {repo} / 作成者: {author} / ベースモデル: {maker} / ダウンロード数: {dl}"},
    "nodl": {"ko": "정보 없음", "en": "unknown", "ja": "情報なし"},
    "unknown_author": {"ko": "?", "en": "?", "ja": "不明"},
    "notfound": {"ko": "단계를 못 찾았어요. --list 로 단계를 확인하거나, 4GB 미만 GPU는 CPU 단계(--ram)를 쓰세요.",
                 "en": "Couldn't find a matching tier. Use --list to see tiers; for a GPU under 4 GB use the CPU tier (--ram).",
                 "ja": "該当する区分が見つかりませんでした。--list で区分を確認してください。4GB未満のGPUなら CPU の区分（--ram）を使ってください。"},
}  # 이름이 범죄 홍보 성격인 모델은 일반 사용자에게 추천하지 않음


def budget(total, fraction, used=0):
    return total * fraction if fraction is not None else max(total - max(1.0, used), 0)


def ctx_for(b, size):
    left = b - size * GB_TO_GIB - RUNTIME_RESERVE_GIB
    return 8192 if left < 1 else 16384 if left < 3 else 32768 if left < 6 else 65536


def file_limit(b, slow_ok):
    return 3.0 if slow_ok else max(0, b - RUNTIME_RESERVE_GIB) / GB_TO_GIB


def model_ref(repo, quant):
    if isinstance(repo, str) and REPO.fullmatch(repo) and isinstance(quant, str) and QUANT.fullmatch(quant):
        if all(part not in (".", "..") for part in repo.split("/")):
            return f"hf.co/{repo}:{quant}"
    return None


def finite_number(value):
    if type(value) is int:
        return -sys.float_info.max <= value <= sys.float_info.max
    return type(value) is float and math.isfinite(value)


NOTES = {
    "qwen": {
        "ko": "Qwen3.5 계열: 제작사가 한국어·영어·일본어를 포함한 201개 언어 지원이라고 밝힘. 변형판이라 설치 후 시험으로 직접 확인.",
        "en": "Qwen3.5 family: the maker says it supports 201 languages including Korean, English and Japanese. This is a modified build, so check with the language test after install.",
        "ja": "Qwen3.5 系：開発元は韓国語・英語・日本語を含む201の言語に対応と説明しています。派生モデルなので、入れたあと言語テストで確かめてください。",
    },
    "gemma": {
        "ko": "Gemma 계열: 구글이 한국어·영어·일본어를 포함한 140개+ 언어 지원이라고 밝힘. 변형판이라 설치 후 시험으로 직접 확인.",
        "en": "Gemma family: Google says it supports 140+ languages including Korean, English and Japanese. This is a modified build, so check with the language test after install.",
        "ja": "Gemma 系：Google は韓国語・英語・日本語を含む140以上の言語に対応と説明しています。派生モデルなので、入れたあと言語テストで確かめてください。",
    },
    "unknown": {
        "ko": "한국어·일본어 공식 지원 여부 확인 못 함. 설치 후 언어 시험 필수.",
        "en": "Official Korean/Japanese support not confirmed. Run the language test after install.",
        "ja": "韓国語・日本語への公式対応は確認できていません。入れたあと必ず言語テストをしてください。",
    },
}


def family(name):
    n = name.lower()
    if "qwen3.5" in n:
        return "qwen"
    if "gemma-4" in n or "gemma-3" in n:
        return "gemma"
    return "unknown"


def known_ko(name):
    return family(name) != "unknown"


def select(models, tier, b=None):
    _, _, _, total, fraction, slow_ok = tier
    b = budget(total, fraction) if b is None else b
    limit = file_limit(b, slow_ok)

    def cands(allow_low):
        out = []
        for m in models:
            if not isinstance(m, dict) or m.get("platform") != "computer" or m.get("kind") != "uncensored":
                continue
            if not all(isinstance(m.get(key), str) and m[key] for key in ("name", "maker", "params")):
                continue
            if not all(finite_number(m.get(key)) for key in ("ugi", "natint", "w10", "score")):
                continue
            if any(s in m["name"].lower() for s in SKIP_NAME) or not (m["ugi"] and m["natint"]) or m["w10"] < 7:
                continue
            quants = m.get("qs")
            if not isinstance(quants, dict):
                continue
            fit = [(v[0], k) for k, v in quants.items()
                   if isinstance(v, list) and len(v) >= 2 and finite_number(v[0]) and 0 < v[0] <= limit
                   and v[1] == 1 and model_ref(m.get("gguf"), k) and (allow_low or not k.startswith(LOW))]
            if fit:
                out.append((m["score"], m, max(fit)))
        return sorted(out, key=lambda t: -t[0])

    c = cands(False)
    if len(c) < 2:
        c = cands(True)
    unc, seen = [], set()
    for t in c:  # 크기(파라미터)가 다른 후보를 먼저 골라 선택지를 넓힘
        if t[1]["params"] not in seen:
            seen.add(t[1]["params"])
            unc.append(t)
        if len(unc) == 3:
            break
    for t in c:
        if len(unc) < 3 and t not in unc:
            unc.append(t)
    if unc and not any(known_ko(t[1]["name"]) for t in unc):  # 한국어 공식 지원 계열이 하나는 들어가게
        alt = [t for t in c if known_ko(t[1]["name"]) and t not in unc]
        if alt:
            unc[-1] = alt[0]
    items = []
    for _, m, (sz, k) in unc:
        items.append({"name": m["name"], "kind": m["kind"], "maker": m["maker"], "params": m["params"],
                      "quant": k, "size_gb": sz, "context_k": ctx_for(b, sz) // 1024, "ugi": m["ugi"],
                      "natint": m["natint"], "answers_of_10": m["w10"], "vision": m.get("vision"),
                      "model_ref": model_ref(m["gguf"], k), "hf": m.get("hf"), "gguf_repo": m["gguf"],
                      "author": m.get("author"), "downloads": m.get("dl"), "notes": dict(NOTES[family(m["name"])]),
                      "slow": sz * GB_TO_GIB + RUNTIME_RESERVE_GIB > b})
    return tier_result(tier, b, limit, items)


def tier_result(tier, b, limit, items):
    tid, label = tier[:2]
    return {"id": tid, "label": label, "labels": TIER_LABELS[tid], "budget_gb": round(b, 2),
            "max_file_gb": round(limit, 2), "models": items}


def fetch_live():
    with urllib.request.urlopen(LIVE_URL, timeout=12) as response:
        raw = response.read()
    catalog = json.loads(raw)
    models = catalog.get("models") if isinstance(catalog, dict) else None
    if not isinstance(models, list) or not models:
        raise ValueError("invalid source catalog")
    return models, hashlib.sha256(raw).hexdigest()


def read_snapshot(tier, b):
    snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    entries = {item["id"]: item["models"] for item in snapshot["tiers"]}
    primary = entries[tier[0]]
    if not isinstance(primary, list):
        raise ValueError("invalid bundled tier")
    limit = file_limit(b, tier[5])
    items, seen = [], set()
    count = min(len(primary) or 3, 3)
    smaller = [t for t in reversed(TIERS) if t[2] == tier[2] and t[3] < tier[3]]
    groups = [primary, *(entries.get(t[0], []) for t in smaller)]
    if b > budget(tier[3], tier[4]):
        above = next((t[0] for t in TIERS if t[2] == tier[2] and t[3] > tier[3]), None)
        if above in entries:
            groups.insert(0, entries[above])
            count = 3
    for group in groups:
        if not isinstance(group, list):
            continue
        for m in group:
            if not isinstance(m, dict) or not all(isinstance(m.get(key), str) for key in ("name", "params", "maker")):
                continue
            if not all(finite_number(m.get(key)) for key in ("ugi", "natint", "answers_of_10")):
                continue
            ref = model_ref(m.get("gguf_repo"), m.get("quant"))
            size = m.get("size_gb")
            if ref is None or m["gguf_repo"] in seen or not finite_number(size) or not 0 < size <= limit:
                continue
            items.append({**m, "model_ref": ref, "context_k": ctx_for(b, size) // 1024,
                          "slow": size * GB_TO_GIB + RUNTIME_RESERVE_GIB > b})
            seen.add(m["gguf_repo"])
            if len(items) == count:
                break
        if len(items) == count:
            break
    return tier_result(tier, b, limit, items), snapshot["snapshot"]


def find_tier(a):
    if a.tier:
        return next((t for t in TIERS if t[0] == a.tier), None)
    if a.vram is not None:
        pick = [t for t in TIERS if t[2] == "gpu" and t[3] <= a.vram]
    elif a.mac is not None:
        pick = [t for t in TIERS if t[2] == "mac" and t[3] <= a.mac]
    elif a.ram is not None:
        pick = [t for t in TIERS if t[2] == "cpu" and t[3] <= a.ram]
    else:
        return None
    return pick[-1] if pick else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    target = ap.add_mutually_exclusive_group()
    target.add_argument("--list", action="store_true")
    target.add_argument("--tier")
    target.add_argument("--vram", type=float, help="GPU VRAM (GiB)")
    target.add_argument("--mac", type=float, help="Apple Silicon unified memory (GiB)")
    target.add_argument("--ram", type=float, help="RAM for CPU-only mode (GiB)")
    ap.add_argument("--vram-used", type=float, help="VRAM currently in use (GiB, requires --vram)")
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--lang", choices=["ko", "en", "ja"], help="ko | en | ja (default: system language, else ko)")
    a = ap.parse_args()
    L = a.lang or detect_lang([])
    total = next((value for value in (a.vram, a.mac, a.ram) if value is not None), None)
    if total is not None and (not finite_number(total) or total <= 0):
        ap.error("memory must be a positive finite number")
    if a.vram_used is not None and (a.vram is None or not finite_number(a.vram_used) or not 0 <= a.vram_used <= a.vram):
        ap.error("--vram-used requires --vram and must be between 0 and total VRAM")
    if a.list:
        for t in TIERS:
            print(t[0], "-", TIER_LABELS[t[0]][L])
        return
    t = find_tier(a)
    if not t:
        raise SystemExit(MSG["notfound"][L])
    b = budget(t[3] if total is None else total, t[4], a.vram_used or 0)
    res = None
    if a.live:
        try:
            models, _ = fetch_live()
            res = select(models, t, b)
            if not res["models"] and not select(models, TIERS[-1])["models"]:
                raise ValueError("no usable entries in source catalog")
        except (OSError, ValueError):
            res = None
            print(MSG["fallback"][L], file=sys.stderr)
    snapshot_date = None
    if res is None:
        try:
            res, snapshot_date = read_snapshot(t, b)
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            raise SystemExit(MSG["broken"][L])
    label = TIER_LABELS[res["id"]][L] if total is None else f"{MSG[t[2]][L]} {total:g} GiB"
    print(MSG["head"][L].format(label=label, b=res["budget_gb"], m=res["max_file_gb"]))
    if snapshot_date:
        print(f"{MSG['snapshot'][L]}: {snapshot_date}")
    if not res["models"]:
        print(MSG["empty"][L])
        return
    for m in res["models"]:
        slow = MSG["slow"][L] if m.get("slow") else ""
        note = NOTES[family(m["name"])][L]
        print(MSG["line"][L].format(name=m["name"], params=m["params"], quant=m["quant"], size=m["size_gb"], ctx=m["context_k"], slow=slow))
        print(MSG["score"][L].format(u=m["ugi"], n=m["natint"], w=m["answers_of_10"]))
        print(f"{MSG['ref'][L]}: {m['model_ref']}")
        print(MSG["src"][L].format(repo=m["gguf_repo"], author=m.get("author") or MSG["unknown_author"][L], maker=m["maker"],
                                   dl=m.get("downloads") if m.get("downloads") is not None else MSG["nodl"][L]))
        print("   ", note)
    print(MSG["verify"][L])


if __name__ == "__main__":
    main()
