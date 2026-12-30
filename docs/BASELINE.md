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


## Paired pilot and subsequent recovery
Run 52558995448 completed with agent exact-match 2/3 (sum and distinct count passed, vowel count failed with malformed code and incorrect vowel set). Direct outputs were not automatically scored; unequal prompts and total token budgets preclude a causal improvement claim. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52558995448/artifacts/18160852220 SHA256 40baeef1b21502d65109d62a5ba34425c88534182ce16f0fc40beee0b3da36ac.
GSM8K run 52559604388 resolved the previous import failure and loaded 1319 test examples, but failed before inference because --apply_chat_template was absent. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52559604388/artifacts/18159874887. Recovery commit 3a982b5a5643a349abc6b1a3dd7cf556435da0a0 adds the required flag; score remains unavailable.
1.7B run 52559475605 downloaded weights and installed dependencies but failed server health checks (curl exit 7); no task score. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52559475605/artifacts/18161845435. Diagnostic commit 03f408d4adccfe140cfcee3497221f35b46b413c prints server log, model header and memory on failure. Root cause not yet established.


## Instruction-following evaluation candidate
Official lm-evaluation-harness v0.4.8 IFEval configuration inspected: https://github.com/EleutherAI/lm-evaluation-harness/blob/v0.4.8/lm_eval/tasks/ifeval/ifeval.yaml (blob 508a63a9452874109cd949f5d5a5e00ad5f66b36). Uses google/IFEval, zero-shot, temperature 0, max_gen_toks 1280, prompt-level and instruction-level strict/loose accuracy. Reuse upstream implementation after GSM8K integration passes; do not tune on evaluation prompts. No IFEval execution or scores yet.


## First completed official GSM8K pilot
Run 52560372227 succeeded using Qwen3 0.6B Q4_K_M, lm_eval 0.4.8, zero-shot, limit 3, temperature 0, max_gen_toks 512. Flexible exact match 1/3 (0.3333), strict exact match 0/3 (0.0000), API mean 11.47 seconds/item. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52560372227/artifacts/18160862809 SHA256 e98d4f9738a8d6a986a55cb5d47dc4fe00121952d8e24e08f117c7d8b74cae47. Three samples are a smoke test, not representative benchmark accuracy. EOS warning and missing git metadata remain; no agent comparison on GSM8K yet.


## Structured output candidate
Inspected official llama.cpp b5092 server README https://github.com/ggml-org/llama.cpp/blob/b5092/examples/server/README.md. Upstream supports grammar, json_schema, and chat response_format schema constraints. Evaluate independently with structured output validity and semantic correctness reported separately; do not assume JSON constraints are compatible with smolagents CodeAgent's code-tag protocol. Prefer a separate tool-calling experiment before integration. No execution or measured gain yet.


## Model and evaluator recovery evidence
- 1.7B run 52561551030 failed before inference: official manifest revision 90862c4b9d2787eaed51d12237eafdfe7c5f6077 listed Q8_0 only, not requested Q4_K_M. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52561551030/artifacts/18161109322 . Pinned Q8_0 digest 061b54daade076b5d3362dac252678d17da8c68f07560be70818cace6590cb1a in commit 7979a72. Quantization differs from other models; no controlled size-only comparison.
- IFEval run 52561434992 failed before scoring with missing langdetect. Upstream v0.4.8 pyproject.toml defines ifeval extra (langdetect, immutabledict, nltk>=3.9.1); commit 1fd42d8 installs lm_eval[api,ifeval]. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52561434992/artifacts/18163040686 . No score yet.
- 4B run 52560940796 passed official weight verification; agent result pending. Expanded GSM8K run 52561637264 and structured output run 52561934323 pending. No general intelligence improvement established.


## Structured output observed result
Run 52561934323: official Qwen3 0.6B weight hash passed, server healthy, schema validation passed, semantic assertion failed. Actual content {"answer": 2} for 2+2; expected 4. Seven generated tokens, 143.078 ms generation. Schema constraints do not establish correctness. Preserve separate metrics; do not promote this configuration as a reasoning improvement. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52561934323/artifacts/18162750780 .


## Expanded GSM8K baseline observed
Run 52561637264 completed successfully: Qwen3 0.6B Q4_K_M, zero-shot, 20 samples, temperature 0, max_gen_toks 512. Flexible exact match 0.10 (2/20), stderr 0.0688; strict match 0.00 (0/20). API evaluation 174 seconds, 8.72 seconds/item. EOS and git metadata warnings remain. Artifact https://github.com/js775315672-spec/OFC-Studio/actions/runs/52561637264/artifacts/18162815980 SHA256 8b70d6d29b28177f1658ea5f9fea1660dee3c659b9f712c2b311408a5c05ea4e. Small subset, not full benchmark. Do not promote 0.6B as primary general reasoning model on this evidence.


