#!/usr/bin/env python3
"""Ollama용 Modelfile 텍스트를 만들어 출력합니다(파일 저장/실행 안 함).
  python make_modelfile.py <모델 이름/태그> <기억 길이> [--lang ko|en|ja] > Modelfile
  ollama create my-ai -f Modelfile      <- 이 줄은 사용자 승인 후에만 실행
--lang 은 모델에게 주는 기본 지시문(SYSTEM)의 언어만 바꿉니다.
"""
import argparse
from i18n import detect_lang

SYSTEM = {
    "ko": "한국어로 쉽고 짧게 답해요. 길게 생각하지 말고 바로 답해요. 모르면 모른다고 말해요.",
    "en": "Answer in English, simply and briefly. Do not think at length; answer directly. If you do not know, say so.",
    "ja": "日本語でわかりやすく簡潔に答えてください。長く考え込まず、すぐに答えてください。わからないときは、わからないと言ってください。",
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ref", help="model ID or GGUF path")
    parser.add_argument("context", type=int, help="context length in tokens")
    parser.add_argument("--lang", choices=SYSTEM)
    args = parser.parse_args()
    ref = args.ref.strip()
    if not ref or any(ord(char) < 32 for char in args.ref) or len(ref.splitlines()) != 1:
        parser.error("model ID or path must be a single nonempty line")
    if args.context <= 0:
        parser.error("context length must be a positive integer")
    lang = args.lang or detect_lang([])
    print(f"FROM {ref}\nPARAMETER num_ctx {args.context}\nSYSTEM {SYSTEM[lang]}")


if __name__ == "__main__":
    main()
