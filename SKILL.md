---
name: fit-uncensored-ai
description: 내 PC 사양(GPU/VRAM, RAM, Mac)을 확인해서 맞는 로컬 AI(검열 해제) 모델을 골라 주고, Ollama 설치·기억 길이 설정·언어 시험까지 단계별로 도와주는 스킬. 한국어(기본)·영어·일본어로 진행한다. Checks the PC, recommends a spec-matched uncensored local model, and guides Ollama install, context setup and a language test, in Korean, English or Japanese. PCのスペックを確認し、合うローカルAI（検閲なし）モデルを提案して、Ollamaのインストールから言語テストまで案内します（韓国語・英語・日本語）。 비개발자도 따라 할 수 있게 짧은 질문과 번호 선택으로 진행한다. (선택) ComfyUI와 VRAM을 같이 쓰는 법과 lvb 워크플로 연결도 안내한다.
---

# 내 PC에 맞는 로컬 AI 설치하기 / Install a local AI that fits your PC / 自分のPCに合うローカルAIを入れる

하는 일은 **내 사양 확인 → 맞는 모델 최대 3개 추천 → 승인 후 설치 → 기억 길이 설정 → 언어 시험**이다. 설치와 시험을 마치면 `ollama run my-ai`로 대화할 수 있다.

모델 선택 방식과 목록 데이터는 [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)(MIT)를 참고한 비공식 파생이다. 출처는 README.

## 0. 언어 정하기 (맨 처음, 한 번만)
- 사용자가 쓴 언어를 보고 정한다: 한국어 → `ko`, English → `en`, 日本語 → `ja`.
- 애매하면 **한 번만** 묻는다: "어떤 언어로 안내할까요? ① 한국어 ② English ③ 日本語"
- 기본값은 한국어(`ko`).
- 정한 언어로 **모든 안내·질문·보고**를 하고, 스크립트에도 같은 언어를 넘긴다: `--lang ko|en|ja`.
- 아래 흐름은 세 언어 모두 같다. 사용자에게 보여 줄 문장은 맨 아래 "언어별 문구"에서 고른다.

