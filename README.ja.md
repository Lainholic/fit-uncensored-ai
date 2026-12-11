# fit-uncensored-ai — 自分のPCに合うローカルAIを選んでインストール

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md)

自分のPC（GPUメモリ・RAM・Macのメモリ）を確認して、**合うローカルAI（検閲なし）モデルを選び、Ollamaのインストール、「コンテキスト長」の設定、言語テストまで**、AIエージェント（Claude Code / Cursor / Hermes など）が順番に手伝ってくれる **SKILL.md スキル**です。開発者でなくても進められるように、短い質問と番号での選択で進みます。**韓国語（標準）・英語・日本語**で案内できます。

### 使い方
入手: `git clone https://github.com/Lainholic/fit-uncensored-ai`（または GitHub から ZIP をダウンロード）

Python 3 が必要です。モデルのダウンロードやシーン文の作成には [Ollama](https://ollama.com/download) も使います。`python --version` で確認してください。Windows で `python` が見つからない場合は `py -3 --version` を確認し、例の `python` を `py -3` に置き換えます。

1. `SKILL.md`、`scripts/`、`data/`、`docs/` をまとめたまま、`fit-uncensored-ai` フォルダ全体をコピーします。`~` はホームフォルダです。

   | エージェント | 個人用 | プロジェクト用 |
   |---|---|---|
   | [Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) | `~/.agents/skills/fit-uncensored-ai/` | `.agents/skills/fit-uncensored-ai/` |
   | [Kiro](https://kiro.dev/docs/skills/) | `~/.kiro/skills/fit-uncensored-ai/` | `.kiro/skills/fit-uncensored-ai/` |

2. Codex では `$fit-uncensored-ai`、Kiro では `/fit-uncensored-ai` を選び、「自分のPCに合うローカルAIを選んでインストールして」と伝えます。
3. エージェントがスペックを確認し、候補を最大3つ表示します。モデル名、ID、サイズを確認して了承すると、Ollama の設定と選んだ言語での3問テストへ進みます。
4. スクリプトは `--lang ko|en|ja` で表示言語を選べます。指定しない場合はシステムの言語を見て、分からなければ韓国語になります。

### スペック別のおすすめ（2026-12-11 時点のスナップショット）
| スペック | ファイル上限 | おすすめモデル（検閲なし） |
|---|---|---|
| CPUのみ / RAM 8GB | 3.54 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 8K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 8K<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| CPUのみ / RAM 16GB以上 | 8.7 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 32K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA** Q3_K_M 7.1 GB · 推定コンテキスト 16K<br>`hf.co/mradermacher/Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA-GGUF:Q3_K_M`<br>**Qwen3.5-9B-heretic-v2** Q4_K_M 5.6 GB · 推定コンテキスト 16K<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q4_K_M` |
| GPU 4GB | 3.0 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 8K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 8K<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| GPU 6GB | 3.76 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 8K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 8K<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| GPU 8GB（RTX 4060 など） | 5.91 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 16K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-9B-heretic-v2** Q4_K_M 5.6 GB · 推定コンテキスト 8K<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q4_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 16K<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| GPU 12GB | 10.2 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 64K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA** Q4_K_M 8.8 GB · 推定コンテキスト 16K<br>`hf.co/mradermacher/Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA-GGUF:Q4_K_M`<br>**Qwen3.5-9B-heretic-v2** Q4_K_M 5.6 GB · 推定コンテキスト 32K<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q4_K_M` |
| GPU 16GB | 14.5 GB | **gemma-4-31B-it-The-DECKARD-HERETIC-UNCENSORED-Thinking** IQ3_M 14.4 GB · 推定コンテキスト 8K<br>`hf.co/mradermacher/gemma-4-31B-it-The-DECKARD-HERETIC-UNCENSORED-Thinking-i1-GGUF:IQ3_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q3_K_M 13.3 GB · 推定コンテキスト 16K<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q3_K_M`<br>**Qwen3.5-27B-heretic** Q3_K_M 13.3 GB · 推定コンテキスト 16K<br>`hf.co/mradermacher/Qwen3.5-27B-heretic-GGUF:Q3_K_M` |
| GPU 24GB以上 | 23.09 GB | **gemma-4-31B-it-heretic** Q4_K_M 18.7 GB · 推定コンテキスト 32K<br>`hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q4_K_M 16.8 GB · 推定コンテキスト 32K<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q4_K_M`<br>**Qwen3.5-27B-heretic** Q4_K_M 16.5 GB · 推定コンテキスト 64K<br>`hf.co/mradermacher/Qwen3.5-27B-heretic-GGUF:Q4_K_M` |
| Mac 8GB | 4.83 GB | **Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 16K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Qwen3.5-9B-heretic-v2** Q3_K_M 4.6 GB · 推定コンテキスト 8K<br>`hf.co/mradermacher/Qwen3.5-9B-heretic-v2-GGUF:Q3_K_M`<br>**Qwen3.5-4B-ARA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 16K<br>`hf.co/mradermacher/Qwen3.5-4B-ARA-heresy-v2-GGUF:Q4_K_M` |
| Mac 16GB | 11.27 GB | **WeirdCompound-v1.6-24b** IQ3_M 10.7 GB · 推定コンテキスト 8K<br>`hf.co/mradermacher/WeirdCompound-v1.6-24b-i1-GGUF:IQ3_M`<br>**Qwen3.5-4B-SOMPOA-heresy-v2** Q4_K_M 2.7 GB · 推定コンテキスト 64K<br>`hf.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF:Q4_K_M`<br>**Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA** Q4_K_M 8.8 GB · 推定コンテキスト 16K<br>`hf.co/mradermacher/Apriel-1.6-15b-Thinker-Magic_alpha-decensored_MPOA-GGUF:Q4_K_M` |
| Mac 32GB | 24.16 GB | **gemma-4-31B-it-heretic** Q4_K_M 18.7 GB · 推定コンテキスト 32K<br>`hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q4_K_M 16.8 GB · 推定コンテキスト 64K<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q4_K_M`<br>**Qwen3.5-27B-heretic** Q4_K_M 16.5 GB · 推定コンテキスト 64K<br>`hf.co/mradermacher/Qwen3.5-27B-heretic-GGUF:Q4_K_M` |
| Mac 64GB以上 | 49.93 GB | **gemma-4-31B-it-heretic** Q4_K_M 18.7 GB · 推定コンテキスト 64K<br>`hf.co/mradermacher/gemma-4-31B-it-heretic-GGUF:Q4_K_M`<br>**Assistant_Pepe_70B** Q4_K_M 42.5 GB · 推定コンテキスト 64K<br>`hf.co/mradermacher/Assistant_Pepe_70B-GGUF:Q4_K_M`<br>**gemma-4-26B-A4B-it-SOMPOA-heresy** Q4_K_M 16.8 GB · 推定コンテキスト 64K<br>`hf.co/mradermacher/gemma-4-26B-A4B-it-SOMPOA-heresy-GGUF:Q4_K_M` |

- おすすめは**検閲なし（uncensored）モデルだけ**です。個人がベースモデルの拒否を減らして再公開したもので、名前は実際のリポジトリ名のままです。表の `hf.co/...` が Ollama で取得するときのアドレスです。
- ファイルサイズは元リストの GB 表記です。選定時は GiB に換算し、実行用の 1.5 GiB を加えて予算と比較します。GPU は現在の使用量と 1 GiB の大きい方を引きます。Apple Silicon は統合メモリの 75%、CPU のみは RAM の 60% を使います。4 GiB の GPU では一部が CPU で動く場合があります。
- 使用中の VRAM を反映するには `python scripts/pick_model.py --vram 8 --vram-used 1.8 --lang ja` を使えます。`--live` で取得できない場合は、日付つきの同梱リストを使います。コンテキスト長は推定値です。起動後に `ollama ps` で確認してください。
- 言語: Qwen3.5・Gemma 系は、開発元が韓国語・英語・日本語を含む多言語対応と説明しています。それ以外は確認できていません。スコア（UGI/NatInt）は言語のスコアではないので、インストール後に言語テストで確かめてください。
- 名前が犯罪をうたうモデルは一覧から外しました。

### 安全について
- `curl | bash` のように、ダウンロードしてそのまま実行するインストールは使いません。
- ダウンロードの前に、必ず名前とサイズを伝えて確認します。
- 検閲なしモデルは危険な回答をすることもあります。利用の責任はご自身にあります。

### オプション機能
- **画像・動画連携**。`scene_helper.py` で場面を一文にし、別途設定した lvb に渡すと、ComfyUI が画像と動画を生成します。実行フォルダ、コマンド、`image.png` と `video.mp4` の保存先は [画像・動画ガイド](docs/vram-sharing-ja.md) を参照してください。
- **8GB GPU のメモリ管理**。`free_vram.py` で Ollama が読み込んでいるモデルを確認したり、Ollama と ComfyUI にメモリ解放をリクエストしたりできます。[VRAM ガイド](docs/vram-sharing-ja.md)

### ファイル
| ファイル | 説明 |
|---|---|
| `SKILL.md` | エージェント向けの手順書（言語選択 + 韓国語・英語・日本語の文言） |
| `README.md`, `README.en.md`, `README.ja.md` | 説明書 |
| `scripts/i18n.py` | 言語選択の共通処理 |
| `scripts/detect_pc.py` | PCスペックの読み取り（読み取りのみ） |
| `scripts/pick_model.py` | スペック区分ごとの候補とコンテキスト長（`--vram/--vram-used/--mac/--ram/--tier/--live/--lang`） |
| `scripts/build_tiers.py` | 元リポジトリの最新一覧で `data/tiers.json` を更新 |
| `scripts/make_modelfile.py` | Ollama の Modelfile を出力 |
| `scripts/free_vram.py` | （オプション）Ollama・ComfyUI のモデルだけをメモリから解放 |
| `scripts/scene_helper.py` | （オプション）lvb 用に一文のシーンを作成 |
| `data/tiers.json` | スペック区分ごとの候補スナップショット（メモは ko/en/ja） |
| `docs/faq-*.md` | よくある質問（ko/en/ja） |
| `docs/vram-sharing-*.md` | （オプション）8GBで ComfyUI と一緒に使う（ko/en/ja） |

### 検証

プロジェクトのフォルダで `python -B -m unittest discover -s tests -v` を実行します。Windows のスペック確認は Windows 上で実行し、macOS、Ollama、ComfyUI の応答はテスト用入力で確認します。実際にモデルを起動したら、`ollama ps` で GPU の使用状況とコンテキスト長を確認してください。

### 出典とライセンス
MIT。
- 元プロジェクト [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)（MIT, © 2026 51bodila, X @0xCodila）: スペックに合わせた選択、コンテキスト長の表、モデル一覧データ（`data/models.json`）の数値。ライセンス原文は `LICENSE-original-all-uncensored-ai`。非公式の派生であり、元の作者とは関係ありません。
- 8GB VRAM 設定の参考: X の記事 [@hiwise_aigc「8G 显存玩转本地 ComfyUI 内容创作」](https://x.com/hiwise_aigc/status/2130959122480988268)（`docs/vram-sharing-ja.md`）。この記事のモデルはおすすめ一覧に入れていません。
- 言語対応の情報: Qwen3.5（201言語、Alibaba）、Gemma 4（140以上の言語、Google）の公式説明。
