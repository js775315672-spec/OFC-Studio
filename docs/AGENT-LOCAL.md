# OFC local agent preview
Experimental trusted-user only; not a secure sandbox.
Reuse the verified Windows 4B Instruct preview and upstream smolagents 1.20.0, Python 3.11, Gradio 5.49.1 and OpenAI client 3.76.1. No paid inference endpoint.
Start llama-server with model.gguf, CPU 2 threads, context 8192, host 127.0.0.1, port 8080, alias qwen3-local. Install dependencies in a dedicated venv: python -m pip install "smolagents[gradio]==1.20.0" "gradio==5.49.1" "openai==3.76.1".
Use official CodeAgent(tools=[], model=OpenAIServerModel(model_id="qwen3-local", api_base="http://127.0.0.1:8080/v1", api_key="local", temperature=0, max_tokens=1024), max_steps=3) and GradioUI(agent).launch(share=False, server_name="127.0.0.1", server_port=7860).
Linux browser execution evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52593154035/artifacts/18175956978
Windows model-only preview: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52587625862/artifacts/18173560752
Windows CodeAgent execution passed on a hosted Windows runner (one arithmetic task, 128.01s): https://github.com/js775315672-spec/OFC-Studio/actions/runs/52595137740/artifacts/18176486567 . Windows browser UI, offline dependency installation, Galaxy access, session isolation and safe untrusted execution are NOT verified. Do not expose the agent to LAN or untrusted prompts. Installation requires internet. This recipe uses components tested together on a hosted Windows runner, but is not a tested Windows distribution package.
