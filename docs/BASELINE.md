# Reproducible baseline

Verified run: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52553277396

- Upstream llama.cpp b5092, Qwen3 0.6B Q4_K_M, CPU only, 2 threads.
- Model size 372.65 MiB; prompt processing 175.64 tokens/s; generation 64.54 tokens/s.
- 64-token output was truncated inside thinking. Process success is not answer correctness.
- Run 4 adds upstream llama-bench and artifact retention; results pending.

## Evaluation protocol

Use upstream evaluation implementations rather than inventing a scoring engine:
- https://github.com/EleutherAI/lm-evaluation-harness for fixed-task accuracy.
- https://github.com/huggingface/smolagents and https://github.com/stanfordnlp/dspy as independent candidate agent systems.

Compare identical model revision, task split, decoding settings and resource budgets. Record accuracy, latency, token consumption and failures. Report tool-assisted results separately from unaided model results. Do not tune on the held-out test set. Pin upstream revisions and retain licenses before integration.

Windows and Galaxy performance remain unverified.
