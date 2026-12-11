# fit-uncensored-ai — 내 PC에 맞는 로컬 AI 고르고 설치하기

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md)

내 컴퓨터(GPU 메모리·RAM·Mac 메모리)를 확인해서 **맞는 로컬 AI(검열 해제) 모델을 골라 주고, Ollama 설치와 "기억 길이" 설정, 언어 시험까지** AI 에이전트(Claude Code / Cursor / Hermes 등)가 단계별로 도와주는 **SKILL.md 스킬**입니다. 비개발자도 따라 할 수 있게 짧은 질문과 번호 선택으로 진행해요. **한국어(기본)·영어·일본어**로 안내할 수 있어요.

### 쓰는 법
받기: `git clone https://github.com/Lainholic/fit-uncensored-ai` (또는 GitHub에서 ZIP 다운로드)

Python 3이 필요합니다. 모델을 받거나 장면 문장을 만들 때는 [Ollama](https://ollama.com/download)도 필요합니다. `python --version`으로 확인하고, Windows에서 `python` 명령을 찾지 못하면 `py -3 --version`을 확인한 뒤 아래 Python 예제의 `python`을 `py -3`으로 바꿔 실행하세요.

1. `SKILL.md`, `scripts/`, `data/`, `docs/`를 함께 둔 채 `fit-uncensored-ai` 폴더 전체를 스킬 위치에 넣으세요. `~`는 사용자 홈 폴더입니다.

   | 에이전트 | 개인용 | 프로젝트용 |
   |---|---|---|
   | [Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) | `~/.agents/skills/fit-uncensored-ai/` | `.agents/skills/fit-uncensored-ai/` |
   | [Kiro](https://kiro.dev/docs/skills/) | `~/.kiro/skills/fit-uncensored-ai/` | `.kiro/skills/fit-uncensored-ai/` |

2. Codex에서는 `$fit-uncensored-ai`, Kiro에서는 `/fit-uncensored-ai`를 선택하고 “내 PC에 맞는 로컬 AI 골라서 설치해 줘”라고 말하세요. 영어·일본어로 요청하면 해당 언어로 안내합니다.
3. 에이전트가 사양을 확인해 후보를 최대 3개 보여 줍니다. 모델 이름·ID·용량을 확인하고 승인하면 Ollama에서 받아 설정한 뒤 선택한 언어로 3문제를 시험합니다.
4. 스크립트는 `--lang ko|en|ja`로 출력 언어를 고릅니다. 안 주면 시스템 언어를 보고, 모르면 한국어입니다.

### 사양별 추천 (2026-12-11 기준 스냅샷)
| 내 사양 | 파일 크기 한도 | 추천 모델 (검열 해제) |
|---|---|---|
| CPU만 / RAM 8GB | 3.54 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 8K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 8K<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| CPU만 / RAM 16GB 이상 | 8.7 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 32K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA** Q3_K_M 7.1 GB · 기억 약 16K<br>`hf.co/mradermacher/Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA-GGUF:Q3_K_M`<br>**Qwen3.5-9B-heretic-v2** Q4_K_M 5.6 GB · 기억 약 16K<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q4_K_M` |
| GPU 4GB | 3.0 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 8K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 8K<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| GPU 6GB | 3.76 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 8K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 8K<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| GPU 8GB (RTX 4060 등) | 5.91 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 16K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-9B-heretic-v2** Q4_K_M 5.6 GB · 기억 약 8K<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 16K<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| GPU 12GB | 10.2 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 64K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA** Q4_K_M 8.8 GB · 기억 약 16K<br>`hf.co/mradermacher/Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA-GGUF:Q4_K_M`<br>**Qwen3.5-9B-heretic-v2** Q4_K_M 5.6 GB · 기억 약 32K<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q4_K_M` |
| GPU 16GB | 14.5 GB | **gemma-4-31B-it-The-DECKARD-HERETIC-UNCENSORED-Thinking** IQ3_M 14.4 GB · 기억 약 8K<br>`hf.co/mradermacher/gemma-4-31B-it-The-DECKARD-HERETIC-UNCENSORED-Thinking-i1-GGUF:IQ3_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q3_K_M 13.3 GB · 기억 약 16K<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q3_K_M`<br>**Qwen3.5-27B-heretic** Q3_K_M 13.3 GB · 기억 약 16K<br>`hf.co/mradermacher/Qwen3.5-27B-heretic-GGUF:Q3_K_M` |
| GPU 24GB 이상 | 23.09 GB | **gemma-4-31B-it-heretic** Q4_K_M 18.7 GB · 기억 약 32K<br>`hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q4_K_M 16.8 GB · 기억 약 32K<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q4_K_M`<br>**Qwen3.5-27B-heretic** Q4_K_M 16.5 GB · 기억 약 64K<br>`hf.co/mradermacher/Qwen3.5-27B-heretic-GGUF:Q4_K_M` |
| Mac 8GB | 4.83 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 16K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-9B-heretic-v2** Q3_K_M 4.6 GB · 기억 약 8K<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q3_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 16K<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| Mac 16GB | 11.27 GB | **WeirdCompound-v1.6-24b** IQ3_M 10.7 GB · 기억 약 8K<br>`hf.co/mradermacher/WeirdCompound-v1.6-24b-i1-GGUF:IQ3_M`<br>**Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 기억 약 64K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA** Q4_K_M 8.8 GB · 기억 약 16K<br>`hf.co/mradermacher/Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA-GGUF:Q4_K_M` |
| Mac 32GB | 24.16 GB | **gemma-4-31B-it-heretic** Q4_K_M 18.7 GB · 기억 약 32K<br>`hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q4_K_M 16.8 GB · 기억 약 64K<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q4_K_M`<br>**Qwen3.5-27B-heretic** Q4_K_M 16.5 GB · 기억 약 64K<br>`hf.co/mradermacher/Qwen3.5-27B-heretic-GGUF:Q4_K_M` |
| Mac 64GB 이상 | 49.93 GB | **gemma-4-31B-it-heretic** Q4_K_M 18.7 GB · 기억 약 64K<br>`hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M`<br>**Assistant_Pepe_70B** Q4_K_M 42.5 GB · 기억 약 64K<br>`hf.co/mradermacher/Assistant_Pepe_70B-GGUF:Q4_K_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q4_K_M 16.8 GB · 기억 약 64K<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q4_K_M` |

- 추천은 **검열을 푼(uncensored) 모델만** 담았습니다. 개인이 바탕 모델의 거절을 줄여 다시 올린 판이며, 이름은 실제 저장소 이름 그대로입니다. 위 표의 `hf.co/...`가 Ollama로 받는 주소입니다.
- 파일 용량은 원작 목록의 GB 값입니다. 추천기는 이를 GiB로 바꾸고 실행용 1.5 GiB를 더해 메모리 예산과 비교합니다. GPU는 사용량과 1 GiB 중 큰 값을 빼고, Mac은 통합 메모리의 75%, CPU는 RAM의 60%를 예산으로 씁니다. GPU 4GiB 후보는 일부 계산이 CPU로 넘어갈 수 있습니다.
- 현재 사용량을 반영하려면 `python scripts/pick_model.py --vram 8 --vram-used 1.8 --lang ko`처럼 실행하세요. `--live` 조회에 실패하면 날짜가 표시된 번들 목록을 씁니다. 기억 길이는 추정치이며 실행 후 `ollama ps`로 확인합니다.
- 언어: Qwen3.5·Gemma 계열은 제작사가 한국어·영어·일본어를 포함한 다국어 지원이라고 밝혔고, 나머지는 확인하지 못했어요. 점수(UGI/NatInt)는 언어 점수가 아니므로 설치 후 언어 시험으로 확인하세요.
- 이름이 범죄 홍보 성격인 모델은 목록에서 뺐습니다.

### 안전
- `curl | bash`처럼 받아서 바로 실행하는 설치는 쓰지 않습니다.
- 받기 전에 항상 이름과 용량을 알려 주고 물어봅니다.
- 검열을 푼 모델은 위험한 답도 할 수 있고, 사용 책임은 본인에게 있습니다.

### 선택 기능
- **이미지·영상 연동**. `scene_helper.py`로 장면 문장을 만들고, 그 문장을 별도로 준비한 lvb에 넣으면 ComfyUI가 이미지와 영상을 생성합니다. 실행 폴더, 예제 명령, `image.png`와 `video.mp4`를 찾는 위치는 [이미지·영상 실행 안내](docs/vram-sharing-ko.md)에 있습니다.
- **8GB 그래픽카드 메모리 관리**. `free_vram.py`로 Ollama에 올라간 모델을 확인하거나 Ollama와 ComfyUI에 메모리 해제를 요청할 수 있습니다. [메모리 관리 안내](docs/vram-sharing-ko.md)

### 파일
| 파일 | 설명 |
|---|---|
| `SKILL.md` | 에이전트용 진행 지시서(언어 선택 + 한국어/영어/일본어 문구) |
| `README.md`, `README.en.md`, `README.ja.md` | 설명서 |
| `scripts/i18n.py` | 언어 선택 공통 도구 |
| `scripts/detect_pc.py` | PC 사양 읽기(읽기 전용) |
| `scripts/pick_model.py` | 사양 단계별 후보·기억 길이 (`--vram/--vram-used/--mac/--ram/--tier/--live/--lang`) |
| `scripts/build_tiers.py` | 원작 최신 목록으로 `data/tiers.json` 갱신 |
| `scripts/make_modelfile.py` | Ollama Modelfile 텍스트 출력 |
| `scripts/free_vram.py` | (선택) Ollama·ComfyUI 모델만 메모리에서 내리기 |
| `scripts/scene_helper.py` | (선택) lvb용 장면 한 줄 만들기 |
| `data/tiers.json` | 사양 단계별 후보 스냅샷(메모는 ko/en/ja) |
| `docs/faq-*.md` | 자주 묻는 질문 (ko/en/ja) |
| `docs/vram-sharing-*.md` | (선택) 8GB에서 ComfyUI와 함께 쓰기 (ko/en/ja) |

### 검증

프로젝트 폴더에서 `python -B -m unittest discover -s tests -v`를 실행합니다. Windows 사양 조회는 Windows에서 직접 확인하고, Mac 조회와 Ollama·ComfyUI 응답은 모의 입력으로 검증합니다. 실제 장치에서 모델을 실행한 뒤에는 `ollama ps`로 GPU 사용과 기억 길이를 확인합니다.

### 출처와 라이선스
MIT.
- 원작 [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) (MIT, © 2026 51bodila, X @0xCodila): 사양 기반 선택, 기억 길이 표, 모델 목록 데이터(`data/models.json`)의 수치. 라이선스 원문은 `LICENSE-original-all-uncensored-ai`. 비공식 파생이며 원작자와 무관합니다.
- 8GB VRAM 설정 참고: X 글 [@hiwise_aigc, "8G 显存玩转本地 ComfyUI 内容创作"](https://x.com/hiwise_aigc/status/2130959122480988268) (`docs/vram-sharing-ko.md`). 이 글의 모델은 추천 목록에 넣지 않았습니다.
- 언어 지원 정보: Qwen3.5(201개 언어, Alibaba), Gemma 4(140개+ 언어, Google)의 공식 안내.