## Recovery and comparison queue
IFEval run 52562245138 failed before scoring because datasets 3.5.0 cannot deserialize Json features. Upstream datasets 4.7.0 defines Json; recovery commit 732be1573b577fc908f59fac1f7403ba0dc0d07f adds import and dependency preflight. Web UI run 52562624120 returned 44 bytes at root after healthy server startup; upstream b5092 server.cpp requires gzip support for embedded UI. Recovery commit 3d9856d13d179682cf821628bc2dc6bd7123dd0b uses curl --compressed and records headers. Both recoveries await runtime confirmation. GSM8K 20-item comparison workflows: 1.7B Q8_0 commit 32af3d81d88ad14e8c00b87298460c01d0a892bb; 4B Q4_K_M commit f9057402b0831d9a00529b4c98b2b5868e2193d3. Different quantization prevents size-only attribution. No new scores yet. Agent runs 52562148981 and 52560940796 passed build, weight verification and package install, inference pending at last observation.


## Confirmed recovery results
Web UI run 52563512655 passed gzip-decoded HTML and local inference; answer 4, 489 generated tokens, 33.30 tokens/s. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52563512655/artifacts/18163451790 . Browser interaction remains untested. IFEval run 52563382041 passed with datasets 4.7.0: three prompts, instruction strict/loose 0.60, prompt strict/loose 0.3333, mean API 9.60 s. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52563382041/artifacts/18163167066 . Windows run 52564128175 failed asset selection; actual release lists llama-b5092-bin-win-avx2-x64.zip, selected in recovery commit 747b4b14f861346f59bd2b9286a5e6fed6342aec. Windows execution pending. These are infrastructure recoveries, not measured intelligence gains.


## 4B CodeAgent failure
Run 52560940796 completed failure (exit 124). Build, model integrity and installation passed. Observed input-list corruption, malformed code tags, step 2 duration 290.59 seconds, timeout before complete suite scoring. Do not assign 0/3 or infer size-only effects. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52560940796/artifacts/18161178841 . Prefer testing a non-thinking instruction model and native tool calling independently before promoting an agent configuration.


## 1.7B baseline and native tool pilot
GSM8K run 52562978111: Qwen3-1.7B Q8_0, 20 zero-shot items, flexible 3/20 (0.15, stderr 0.0819), strict 0/20, mean API 37.59 s/item. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52562978111/artifacts/18164510645 . Compared with 0.6B Q4_K_M 2/20 and 8.72 s/item, quantization and runner differences confound size-only attribution. Native ToolCallingAgent run 52565600462: 0/3, actual python_interpreter and final_answer calls observed, indentation errors and incorrect final answers. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52565600462/artifacts/18163293947 . Do not promote either as validated general-purpose agent. 4B and Instruct evaluations pending.


## 4B Instruct CodeAgent
Run 52565377864: Unsloth Qwen3-4B-Instruct-2507 Q4_K_M, 2/3 correct; workflow failed all-pass assertion. Vowel task executed valid Python and returned 4 (99.15 s, 100 output tokens); distinct-count task failed final output. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52565377864/artifacts/18161684954 (SHA256 4d3b0453b4f040d63c2586e86b06bf34d4846b821f9fcf19f27331dc88ca25dd). Candidate only; tiny sample, latency high, not a validated general-purpose agent.


## 4B Instruct native tool pilot
Run 52566816633: 2/3 correct; all-pass assertion failed. Same aggregate score as CodeAgent, not evidence of superiority. Raw evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52566816633/artifacts/18165020404
2026-12-29T16:47:38.9863744Z [Step 1: Duration 66.33 seconds| Input tokens: 1,346 | Output tokens: 36]
2026-12-29T16:47:51.9865329Z [Step 2: Duration 13.00 seconds| Input tokens: 2,843 | Output tokens: 72]
2026-12-29T16:47:51.9866022Z CASE: Use Python to compute the sum of integers from 1 through 73 inclusive. Return only the integer. RESULT: '2701' PASS: True
2026-12-29T16:48:01.3192246Z [Step 1: Duration 9.33 seconds| Input tokens: 1,357 | Output tokens: 50]
2026-12-29T16:48:15.5156855Z [Step 2: Duration 14.20 seconds| Input tokens: 2,838 | Output tokens: 100]
2026-12-29T16:48:29.0726318Z [Step 3: Duration 13.56 seconds| Input tokens: 4,483 | Output tokens: 133]
2026-12-29T16:48:29.0726886Z CASE: Use Python to count distinct values in [4, 9, 4, 2, 9, 7, 2]. Return only the integer. RESULT: '5' PASS: False
2026-12-29T16:48:38.3671363Z [Step 1: Duration 9.29 seconds| Input tokens: 1,345 | Output tokens: 54]
2026-12-29T16:48:52.2635902Z [Step 2: Duration 13.90 seconds| Input tokens: 2,867 | Output tokens: 87]
2026-12-29T16:48:52.2636722Z CASE: Use Python to find the number of vowels in the lowercase string 'independent'. Return only the integer. RESULT: '4' PASS: True
2026-12-29T16:48:52.2637741Z TOTAL: 2 / 3
2026-12-29T16:48:53.3583572Z SHA256 digest of uploaded artifact zip is 0423b2876a68946ee43f0d848ee5b36ce3feac44ae04ab554a582bf99abd165d


