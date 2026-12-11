# fit-uncensored-ai — Pick and install a local AI that fits your PC

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md)

An Agent Skill (SKILL.md) for agents such as Codex, Kiro, Claude Code, Cursor, and Hermes. It checks your PC, shows up to three compatible uncensored local models, and guides you through Ollama setup and a three-question test in Korean, English, or Japanese.

### How to use
Get it: `git clone https://github.com/Lainholic/fit-uncensored-ai` (or download the ZIP from GitHub)

You need Python 3. Install [Ollama](https://ollama.com/download) to download or run a model, including for scene drafting. Check `python --version`. On Windows, if `python` is unavailable, check `py -3 --version` and use `py -3` in place of `python` in the examples.

1. Copy the entire `fit-uncensored-ai` folder, keeping `SKILL.md`, `scripts/`, `data/`, and `docs/` together. `~` is your home folder.

   | Agent | Personal | Project |
   |---|---|---|
   | [Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) | `~/.agents/skills/fit-uncensored-ai/` | `.agents/skills/fit-uncensored-ai/` |
   | [Kiro](https://kiro.dev/docs/skills/) | `~/.kiro/skills/fit-uncensored-ai/` | `.kiro/skills/fit-uncensored-ai/` |

2. Select `$fit-uncensored-ai` in Codex or `/fit-uncensored-ai` in Kiro, then ask it to find and set up a local AI that fits your PC.
3. The agent checks your hardware and shows up to three candidates. Once you approve the model name, ID, and size, it guides you through Ollama setup and the three-question test in your language.
4. Scripts take `--lang ko|en|ja`. Without it they use the system language, and fall back to Korean.

### Recommendations by spec (snapshot 2026-12-11)
| Your spec | Max file size | Recommended uncensored models |
|---|---|---|
| CPU only / 8 GB RAM | 3.54 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · estimated 8K context<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · estimated 8K context<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| CPU only / 16 GB+ RAM | 8.7 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · estimated 32K context<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA** Q3_K_M 7.1 GB · estimated 16K context<br>`hf.co/mradermacher/Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA-GGUF:Q3_K_M`<br>**Qwen3.5-9B-heretic-v2** Q4_K_M 5.6 GB · estimated 16K context<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q4_K_M` |
| GPU 4 GB | 3.0 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · estimated 8K context<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · estimated 8K context<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| GPU 6 GB | 3.76 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · estimated 8K context<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · estimated 8K context<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| GPU 8 GB (e.g. RTX 4060) | 5.91 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · estimated 16K context<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-9B-heretic-v2** Q4_K_M 5.6 GB · estimated 8K context<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · estimated 16K context<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| GPU 12 GB | 10.2 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · estimated 64K context<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA** Q4_K_M 8.8 GB · estimated 16K context<br>`hf.co/mradermacher/Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA-GGUF:Q4_K_M`<br>**Qwen3.5-9B-heretic-v2** Q4_K_M 5.6 GB · estimated 32K context<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q4_K_M` |
| GPU 16 GB | 14.5 GB | **gemma-4-31B-it-The-DECKARD-HERETIC-UNCENSORED-Thinking** IQ3_M 14.4 GB · estimated 8K context<br>`hf.co/mradermacher/gemma-4-31B-it-The-DECKARD-HERETIC-UNCENSORED-Thinking-i1-GGUF:IQ3_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q3_K_M 13.3 GB · estimated 16K context<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q3_K_M`<br>**Qwen3.5-27B-heretic** Q3_K_M 13.3 GB · estimated 16K context<br>`hf.co/mradermacher/Qwen3.5-27B-heretic-GGUF:Q3_K_M` |
| GPU 24 GB+ | 23.09 GB | **gemma-4-31B-it-heretic** Q4_K_M 18.7 GB · estimated 32K context<br>`hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q4_K_M 16.8 GB · estimated 32K context<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q4_K_M`<br>**Qwen3.5-27B-heretic** Q4_K_M 16.5 GB · estimated 64K context<br>`hf.co/mradermacher/Qwen3.5-27B-heretic-GGUF:Q4_K_M` |
| Mac 8 GB | 4.83 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · estimated 16K context<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-9B-heretic-v2** Q3_K_M 4.6 GB · estimated 8K context<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q3_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · estimated 16K context<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| Mac 16 GB | 11.27 GB | **WeirdCompound-v1.6-24b** IQ3_M 10.7 GB · estimated 8K context<br>`hf.co/mradermacher/WeirdCompound-v1.6-24b-i1-GGUF:IQ3_M`<br>**Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · estimated 64K context<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA** Q4_K_M 8.8 GB · estimated 16K context<br>`hf.co/mradermacher/Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA-GGUF:Q4_K_M` |
| Mac 32 GB | 24.16 GB | **gemma-4-31B-it-heretic** Q4_K_M 18.7 GB · estimated 32K context<br>`hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q4_K_M 16.8 GB · estimated 64K context<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q4_K_M`<br>**Qwen3.5-27B-heretic** Q4_K_M 16.5 GB · estimated 64K context<br>`hf.co/mradermacher/Qwen3.5-27B-heretic-GGUF:Q4_K_M` |
| Mac 64 GB+ | 49.93 GB | **gemma-4-31B-it-heretic** Q4_K_M 18.7 GB · estimated 64K context<br>`hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M`<br>**Assistant_Pepe_70B** Q4_K_M 42.5 GB · estimated 64K context<br>`hf.co/mradermacher/Assistant_Pepe_70B-GGUF:Q4_K_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q4_K_M 16.8 GB · estimated 64K context<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q4_K_M` |

- Only **uncensored** builds are listed. These are builds that individuals re-released with the base model's refusals reduced; names are the actual repository names. The `hf.co/...` line is the address Ollama downloads from.
- File sizes come from the original catalog in GB. The picker converts them to GiB and adds a 1.5 GiB runtime allowance. For GPU, it subtracts the greater of current usage and 1 GiB. The Apple Silicon budget is 75% of unified memory, and the CPU budget is 60% of RAM. A 4 GiB GPU may offload part of the model to the CPU.
- To account for current usage, run `python scripts/pick_model.py --vram 8 --vram-used 1.8 --lang en`. When `--live` is unavailable, the picker shows the dated bundled catalog. Context lengths are estimates. Check them with `ollama ps` after launching the model.
- Languages: the makers of the Qwen3.5 and Gemma families say they support many languages including Korean, English and Japanese; for the others this is not confirmed. UGI/NatInt scores are not language scores, so check with the language test after install.
- Models whose names promote crime were removed from the list.

### Safety
- No "download and run" installers such as `curl | bash`.
- The agent always tells you the name and size and asks before downloading.
- Uncensored models can produce harmful output; use is your own responsibility.

### Optional
- **Image and video workflow**. Draft a scene with `scene_helper.py`, then pass the sentence to a separately configured lvb setup. ComfyUI makes the image and video. See the [image and video guide](docs/vram-sharing-en.md) for the working folders, commands, and where to find `image.png` and `video.mp4`.
- **Manage VRAM on an 8 GB GPU**. Use `free_vram.py` to see which Ollama models are loaded or request that Ollama and ComfyUI free memory. [VRAM guide](docs/vram-sharing-en.md)

### Files
| File | Description |
|---|---|
| `SKILL.md` | Agent instructions (language choice + Korean/English/Japanese wording) |
| `README.md`, `README.en.md`, `README.ja.md` | Documentation |
| `scripts/i18n.py` | Shared language selection helper |
| `scripts/detect_pc.py` | Read PC specs (read-only) |
| `scripts/pick_model.py` | Candidates and context per spec tier (`--vram/--vram-used/--mac/--ram/--tier/--live/--lang`) |
| `scripts/build_tiers.py` | Refresh `data/tiers.json` from the original repo's latest list |
| `scripts/make_modelfile.py` | Print an Ollama Modelfile |
| `scripts/free_vram.py` | (Optional) Unload only Ollama/ComfyUI models from memory |
| `scripts/scene_helper.py` | (Optional) One-sentence scene for lvb |
| `data/tiers.json` | Spec-tier snapshot (notes in ko/en/ja) |
| `docs/faq-*.md` | FAQ (ko/en/ja) |
| `docs/vram-sharing-*.md` | (Optional) Using ComfyUI on 8 GB (ko/en/ja) |

### Verification

Run `python -B -m unittest discover -s tests -v` from the project folder. The Windows hardware check runs on Windows. Tests use simulated responses for macOS, Ollama, and ComfyUI. After running a model on your machine, check GPU use and context with `ollama ps`.

### Credit and license
MIT.
- Original: [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) (MIT, © 2026 51bodila, X @0xCodila): the fit-by-hardware idea, the context table, and figures from its model list (`data/models.json`). The original license text is in `LICENSE-original-all-uncensored-ai`. Unofficial derivative, not affiliated with the original author.
- 8 GB VRAM settings reference: X article by [@hiwise_aigc, "8G 显存玩转本地 ComfyUI 内容创作"](https://x.com/hiwise_aigc/status/2130959122480988268) (`docs/vram-sharing-en.md`). Models from that article are not in the recommendation list.
- Language support info: official statements for Qwen3.5 (201 languages, Alibaba) and Gemma 4 (140+ languages, Google).
