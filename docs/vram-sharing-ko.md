# 이미지·영상 실행과 8GB 그래픽카드 메모리 관리

## 이미지와 영상 만들기

1. **준비합니다.** 이 스킬의 장면 도우미에는 실행 중인 Ollama와 설치된 모델(`my-ai` 또는 `--model`로 지정한 이름)이 필요합니다. 생성은 별도의 lvb에서 수행합니다. [lvb 설치 안내](https://github.com/Lainholic/lvb/blob/main/AGENT_SETUP.md)에 따라 ComfyUI, PromptMill, 이미지 태거와 생성 모델을 준비하고, `config.example.json`을 바탕으로 `config.json`과 이미지 워크플로를 본인 PC에 맞게 설정하세요.
2. **`fit-uncensored-ai` 폴더에서** 아이디어를 장면 문장으로 다듬습니다. 도우미는 답변 후 모델 해제를 Ollama에 요청합니다. 두 번째 명령은 현재 올라간 모델을 조회합니다.

   ```sh
   python scripts/scene_helper.py "비 오는 창가의 고양이" --lang ko
   python scripts/free_vram.py --status --lang ko
   ```

3. **`make_video.py`와 `config.json`이 있는 lvb 폴더에서** 아래 예문의 장면을 2단계에서 출력된 문장으로 바꿔 실행합니다. `--frames 49`는 짧은 시험에 쓰는 프레임 수입니다.

   ```sh
   python make_video.py "비 오는 창가에서 고양이가 빗소리에 고개를 든다." --frames 49
   ```

4. **결과를 확인합니다.** lvb가 시작 이미지 `image.png`를 먼저 만들고, 그 이미지를 써서 `video.mp4`를 생성합니다. 성공하면 터미널에 표시된 `OUTPUT_DIR`에서 두 파일을 열어 볼 수 있습니다. 예시 설정의 기본 경로는 lvb 폴더 아래 `output/<실행 시각>/`입니다. [lvb 실행 소스](https://github.com/Lainholic/lvb/blob/main/make_video.py) · [예시 설정](https://github.com/Lainholic/lvb/blob/main/config.example.json)

작업이 끝난 뒤 두 앱의 모델과 캐시를 비우려면 `fit-uncensored-ai` 폴더에서 `python scripts/free_vram.py --lang ko`를 실행합니다.

## 근거와 한계
- 아래 "글에서 가져온 것"은 X 글 [8G 显存玩转本地 ComfyUI 内容创作: 45 组实测…](https://x.com/hiwise_aigc/status/2130959122480988268) (@hiwise_aigc, 2026-12-10)의 실측을 쉬운 말로 옮긴 것입니다. 글쓴이 PC는 **RTX 5060 8GB + RAM 32GB**이고, 글의 영상 모델(MiniMax H3 계열)은 이 스킬이 추천하지 않으며 모델별 전용 설정(Chunked FFN 등)은 옮기지 않았습니다.
- 내 PC가 **RAM 16GB**라면 글쓴이보다 여유가 적습니다. 큰 모델 파일(수십 GB)을 RAM으로 넘겨 쓰는 방식은 같은 속도가 안 나올 수 있어요.

## 글에서 가져온 것 (8GB, 한 대의 PC로 45번 실험, 메모리 부족 0회)
| 할 일 | 쉬운 설명 | 글의 실측/값 |
|---|---|---|
| 줄인(양자화) 모델 쓰기 | 원본(BF16/FP16) 대신 INT8·4비트·GGUF Q4 같은 가벼운 파일 | int8/w4a8/nvfp4/GGUF Q4_K 권장, 원본 직접 로드는 피함 |
| 한 번에 하나만 | ComfyUI 대기열에 일을 하나씩만 | 작업이 끝날 때마다 `/free`로 모델과 캐시 내리기 |
| 외부 AI는 따로 | 음성·음악 같은 다른 AI는 ComfyUI와 **동시에** 켜지 않기 | 서로 번갈아 실행. 음성 AI는 별도 파이썬 환경(.venv)에 두어 ComfyUI 환경이 망가지지 않게 |
| 디코딩 쪼개기 | 영상 마무리 단계에서 메모리가 가장 튄다 | VAEDecodeTiled: tile_size 512, overlap 64, temporal_size 32, temporal_overlap 8 |
| 작게 만들고 키우기 | 480p 근처로 만들고 2배 확대 | RealESRGAN_x2(64MB)를 60~120프레임씩 나눠 확대 → 최대 약 3.6~4.2GiB만 사용 |
| 사용량 확인 | 8GB 카드는 실제 8,151MiB | 전 과정 최대치 7.2~7.8GiB 안에서 유지 |

### ComfyUI 비우기 요청 (글이 쓴 방식)
`POST http://127.0.0.1:8188/free` 에 `{"unload_models": true, "free_memory": true}` — `scripts/free_vram.py`가 이걸 대신 보냅니다. 프로그램은 꺼지지 않습니다.

## 글에 없는, 일반적으로 알려진 옵션 (필요할 때만)
- ComfyUI 실행 옵션: `--lowvram`(모자랄 때 일부를 RAM으로), `--reserve-vram 1`(다른 프로그램용으로 1GB 남겨 둠), `--disable-smart-memory`(모델을 바로바로 내림). 자주 터질 때만 하나씩 시험하세요. 속도가 느려질 수 있어요.
- Ollama: 모델을 계속 올려 두지 않게 `OLLAMA_KEEP_ALIVE=0`(환경변수), 지금 올라간 모델 확인은 `ollama ps`, 내리기는 `ollama stop 모델이름`. `scene_helper.py`는 답변 후 모델 해제를 요청합니다.

## 내 RAM이 적을 때 (16GB 이하)
- 영상 모델은 GGUF Q4급을 유지하고, 해상도·프레임 수를 먼저 줄이세요(예: `--frames 49`).
- 브라우저·게임 등 다른 큰 프로그램을 닫고 시험하세요.
- 작업 중 윈도우가 느려지면 중단하고 더 작게 다시 하세요. (RAM 부족은 글에서 다루지 않은 부분이라 숫자를 제시하지 않아요.)