## 1.7B CodeAgent timeout
Run 52562148981 completed with exit 124 (720-second timeout); no complete suite score. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52562148981/artifacts/18162908576. Do not treat timeout as measured zero accuracy. 4B Instruct remains a candidate, not a production selection.


## Completed 4B GSM8K and feedback pilot
4B GSM8K run 52563076345: flexible exact match 7/20 (0.35, stderr 0.1094), strict 0/20. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52563076345/artifacts/18164767557. Small subset, quantization and runner confounds remain.
0.6B feedback run 52567474654: initial 0/3, control retry 0/3, feedback retry 0/3. Workflow success means experiment completed, not agent success. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52567474654/artifacts/18164532158. No measured feedback benefit; do not promote. Fixed order and unequal input lengths limit inference.


## 4B Instruct model selection evidence
GSM8K run 52566357412: flexible exact match 15/20 (75%, stderr 0.0993), strict 0/20. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52566357412/artifacts/18165447022.
CPU benchmark run 52568036566: 1 thread PP128/PP512/TG64/TG128 = 12.885899/12.252641/8.136646/8.086578; 2 threads = 25.154009/23.989182/13.452925/13.301408; 4 threads = 26.028159/25.210178/11.689743/11.410413 tokens/s. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52568036566/artifacts/18166341046.
Select 4B Instruct as preferred experimental reasoning candidate and retain 2 threads as runner default. No production promotion: small sample, strict score zero, model training/quantization and runner confounds, physical Windows/Galaxy performance unverified.


## Input fidelity paired pilot
Run 52586981313 completed: control 2/3, fidelity prompt 2/3; both returned 5 for distinct-count (expected 4). No measured benefit; do not promote prompt as a fix. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52586981313/artifacts/18172981723 SHA256 b8ac9041b28ef78a29434e9f7f05a59d45042cd2a6c487c21abbb54d2b92b3c6.


## 4B Instruct IFEval pilot
Run 52587345854 succeeded: 10 prompts, zero-shot; instruction-level strict and loose 0.9444, prompt-level strict and loose 0.9000 (stderr 0.1000). Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52587345854/artifacts/18174280026. Small pilot only; not directly comparable to the earlier 0.6B three-prompt pilot, not an OFC-vs-base improvement measurement.


## Native state input pilot
Run 52588458845 succeeded: CodeAgent with official additional_args payloads returned 2701, 4, 4 (3/3), versus prior CodeAgent 2/3. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52588458845/artifacts/18174245653. Candidate for structured input handling, not production promotion: only three known tasks, prestructured payloads and changed task wording, no held-out matched comparison or proof of automatic natural-language extraction.


## New structured-input paired pilot
Run 52589372186 succeeded: six new tasks, alternating arm order, direct natural-language input 3/6, native additional_args state 6/6. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52589372186/artifacts/18173828876. Prefer native state for already structured inputs in experimental integration. Small hand-authored sample, different input representation and wording, no automatic extraction or general-purpose improvement claim; production promotion requires wider testing.


## GSM8K answer-format instruction pilot
Run 52587926485 succeeded: same 4B Instruct candidate, 20 samples, official GSM8K scoring; explicit system instruction to end with #### and numeric answer. Flexible exact match 19/20 (0.95, stderr 0.05), strict 9/20 (0.45, stderr 0.1141), versus earlier 15/20 and 0/20. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52587926485/artifacts/18172324567. Reused sample and task-specific instruction; no held-out transfer or general intelligence claim. Strict formatting still fails 11/20. Keep as experimental task-specific configuration.


