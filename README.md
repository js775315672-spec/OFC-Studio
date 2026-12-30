# OFC Studio

Local CPU AI workspace for trusted personal use. Reuse upstream llama.cpp, Qwen3, smolagents and Gradio; no paid inference API.

## Download
- [Latest verified ZIP preview](https://github.com/js775315672-spec/OFC-Studio/actions/runs/52661364275/artifacts/18203558486)
- [Previous verified backup](https://github.com/js775315672-spec/OFC-Studio/actions/runs/52660782555/artifacts/18203188496)
- [Installation](docs/INTEGRATED-PREVIEW.md)

These are temporary Actions artifacts, not permanent releases. Python 3.11 x64 is required. Keep the server on loopback; code execution is not a secure sandbox.

## Evidence and direction
[Measured results and failures](docs/BASELINE.md) · [Research](docs/RESEARCH.md)

Hosted Windows inference, offline wheel installation and relocated agent execution passed. Physical Windows PC, Galaxy, network-disconnected operation and secure isolation remain unverified. ZIP extraction, relative hash checks and relocated CLI execution passed in run 52661364275. Browser interaction in this exact archive remains unverified.

Product goal: one user entrypoint, one local model server, direct inference or upstream agent/tools as appropriate. Prefer official implementations and paper reproduction over custom frameworks. Promote only measured improvements on independent tasks; preserve existing verified builds.
