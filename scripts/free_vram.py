#!/usr/bin/env python3
"""Ollama와 ComfyUI가 잡고 있는 모델(VRAM/RAM)만 내려놓습니다. 프로그램을 끄거나 파일을 지우지 않습니다.
  python free_vram.py            # 둘 다 내리기
  python free_vram.py --status   # Ollama에 올라간 모델만 보기
8GB 카드에서 대화용 LLM을 쓰다가 ComfyUI 작업을 시작하기 직전에 실행하면 VRAM 부족(OOM)을 줄여요.
"""
import argparse, json, sys, urllib.request
from i18n import detect_lang


def call(url, body=None, *, expect_json=True):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data, {"Content-Type": "application/json"} if data else {})
    with urllib.request.urlopen(req, timeout=20) as response:
        if expect_json:
            return json.load(response)


M = {
    "loaded": {"ko": "Ollama에 올라간 모델: ", "en": "Models loaded in Ollama: ", "ja": "Ollama に読み込まれているモデル: "},
    "none": {"ko": "없음", "en": "none", "ja": "なし"},
    "unloaded": {"ko": "  내림 요청 확인: ", "en": "  unload acknowledged: ", "ja": "  解放リクエスト確認: "},
    "unload_failed": {"ko": "  내림 요청 실패: {name} ({error})", "en": "  unload failed: {name} ({error})", "ja": "  解放失敗: {name}（{error}）"},
    "ofail": {"ko": "Ollama 모델 목록 확인 실패: ", "en": "Could not list Ollama models: ", "ja": "Ollama のモデル一覧を確認できませんでした: "},
    "cok": {"ko": "ComfyUI: 모델과 캐시를 내리라고 요청했어요 (프로그램은 그대로 켜져 있어요).", "en": "ComfyUI: asked it to unload models and cache (the app itself stays open).", "ja": "ComfyUI: モデルとキャッシュの解放をリクエストしました（アプリ自体は起動したままです）。"},
    "cfail": {"ko": "ComfyUI 요청 실패: ", "en": "ComfyUI request failed: ", "ja": "ComfyUI へのリクエストに失敗しました: "},
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ollama", default="http://127.0.0.1:11434")
    parser.add_argument("--comfy", default="http://127.0.0.1:8188")
    parser.add_argument("--status", action="store_true")
    parser.add_argument("--lang", choices=("ko", "en", "ja"))
    args = parser.parse_args()
    lang = args.lang or detect_lang([])
    failed = False
    loaded = []
    ollama = args.ollama.rstrip("/")
    try:
        response = call(ollama + "/api/ps")
        models = response.get("models") if isinstance(response, dict) else None
        if not isinstance(models, list) or any(
            not isinstance(model, dict) or not isinstance(model.get("name"), str) or not model["name"]
            for model in models
        ):
            raise ValueError("invalid /api/ps response")
        loaded = [model["name"] for model in models]
        print(M["loaded"][lang] + (", ".join(loaded) or M["none"][lang]))
    except (OSError, ValueError) as exc:
        failed = True
        print(M["ofail"][lang] + str(exc), file=sys.stderr)
    if args.status:
        return int(failed)

    for name in loaded:
        try:
            response = call(ollama + "/api/generate", {"model": name, "keep_alive": 0, "stream": False})
            if not isinstance(response, dict) or response.get("done_reason") != "unload":
                raise ValueError("missing unload acknowledgement")
            print(M["unloaded"][lang] + name)
        except (OSError, ValueError) as exc:
            failed = True
            print(M["unload_failed"][lang].format(name=name, error=exc), file=sys.stderr)
    try:
        call(args.comfy.rstrip("/") + "/free", {"unload_models": True, "free_memory": True}, expect_json=False)
        print(M["cok"][lang])
    except (OSError, ValueError) as exc:
        failed = True
        print(M["cfail"][lang] + str(exc), file=sys.stderr)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