## Official agent UI startup recovery
Run 52590954434 succeeded: llama.cpp local health, smolagents 1.20.0 GradioUI startup on 127.0.0.1:7860, HTTP HTML check. Python 3.11 and Gradio 5.49.1 resolved observed Chatbot type incompatibility and Python 3.14/PyO3 build failure. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52590954434/artifacts/18174800864. Loopback-only, share disabled. No browser task submission, Windows agent UI, Galaxy, offline or execution isolation validation yet. Cache variant remains separate and unverified.


## Expanded IFEval and cached UI startup
Run 52588768251 succeeded on 30 prompts: instruction strict 0.9333, loose 0.9111; prompt strict 0.9000, loose 0.8667. Strict exceeds loose in this observed run; preserve raw results without assuming monotonicity. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52588768251/artifacts/18173194233. Run 52591148800 succeeded on Ubuntu 24.04 with pinned engine verification, local UI startup and cache save (key llama-server-b5092-ubuntu24-x64-native-off-curl-off-v1). Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52591148800/artifacts/18174880868. Cache-hit speedup not yet measured; browser task test pending. Expanded IFEval remains a small subset, not an OFC improvement measurement.


## Browser-to-agent end-to-end execution
Run 52591979831 succeeded. Chromium submitted a natural language multiplication task to official GradioUI, CodeAgent generated and executed `result = 137 * 249; final_answer(result)`, and browser plus agent logs showed final answer 34113. One step, 101.91 s, 1955 input tokens, 47 output tokens. Engine cache hit. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52591979831/artifacts/18173588454 (SHA256 8b6d050591463684b62f89007b0bece0ec6b8c90532a0e420cd21431d2c176b7). One task only; Windows/Galaxy agent UI, isolation, offline operation and latency optimization remain unverified.


## Model cache integration and repeat browser task
Run 52592187277 succeeded, final answer 34113, one step 115.15s, 1955 input and 47 output tokens. Model cache saved under qwen3-4b-instruct-2507-q4km-ui-v1. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52592187277/artifacts/18175381181. Cache restore and download avoidance remain untested. Same task repeated, not generalization. Official smolagents v1.20.0 remote_executors.py review found host pickle.loads in Docker and WASM result handling; neither approved for untrusted code pending security validation.


## Verified model cache restore and exact final answer
Run 52593154035 succeeded. Runtime log explicitly reported MODEL_CACHE_HIT: verified weights reused; SHA256 gate passed. Exact browser final answer 34113 passed, 95.19s, 1955 input and 47 output tokens. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52593154035/artifacts/18175956978. No causal inference about generation latency from cache. Package cache and new heldout task remain pending.


## Package and browser cache save
Run 52593535675 succeeded with verified model cache hit, exact final answer 34113, one step 114.96s, 1955 input and 47 output tokens. Package/browser cache saved under ofc-ui-python311-gradio5491-smol120-playwright151-ubuntu24-v1. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52593535675/artifacts/18175822873. Package cache restoration and time savings not yet demonstrated; no new task accuracy evidence.


## New browser arithmetic task and upstream CLI
Run 52593722021 succeeded: exact final answer 5525 for sum of squares 1..25, one step 84.27s, 1959 input and 124 output tokens. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52593722021/artifacts/18176741089. Run 52594544855 succeeded: upstream smolagent CLI final answer 34113, engine/model/package cache restored. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52594544855/artifacts/18174189337. Small arithmetic-only tests, no broad generalization or security claim; Windows combined agent pending.


## Browser text transformation negative result
Run 52594036923 failed: model server and Gradio started, but exact final answer apple,banana,pear,plum was not visible within 300 seconds. Failure mechanism unknown; do not classify as semantic error without agent logs. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52594036923/artifacts/18173769981. Commit 2e45fbe85fa4f29399790370b27ca0134d57bbc5 adds failure diagnostics without relaxing acceptance criteria.


## Windows real CodeAgent execution
Run 52595137740 succeeded on Windows runner with Python 3.11.9, upstream llama.cpp b5092, Qwen3 4B Instruct and smolagents 1.20.0. Generated and executed result = 137 * 249; final_answer(result), returned 34113, assertion passed. One step 128.01s, 1955 input and 47 output tokens. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52595137740/artifacts/18176486567 SHA256 13de6d01d7caef9089c9eac40f8dc1288c96240f9b22235d72f695658efc49f8. Windows runner only, not physical user PC, packaged agent, Windows browser UI, offline or secure sandbox verification.


