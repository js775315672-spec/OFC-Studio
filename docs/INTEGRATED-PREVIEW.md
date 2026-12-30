# Windows integrated preview

Experimental trusted-user package; not a secure sandbox. Requires Windows x64 AVX2 and separately installed Python 3.11 x64. Initial artifact download requires internet.

After extracting the integrated artifact, open PowerShell in its root. Use the upstream components directly:

```powershell
py -3.11 -m venv .venv
.venv/Scripts/python.exe -m pip install --no-index --find-links wheelhouse -r dependencies.txt
.venv/Scripts/python.exe -m pip check
$exe = Get-ChildItem engine -Recurse -Filter llama-server.exe | Select-Object -First 1
& $exe.FullName -m model.gguf -ngl 0 -t 2 -c 8192 --host 127.0.0.1 --port 8080 --alias qwen3-local
```

In a second PowerShell window in the same directory:

```powershell
.venv/Scripts/smolagent.exe "Use Python to compute 137 * 249. Return only the integer." --model-type OpenAIServerModel --model-id qwen3-local --api-base http://127.0.0.1:8080/v1 --api-key local --tools
```

Expected answer: 34113. For the upstream browser agent see [AGENT-LOCAL.md](AGENT-LOCAL.md). Keep both services on loopback. Do not expose to untrusted users.

The integrated artifact and this exact extracted-package procedure are not yet verified. See the [build run](https://github.com/js775315672-spec/OFC-Studio/actions/runs/52654687616). No permanent release, physical PC or Galaxy validation yet.
