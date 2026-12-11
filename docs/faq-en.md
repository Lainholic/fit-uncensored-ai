# FAQ (plain words)

**Q. Are these models safe? Who made them?**
`pick_model.py` shows "download / made by / base model by / downloads" for each model. Uncensored builds are usually made by individuals who modified the original, so **the original maker does not vouch for them.** A model file (GGUF) is data that produces text, not a program by itself, but check that the download comes from a public Hugging Face repository and that the name matches. One advantage of running locally is that it works without the internet, so trying it once with the internet disconnected after install is also an option. The scores and list in this skill come from the original repo's public data; they have not been security-audited one by one.

**Q. There are too many candidates; I can't choose.**
The picker shows up to three candidates that fit the memory budget. If you are unsure, start with the first candidate and run the three-question language test.

**Q. "Can it do anything?"**
No. It can be confidently wrong. Uncensored models refuse less, but accuracy can drop. Check anything important yourself.

**Q. Will it fit my own work (reports, videos)?**
Start with the three-question language test. If you want to check your own workflow, try one writing task or one short image-and-video sample. [Image and video guide](vram-sharing-en.md)

**Q. Will it run on my graphics card?**
See the spec tier table in the README. On 4 GB, part of the model may run on the CPU and be slower. Try a small model on your current PC before buying a new card.

**Q. I run out of memory while making images or videos.**
1) Check whether a chat model is loaded (`python scripts/free_vram.py --status --lang en`) 2) Lower the resolution or frame count 3) See the settings in `docs/vram-sharing-en.md`. If the same approach fails twice, stop and say so.

**Q. The English or Japanese sounds awkward.**
Try another candidate in the same tier. UGI/NatInt scores are not language scores.