## Windows offline dependencies and browser execution
Run 52596079847: fresh Python 3.11 venv installed pinned wheels with --no-index, pip check passed, CodeAgent returned 34113 in 120.53s (1955 input, 47 output tokens). Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52596079847/artifacts/18176299416 ; wheelhouse https://github.com/js775315672-spec/OFC-Studio/actions/runs/52596079847/artifacts/18177850412 . Network not physically disabled.
Run 52596200375: Windows Chromium exact final-answer assertion and Submit enabled assertion passed, 34113 in 107.42s. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52596200375/artifacts/18176422472 .
Run 52595416770: text task agent log confirms correct apple,banana,pear,plum in 123.62s (1974 input,95 output tokens); browser exact-text assertion failed. Distinguish agent semantic pass from UI gate failure. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52595416770/artifacts/18177340331 . UI rendering/locator root cause not yet established.


## Text UI retry and frequency task
Run 52597275036: agent log exact answer apple,banana,pear,plum, 125.03s; standalone text locator still failed. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52597275036/artifacts/18177895777 . Run 52597370922: agent log exact answer 2,1,3, 124.71s; browser gate failed. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52597370922/artifacts/18177922179 . Do not promote browser string handling until rendered output is independently verified.


## Rendered text UI recovery
Run 52653558653 completed successfully after changing the assertion to visible body inner text with the final-answer prefix. Exact result apple,banana,pear,plum and enabled Submit gate passed. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52653558653/artifacts/18199444151 . This is a UI verification repair, not a model intelligence improvement.


## Direct versus CodeAgent pilot
Run 52653194137: direct strict 0/3, manually assessed semantic 2/3; agent strict 3/3. Direct seconds 25.3294,26.1158,2.3303; agent 121.6000,15.3287,136.2842. Mean 17.9252 vs 91.0710 seconds. Three familiar tasks, unequal total token budgets and possible prefix cache effects; no general superiority claim. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52653194137/artifacts/18200412241 . Frequency UI regression run 52653783011 succeeded with exact final answer 2,1,3 and Submit gate. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52653783011/artifacts/18201500124 .


## Independent direct-agent pilot
Run 52653461229: direct strict 1/3, manually assessed semantic 3/3; agent strict 3/3. Direct seconds 9.9590,59.0427,1.5980; agent 116.5527,13.1289,114.3679. Combined six-task strict direct 1/6 vs agent 6/6; semantic direct 5/6 vs agent 6/6. Combined means direct 20.7292s, agent 86.2104s. Small authored tasks, unequal total budgets and possible cache effects. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52653461229/artifacts/18200852945 .


## Direct format instruction pilot
Run 52654370381: direct strict 0/3, semantic 2/3, mean 21.6037s; format instruction strict and semantic 1/3, mean 2.5014s. Format answers 34113, 21025, blue,green,red. Reject promotion: faster but worse semantic accuracy. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52654370381/artifacts/18200249561 . Independent format trial pending.


## Independent direct format instruction trial
Run 52654566128: direct strict 1/3 semantic 3/3; format strict and semantic 2/3. Direct seconds 10.1268,60.9994,1.7888; format 2.6523,1.4890,3.0260. Combined six-task semantic direct 5/6 vs format 3/6; strict direct 1/6 vs format 3/6. Mean direct 22.9544s vs format 2.4452s. Reject default promotion despite latency gain. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52654566128/artifacts/18200023296 .


## Reasoning-preserving delimiter paired trials
Runs 52654889157 and 52655094119: direct exact 1/6 semantic 5/6; delimiter exact and semantic 6/6. Direct seconds 25.1030,25.7838,2.3069,4.8764,27.4601,1.0631; delimiter 27.3904,26.3331,19.1538,6.1159,29.3273,7.3447. Candidate eligible for larger evaluation, not general default promotion: six authored tasks reused from earlier trials, different run environments versus CodeAgent. Evidence https://github.com/js775315672-spec/OFC-Studio/actions/runs/52655094119/artifacts/18200492758 .

## Paired GSM8K delimiter evaluation (40 items per arm)
Run https://github.com/js775315672-spec/OFC-Studio/actions/runs/52659859326 completed successfully. Official lm_eval scoring: control flexible 32/40, strict 0/40; delimiter flexible 35/40, strict 6/40. Observed flexible gain 7.5 percentage points. Fixed arm order, possible sample overlap and cache effects; no claim of statistical significance or general intelligence gain. Keep candidate experimental pending independent held-out evaluation. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52659859326/artifacts/18207217942.
Windows launcher/UI smoke build completed: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52660782555 ; relocated CLI returned 34113. Package artifact: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52660782555/artifacts/18203188496. Physical PC, Galaxy and actual packaged browser chat remain unverified.
