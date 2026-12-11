# Making images and videos and managing memory on an 8 GB GPU

## Make an image and video

1. **Prepare the tools.** To draft a scene, start Ollama with your chosen model available (`my-ai` by default, or specify `--model`). Set up lvb separately. Follow the [lvb setup guide](https://github.com/Lainholic/lvb/blob/main/AGENT_SETUP.md) to prepare ComfyUI, PromptMill, the image tagger, and generation models. Use `config.example.json` as a starting point for `config.json`, and adapt the image workflow to your setup.
2. **From the `fit-uncensored-ai` folder**, draft a scene. This example uses a Korean handoff sentence for lvb. The helper requests that Ollama unload the model after responding. The second command lists loaded models.

   ```sh
   python scripts/scene_helper.py "비 오는 창가의 고양이" --lang ko
   python scripts/free_vram.py --status --lang en
   ```

3. **From the lvb folder containing `make_video.py` and `config.json`**, replace the example sentence with the output from step 2. Use `--frames 49` for a short test.

   ```sh
   python make_video.py "비 오는 창가에서 고양이가 빗소리에 고개를 든다." --frames 49
   ```

4. **Check the files.** lvb makes `image.png` first and uses it to generate `video.mp4`. After a successful run, open both in the directory printed as `OUTPUT_DIR`. With the example configuration, it is `output/<run time>/` under the lvb folder. [lvb source](https://github.com/Lainholic/lvb/blob/main/make_video.py) · [example configuration](https://github.com/Lainholic/lvb/blob/main/config.example.json)

After the job, run `python scripts/free_vram.py --lang en` from `fit-uncensored-ai` if you want both apps to release models and caches from memory.

## Sources and limits
- The "From the article" section below puts the measurements from the X article [8G 显存玩转本地 ComfyUI 内容创作: 45 组实测…](https://x.com/hiwise_aigc/status/2130959122480988268) (@hiwise_aigc, 2026-12-10) into plain words. The author's PC was an **RTX 5060 8 GB + 32 GB RAM**. This skill does not recommend the video models in the article (MiniMax H3 family), and model-specific settings (Chunked FFN etc.) are not carried over.
- If your PC has **16 GB of RAM**, you have less headroom than the author. Pushing large model files (tens of GB) into RAM may not give the same speed.

## From the article (8 GB, 45 experiments on one PC, 0 out-of-memory failures)
| What to do | Plain explanation | Measured / values in the article |
|---|---|---|
| Use smaller (quantized) models | Light files such as INT8, 4-bit or GGUF Q4 instead of the original BF16/FP16 | Recommends int8/w4a8/nvfp4/GGUF Q4_K; avoid loading the original directly |
| One job at a time | Only one job in the ComfyUI queue | Unload models and cache with `/free` after each job |
| Keep other AI separate | Do not keep other AI such as speech or music loaded **at the same time** as ComfyUI | Run them one after another. Put speech AI in a separate Python environment (.venv) so the ComfyUI environment is not broken |
| Decode in pieces | Memory peaks at the final stage of video | VAEDecodeTiled: tile_size 512, overlap 64, temporal_size 32, temporal_overlap 8 |
| Make small, then upscale | Generate near 480p and upscale 2x | RealESRGAN_x2 (64 MB) upscaling 2x in chunks of 60–120 frames → peak only about 3.6–4.2 GiB |
| Watch usage | An 8 GB card is actually 8,151 MiB | Peak stayed within 7.2–7.8 GiB throughout |

### Asking ComfyUI to free memory (the way the article does it)
`POST http://127.0.0.1:8188/free` with `{"unload_models": true, "free_memory": true}` — `scripts/free_vram.py` sends this for you. The app is not closed.

## Common options not from the article (only if needed)
- ComfyUI launch flags: `--lowvram` (move part to RAM when short), `--reserve-vram 1` (keep 1 GB free for other programs), `--disable-smart-memory` (unload models promptly). Try them one at a time only if it keeps running out of memory. It may get slower.
- Ollama: use `OLLAMA_KEEP_ALIVE=0` (environment variable) to release models after use, `ollama ps` to see what is loaded, and `ollama stop <model>` to unload one. `scene_helper.py` requests an unload after Ollama responds.

## When RAM is low (16 GB or less)
- Keep video models at GGUF Q4 level and lower resolution and frame count first (e.g. `--frames 49`).
- Close other large programs such as browsers or games before testing.
- If Windows slows down during a job, stop and retry smaller. (The article does not cover low RAM, so no numbers are given here.)
