# Reproducible baseline

Verified run: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52553277396

- Upstream llama.cpp b5092, Qwen3 0.6B Q4_K_M, CPU only, 2 threads.
- Model size 372.65 MiB; prompt processing 175.64 tokens/s; generation 64.54 tokens/s.
- 64-token output was truncated inside thinking. Process success is not answer correctness.
- Run 4 completed successfully: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52553772137

CPU: AMD EPYC 7763. Five repeats per condition; values in tokens/s.

| Threads | PP128 | PP512 | TG64 | TG128 |
|---|---:|---:|---:|---:|
| 1 | 76.437666 | 67.560600 | 28.495723 | 28.610994 |
| 2 | 148.940832 | 131.390340 | 49.432602 | 47.450500 |
| 4 | 164.907022 | 138.851111 | 63.066295 | 61.433380 |

CLI answered 2+2 correctly; total inference 4339.86 ms. /no_think did not suppress thinking in this run. Single arithmetic question is not a general accuracy benchmark.

Raw artifact: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52553772137/artifacts/18156754918
SHA256: fd3d70695bec9a8b928072c3ff96087789981521846798940d70b705fa968bc7

## Evaluation protocol

Use upstream evaluation implementations rather than inventing a scoring engine:
- https://github.com/EleutherAI/lm-evaluation-harness for fixed-task accuracy.
- https://github.com/huggingface/smolagents and https://github.com/stanfordnlp/dspy as independent candidate agent systems.

Compare identical model revision, task split, decoding settings and resource budgets. Record accuracy, latency, token consumption and failures. Report tool-assisted results separately from unaided model results. Do not tune on the held-out test set. Pin upstream revisions and retain licenses before integration.

Windows and Galaxy performance remain unverified.


## Local server smoke test
Run https://github.com/js775315672-spec/OFC-Studio/actions/runs/52554953205 passed all steps. Pinned Qwen3 weights verified by SHA256. Loopback health and chat completion succeeded; answer 4 was correct. Prompt 16 tokens, 236.406619 t/s; generation 489 tokens, 7094.041 ms, 68.931093 t/s. Response model metadata defaults to gpt-3.5-turbo despite loading Qwen weights; explicit alias is needed. Excessive reasoning remains unresolved. No agent or device validation yet.
Artifact: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52554953205/artifacts/18157788557


## CodeAgent negative result
Run https://github.com/js775315672-spec/OFC-Studio/actions/runs/52555561537 failed with timeout exit 124 after 300s. Server and smolagents 1.20.0 installation succeeded. Three consecutive code parsing failures: missing required code tags and repetitive numeric output. Step durations 55.01, 67.03, 86.62 seconds. No verified tool execution. Do not claim intelligence improvement. Next isolate decoding/template compatibility and compare larger model under identical conditions. Artifact https://github.com/js775315672-spec/OFC-Studio/actions/runs/52555561537/artifacts/18160885254


## Repetition-control positive smoke result
Run https://github.com/js775315672-spec/OFC-Studio/actions/runs/52557202623 succeeded. Same Qwen3 0.6B and CodeAgent task, with repeat_penalty=1.2, repeat_last_n=256, dry_multiplier=0.8. Actual parsed code executed: product = 137 * 249; final_answer(product). Assertion passed: 34113. One step, 33.60s, 1957 input tokens, 335 output tokens. Artifact https://github.com/js775315672-spec/OFC-Studio/actions/runs/52557202623/artifacts/18160197617 SHA256 163112b331ff42b61a75c0f41df5cfa033d1e3f9b597b9e962c61dc81d936f9d. Single task/run only; no generalization or individual parameter causality established. Preserve original failure and repeat on unseen tasks before adoption.


## Generalization smoke: negative result
Run 52557971975: 0/3 exact final answers. Build, weight hash, dependencies and artifact upload succeeded; test assertion failed. Observed input corruption, invalid code delimiters, incorrect vowel set, and failure to finalize. Prior single multiplication success does not generalize. Artifact: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52557971975/artifacts/18158904288 (SHA256 4831d6a225ec90b438f126f2099e2ec792be87d431783e9c56041139e84d1f9e). Paired pilot and GSM8K still pending. Do not claim intelligence gain.


## GSM8K infrastructure failure and recovery
Run 52558643703 failed before scoring: Transformers 5.27.1 lacks AutoModelForVision2Seq required by lm_eval 0.4.8. Server health succeeded. Score is unavailable, not zero. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52558643703/artifacts/18161200867 (SHA256 e312e0e867464f0d7fba820334ef4aacd64e8b80bc1bb24784916ee796422ff0). Recovery commit 7e7f09288917e3066def715d844f5a0841e3d4cb pins Python 3.11, CPU torch 2.6.0, transformers 4.51.3, datasets 3.5.0, peft 0.15.2 and accelerate 1.6.0. Recovery run 52559604388 pending. Model expansion runs 52559475605 (1.7B), 52559787240 (4B) use mutable main weight URLs and record downloaded hashes; these are not preverified hashes. Paired run 52558995448 is exploratory: direct output not automatically scored and total token budgets not matched. No intelligence improvement established.