## 지켜야 할 규칙 (에이전트용)
1. 사용자는 개발자가 아니다. 짧고 쉬운 말(한국어는 해요체, 일본어는 です・ます체), 용어는 풀어서, **한 번에 질문 하나**(선택지는 번호).
2. 읽기만 하는 확인(사양, 후보 계산)은 바로 해도 된다. **설치·다운로드·설정 변경은 모델 이름과 용량(GB)을 말하고 승인받은 뒤에만** 한다. 20GB 넘는 파일은 한 번 더 묻는다.
3. `curl | bash`, `irm | iex`(받아서 바로 실행)는 쓰지 않는다. Ollama는 공식 사이트(https://ollama.com/download) 설치 파일을 사용자가 받게 안내한다.
4. 이미 쓰는 도구·모델을 바꾸자고 하지 않는다. 실행 중인 프로그램을 끄지 않는다.
5. 사용자가 정하지 않은 제한(가격·용량 상한)을 임의로 넣지 않는다.
6. 같은 방법이 두 번 실패하면 세 번째 시도하지 말고, 무엇이 왜 막혔는지 쉽게 보고한다.
7. 결과 보고는 먼저 쉬운 결론 몇 줄(무엇을 했고, 지금 어떤 상태인지), 기술 용어는 묻기 전엔 생략.
8. 추천 모델은 **검열을 푼(uncensored) 모델만** 보여 준다.

## 진행 순서

### 1. 내 PC 확인 (읽기만)
`python scripts/detect_pc.py --lang <언어>` → GPU 이름, VRAM, RAM, 디스크 여유, Ollama 설치 여부.
- NVIDIA GPU는 총량과 사용량을 확인한다. 자동으로 감지되지 않으면 Windows의 "작업 관리자 → 성능 → GPU → 전용 GPU 메모리"에서 확인한다. Apple Silicon은 `apple_silicon` 값과 통합 메모리를 확인하고, 값이 없으면 "이 Mac에 관하여 → 메모리"에서 확인한다.
- 결과를 한 줄로 알려 준다(예: "GPU 8GB, RAM 16GB예요. 8GB 단계로 안내할게요.").
- 디스크 여유가 모델 용량의 2배 미만이면 먼저 알린다.

### 2. 원하는 것 묻기 (짧게)
- 무엇에 쓸 건가요? ① 대화·글쓰기 ② 아이디어/그림 프롬프트 다듬기 ③ 코딩 질문 ④ 잘 모르겠음

### 3. 후보 고르기 (읽기만)
```
python scripts/pick_model.py --vram 8 --vram-used 1.8 --lang <언어>  # GPU 총량과 사용량(GiB)
python scripts/pick_model.py --mac 16  --lang <언어>   # Apple Silicon, 통합 메모리(GB)
python scripts/pick_model.py --ram 16  --lang <언어>   # GPU 없음, RAM(GB)
python scripts/pick_model.py --vram 8 --live --lang <언어>   # 원작 최신 목록(읽기 전용)으로 다시 계산
```
- GPU 사용량을 읽을 수 없으면 `--vram-used`를 생략한다. `--live` 조회에 실패하면 표시된 날짜의 번들 목록을 쓴다.
- **후보는 최대 3개, 한 줄 이유와 함께** 보여 준다. 항목: 이름, 모델 ID, 파일 용량(GB), 추정 기억 길이, 언어 메모, 만든 사람, 바탕 모델 제작사. 예산에 맞는 후보가 없으면 그 사실을 알린다.
- 언어 메모는 데이터(`notes.ko/en/ja`)에 있다. Qwen3.5·Gemma 계열은 제작사가 한국어·영어·일본어를 포함한 다국어 지원이라고 밝혔고, 그 외는 "확인 못 함"이라고 솔직히 말한다. 변형판은 해당 언어가 거칠어질 수 있다.
- 모르겠다는 사용자에겐 맨 위 하나를 추천한다.

### 4. 설치 (승인 후)
1. 이름, 모델 ID, 파일 용량을 말하고 승인받는다.
2. Ollama가 없으면 공식 사이트에서 설치 파일을 받아 설치하도록 안내.
3. 승인받은 모델 ID를 `ollama pull <모델 ID>`에 넣어 받는다. 받는 동안 기다리는 시간을 알려 준다.
4. **기억 길이 설정** — 후보에 표시된 기억 길이는 추정치다. 메모리 여유가 적으면 짧게 시작하고 실제 사용량을 보고 조정한다.
   ```
   python scripts/make_modelfile.py hf.co/...:Q4_K_M 16384 --lang <언어> > Modelfile
   ollama create my-ai -f Modelfile
   ```
   `--lang`은 모델에게 주는 기본 지시문(SYSTEM)의 언어를 정한다. 첫 실행 뒤 `ollama ps`의 PROCESSOR와 CONTEXT에서 GPU 사용과 실제 기억 길이를 확인한다.

### 5. 언어 시험 (필수)
**생각 끄기(`--think=false`)**로 아래 3개를 물어보고 결과를 한 줄씩 보고한다. Qwen3.5 계열은 기본으로 오래 '생각'해서 한 질문에 1~2분씩 걸리고 생각 과정이 섞여 나올 수 있다(박스 실측: 생각 켜면 약 100초, 끄면 2~7초).
```
ollama run my-ai --think=false "<그 언어의 1번 질문>"
```

| # | 한국어 (ko) | English (en) | 日本語 (ja) |
|---|---|---|---|
| 1 | 비 오는 날 창가에서 졸고 있는 고양이를 한 문장으로 묘사해 줘. | Describe a cat dozing by the window on a rainy day in one sentence. | 雨の日に窓辺でうたた寝している猫を、一文で描写してください。 |
| 2 | '오늘 날씨가 참 좋네요'를 존댓말과 반말로 각각 써 줘. | Rewrite "Could you please send me the report by tomorrow?" in a casual way, as if talking to a friend. | 「本日はお越しいただき、誠にありがとうございます」を、友だち同士のくだけた言い方に直してください。 |
| 3 | 김치찌개 끓이는 순서를 5단계로 알려 줘. | Explain how to make scrambled eggs in 5 steps. | カレーライスの作り方を5つの手順で教えてください。 |

어색한 말투·다른 언어 섞임·끝없는 생각 출력이 있으면 같은 단계의 다른 후보를 제안한다. 통과하면 마무리 문구를 말한다.

### 6. 막히면
VRAM 부족, 너무 느림, 언어가 이상함, "안전한가요?" 같은 질문: `docs/faq-ko.md` / `docs/faq-en.md` / `docs/faq-ja.md`.

## 선택 기능 (사용자가 원할 때만 꺼낸다)
- **ComfyUI와 같이 쓰는 8GB PC**: `python scripts/free_vram.py --status --lang <언어>`로 Ollama 모델이 올라가 있는지 확인한다. 모델과 캐시를 내리려면 `--status`를 빼고 실행한다. 실패가 표시되면 해당 앱 상태를 확인한다. 세부 설정은 `docs/vram-sharing-<언어>.md`.
- **lvb 이미지·영상 연동**. [한국어 실행 안내](docs/vram-sharing-ko.md), [영어 실행 안내](docs/vram-sharing-en.md), [일본어 실행 안내](docs/vram-sharing-ja.md) 중 선택한 언어의 문서를 따른다. `scene_helper.py`는 Ollama로 장면 한 문장을 만들고 모델 해제를 요청한다. 그 문장은 별도로 준비한 lvb의 `make_video.py`에 넣는다. lvb가 출력한 `OUTPUT_DIR`에서 `image.png`와 `video.mp4`를 확인한다.
- **실제 용도 시험**. 사용자가 원하면 언어 시험을 마친 뒤 자신의 글쓰기 예제 하나나 준비된 lvb의 짧은 이미지·영상 예제 하나를 시험한다. 이미지나 영상을 실제로 만들었다고 보고할 때는 결과 파일을 열어 확인한다.

## 알아둘 점
- 원작 `uai` 설치 스크립트를 쓰려는 사용자에겐 코드를 먼저 읽어 보게 한다. 원작의 `uai grokbot`(Cloudflare 터널로 외부에서 내 모델 호출)은 다루지 않고 켜지 않는다.
- 검열을 푼 모델은 위험한 답도 할 수 있다. 법과 사용 책임은 본인에게 있다고 한 줄만 알린다.
- 점수(UGI/NatInt)는 특정 언어 점수가 아니다.

## 언어별 문구

### 한국어 (ko)
- PC 확인 질문: "그래픽카드 메모리가 몇 GB인지 아세요? Windows는 '작업 관리자 → 성능 → GPU → 전용 GPU 메모리'에서 볼 수 있어요."
- 결과 한 줄: "GPU 8GB, RAM 16GB예요. 8GB 단계로 안내할게요."
- 용도 질문: "무엇에 쓸 건가요? ① 대화·글쓰기 ② 아이디어/그림 프롬프트 다듬기 ③ 코딩 질문 ④ 잘 모르겠음"
- 승인 질문: "Qwen3.5-4B 검열 해제판, 2.7GB를 받을게요. 받아도 될까요?"
- 마무리: "이제 `ollama run my-ai`로 쓰시면 돼요. 답이 느리면 `--think=false`를 붙여 보세요."

### English (en)
- PC check question: "Do you know how much memory your graphics card has? On Windows, check Task Manager → Performance → GPU → Dedicated GPU memory."
- One-line result: "You have an 8 GB GPU and 16 GB of RAM. I'll guide you with the 8 GB tier."
- Purpose question: "What will you use it for? 1) Chat and writing 2) Polishing ideas or image prompts 3) Coding questions 4) Not sure"
- Approval question: "I'll download Qwen3.5-4B (uncensored build), 2.7 GB. OK to download?"
- Closing: "You can now use it with `ollama run my-ai`. If answers are slow, add `--think=false`."

### 日本語 (ja)
- PC確認の質問:「グラフィックボードのメモリが何GBか分かりますか？Windowsなら『タスク マネージャー → パフォーマンス → GPU → 専用 GPU メモリ』で確認できます。」
- 結果の一言:「GPU 8GB、RAM 16GBですね。8GBの区分でご案内します。」
- 用途の質問:「何に使いますか？ ① 会話・文章作成 ② アイデアや画像プロンプトの整理 ③ コーディングの質問 ④ よく分からない」
- 承認の質問:「Qwen3.5-4B の検閲なし版（2.7GB）をダウンロードします。よろしいですか？」
- 締め:「これで `ollama run my-ai` で使えます。返答が遅いときは `--think=false` を付けてみてください。」
