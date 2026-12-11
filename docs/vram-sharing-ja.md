# 画像・動画の作成と 8GB GPU のメモリ管理

## 画像と動画を作る

1. **環境を準備します。** 場面文の作成には起動中の Ollama とインストール済みのモデル（既定は `my-ai`、変更は `--model`）が必要です。lvb は別途セットアップします。[lvb のセットアップガイド](https://github.com/Lainholic/lvb/blob/main/AGENT_SETUP.md)に沿って ComfyUI、PromptMill、画像タグ付けツール、生成モデルを準備し、`config.example.json` をもとに `config.json` と画像ワークフローを調整します。
2. **`fit-uncensored-ai` フォルダで** アイデアを一文にします。この例では lvb に渡す文を韓国語で作ります。応答後、スクリプトは Ollama にモデルの解放をリクエストします。2行目は現在読み込まれているモデルを表示します。

   ```sh
   python scripts/scene_helper.py "비 오는 창가의 고양이" --lang ko
   python scripts/free_vram.py --status --lang ja
   ```

3. **`make_video.py` と `config.json` がある lvb フォルダで**、例の文を手順2で得た文に置き換えて実行します。`--frames 49` は短い試作に使うフレーム数です。

   ```sh
   python make_video.py "비 오는 창가에서 고양이가 빗소리에 고개를 든다." --frames 49
   ```

4. **出力を確認します。** lvb は最初の画像 `image.png` を作り、その画像から `video.mp4` を生成します。成功すると `OUTPUT_DIR` が表示され、そこにある両方のファイルを開けます。サンプル設定では lvb フォルダ直下の `output/<実行時刻>/` に保存されます。[lvb のソース](https://github.com/Lainholic/lvb/blob/main/make_video.py) · [設定例](https://github.com/Lainholic/lvb/blob/main/config.example.json)

作業後に両方のアプリでモデルやキャッシュの解放をリクエストするには、`fit-uncensored-ai` フォルダで `python scripts/free_vram.py --lang ja` を実行します。

## 根拠と限界
- 下の「記事から取り入れたこと」は、X の記事 [8G 显存玩转本地 ComfyUI 内容创作: 45 组实测…](https://x.com/hiwise_aigc/status/2130959122480988268)（@hiwise_aigc、2026-12-10）の実測を、わかりやすい言葉にしたものです。記事の筆者のPCは **RTX 5060 8GB + RAM 32GB** です。記事にある動画モデル（MiniMax H3 系）はこのスキルではおすすめしておらず、モデル専用の設定（Chunked FFN など）も取り入れていません。
- 自分のPCが **RAM 16GB** なら、筆者より余裕が少ないです。大きなモデルファイル（数十GB）を RAM に逃がす方法では、同じ速さが出ないことがあります。

## 記事から取り入れたこと（8GB、1台のPCで45回実験、メモリ不足0回）
| やること | やさしい説明 | 記事の実測・値 |
|---|---|---|
| 軽くした（量子化）モデルを使う | 元の BF16/FP16 ではなく、INT8・4ビット・GGUF Q4 などの軽いファイル | int8/w4a8/nvfp4/GGUF Q4_K を推奨、元のまま読み込むのは避ける |
| 一度に一つだけ | ComfyUI のキューには作業を一つずつ | 作業が終わるたびに `/free` でモデルとキャッシュを解放 |
| ほかのAIは別に | 音声・音楽などの別のAIを ComfyUI と**同時に**読み込んだままにしない | 交互に実行する。音声AIは別の Python 環境（.venv）に置き、ComfyUI の環境を壊さないようにする |
| デコードを分割する | 動画の仕上げ段階でメモリがいちばん跳ね上がる | VAEDecodeTiled: tile_size 512, overlap 64, temporal_size 32, temporal_overlap 8 |
| 小さく作って拡大する | 480p 前後で作り、2倍に拡大 | RealESRGAN_x2（64MB）を60〜120フレームずつに分けて2倍拡大 → 最大でも約3.6〜4.2GiB |
| 使用量を確認する | 8GB のカードは実際には 8,151MiB | 全工程で最大 7.2〜7.8GiB の範囲に収まった |

### ComfyUI にメモリ解放を頼む（記事のやり方）
`POST http://127.0.0.1:8188/free` に `{"unload_models": true, "free_memory": true}` を送ります。`scripts/free_vram.py` が代わりに送ってくれます。アプリは終了しません。

## 記事にはない、一般的に知られているオプション（必要なときだけ）
- ComfyUI の起動オプション: `--lowvram`（足りないとき一部を RAM へ）、`--reserve-vram 1`（ほかのプログラム用に1GB残す）、`--disable-smart-memory`（モデルをすぐ解放する）。何度もメモリ不足になるときだけ、一つずつ試してください。遅くなることがあります。
- Ollama: モデルを読み込んだままにしない `OLLAMA_KEEP_ALIVE=0`（環境変数）、読み込み中のモデルの確認は `ollama ps`、解放は `ollama stop モデル名`。`scene_helper.py` は応答後にモデルの解放をリクエストします。

## RAM が少ないとき（16GB 以下）
- 動画モデルは GGUF Q4 程度のまま、まず解像度やフレーム数を下げてください（例: `--frames 49`）。
- ブラウザやゲームなど、ほかの大きなプログラムを閉じてから試してください。
- 作業中に Windows が重くなったら中止し、もっと小さくしてやり直してください。（RAM 不足は記事で扱われていない部分なので、ここでは数値を示していません。）
