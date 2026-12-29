# OFC local preview (experimental)

Reuse the official llama.cpp b5092 Windows CPU release rather than building a new UI. Download the matching Windows CPU archive from https://github.com/ggml-org/llama.cpp/releases/tag/b5092 and extract it. Download the verified Qwen3 0.6B Q4_K_M model from https://huggingface.co/Qwen/Qwen3-0.6B-GGUF/resolve/8e42d41f70cb6c571f58c3f31bd9287b372d97cc/Qwen3-0.6B-Q4_K_M.gguf . Save as model.gguf alongside the executable.

In PowerShell, verify `(Get-FileHash .\model.gguf -Algorithm SHA256).Hash` equals `b0638f08417a2d3c8652760462eb5407c6e30173cf9608ad0820757a281eea0e` (case insensitive). Then run:

```powershell
.\llama-server.exe -m .\model.gguf -ngl 0 -t 2 -c 2048 --host 127.0.0.1 --port 8080
```

Open http://127.0.0.1:8080 on the PC. Stop with Ctrl+C. This is a local chat preview, not an integrated agent. Do not expose the server to the internet. Galaxy LAN access is deferred until authentication and firewall behavior are verified. Windows AVX2 archive llama-b5092-bin-win-avx2-x64.zip, native Windows runner model inference and embedded HTML delivery passed in run 52564593330. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52564593330/artifacts/18162534321 . Linux API and embedded HTML delivery also passed. Physical PC compatibility, browser interaction, semantic correctness of the Windows response and Galaxy access remain unverified. The 0.6B model scored 2/20 on the GSM8K pilot and is not recommended as the final reasoning model.


## Verified portable preview
Run 52565365535 passed packaging, extraction, packaged model SHA256 and actual local inference. Download https://github.com/js775315672-spec/OFC-Studio/actions/runs/52565365535/artifacts/18164065780 (405281647 bytes, outer artifact SHA256 82aa06bb5490a6a8ca4c4e12df42c748d4513d7ce7320975d6de085d0d20c475). Extract the artifact and inner ZIP, then run START_OFC.cmd and open http://127.0.0.1:8080. The launcher itself, disconnected networking, physical PC, Galaxy, and integrated agent remain untested. Actions artifacts expire; this is not a permanent release.


## Latest launcher-tested preview
Windows run 52566018410 passed extracted package launch through START_OFC.cmd and nonempty model response. Preferred artifact: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52566018410/artifacts/18164570747 (405281647 bytes; outer SHA256 55701d110f750a6408160501c96feae1f6ae2c738b6783f4cdc1258f22dd4998). Supersedes previous preview for launcher evidence. Physical PC, offline network isolation, browser interaction, Galaxy and integrated agent remain unverified. Artifact expires.


## 4B Instruct preview (experimental)
Windows recovery run https://github.com/js775315672-spec/OFC-Studio/actions/runs/52587625862 passed upstream download and real model inference steps. Packaging and extracted launcher verification remain pending at observation time. Do not replace the verified 0.6B preview until the full package gate passes. AVX2, memory capacity and physical device compatibility remain unverified. This is local chat, not integrated agent execution.


## Verified 4B Instruct portable preview
Run 52587625862 completed successfully including extracted launcher inference and upload. Download https://github.com/js775315672-spec/OFC-Studio/actions/runs/52587625862/artifacts/18173560752 ; outer artifact size 2473592838 bytes, SHA256 b9a51c96b0824c9ca27836866a313a7c05014fb50a464e5717a5e606a072d794. Extract outer artifact and inner ZIP, run START_OFC.cmd, open http://127.0.0.1:8080. Physical devices and semantic correctness not validated; artifact retention applies. Preserve 0.6B fallback.
