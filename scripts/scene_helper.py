#!/usr/bin/env python3
"""대충 쓴 한글 아이디어를 lvb(make_video.py)에 넣을 '장면 한 줄'로 바꿔 줍니다.
기본값은 내 PC의 Ollama(my-ai)입니다. keep_alive=0으로 사용 후 메모리 해제를 요청합니다.
PromptMill은 건드리지 않아요. 이 결과를 기존처럼 python make_video.py "<장면 한 줄>" 에 넣으면 됩니다.

  python scene_helper.py "고양이가 비 오는 창가에서 졸다가 깜짝 놀람" [--model my-ai]
"""
import argparse, json, re, urllib.request
from i18n import detect_lang

PROMPT = {
    "ko": ("다음 아이디어를 그림과 영상으로 만들기 좋은 한국어 한 문장으로 바꿔 줘. "
           "누가/어디서/무슨 동작인지 분명하게, 40자~80자, 설명 없이 문장만 출력.\n아이디어: {idea}"),
    "en": ("Rewrite the following idea as one English sentence that works well for making an image and a video. "
           "Make clear who, where and what action, keep it to one sentence, and output only that sentence with no explanation.\nIdea: {idea}"),
    "ja": ("次のアイデアを、画像や動画づくりに使いやすい日本語の一文に書き換えてください。"
           "だれが・どこで・どんな動きをするかがわかるようにし、説明は付けずに一文だけ出力してください。\nアイデア: {idea}"),
}
CONNECTION_ERROR = {
    "ko": "Ollama에 연결하지 못했어요 ({e}). Ollama가 켜져 있고 모델 이름이 맞는지 확인해 주세요.",
    "en": "Could not reach Ollama ({e}). Check that Ollama is running and the model name is correct.",
    "ja": "Ollama に接続できませんでした（{e}）。Ollama が起動しているか、モデル名が正しいか確認してください。",
}
INCOMPLETE = {
    "ko": "Ollama에서 완성된 장면 문장을 받지 못했어요.",
    "en": "Ollama did not return a complete scene sentence.",
    "ja": "Ollama から完成した場面の文を受け取れませんでした。",
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("idea")
    parser.add_argument("--model", default="my-ai")
    parser.add_argument("--url", default="http://127.0.0.1:11434")
    parser.add_argument("--lang", choices=PROMPT)
    args = parser.parse_args()
    idea = args.idea.strip()
    if not idea:
        parser.error("idea must not be empty")
    lang = args.lang or detect_lang([])
    body = json.dumps({"model": args.model, "prompt": PROMPT[lang].format(idea=idea), "stream": False,
                       "keep_alive": 0, "think": False, "options": {"temperature": 0.7}}).encode()
    try:
        request = urllib.request.Request(args.url.rstrip("/") + "/api/generate", body,
                                         {"Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=300) as response:
            result = json.load(response)
    except OSError as exc:
        raise SystemExit(CONNECTION_ERROR[lang].format(e=exc))
    except ValueError:
        raise SystemExit(INCOMPLETE[lang])
    if not isinstance(result, dict) or result.get("error") or result.get("done") is not True or result.get("done_reason") == "length":
        raise SystemExit(INCOMPLETE[lang])
    text = result.get("response")
    if not isinstance(text, str):
        raise SystemExit(INCOMPLETE[lang])
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S | re.I)
    if not text.strip() or re.search(r"</?think>", text, flags=re.I):
        raise SystemExit(INCOMPLETE[lang])
    print(" ".join(text.split()))


if __name__ == "__main__":
    main()
