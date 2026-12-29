# Windows agent add-on (candidate)

Reuse the existing Windows 4B model package: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52587625862/artifacts/18173560752

Requires installed x64 Python 3.11. Extract the verified wheelhouse artifact: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52596079847/artifacts/18177850412 . From its extracted directory:

```cmd
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install --no-index --find-links wheelhouse -r dependencies.txt
.venv\Scripts\python.exe -m pip check
````

Use the upstream server executable and model from the base package, with context 8192, alias qwen3-local, CPU 2 threads and loopback port 8080. Stop any existing server first. Follow AGENT-LOCAL.md for official agent integration. Do not expose to LAN or run untrusted prompts. No paid API required. Python itself is not bundled. This is a candidate installation recipe, not a verified combined distribution. Offline package installation and actual CodeAgent task passed in Windows CI (34113, 120.53s). Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52596079847/artifacts/18176299416 . Separate Windows browser task passed (34113, 107.42s): https://github.com/js775315672-spec/OFC-Studio/actions/runs/52596200375/artifacts/18176422472 . Combined user installation and physically disconnected operation remain unverified. Preserve the base package unchanged.
