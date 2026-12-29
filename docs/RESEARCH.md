# Research adoption gates

## ReAct (ICLR 2023)
Paper: https://arxiv.org/abs/2210.03629v3
Upstream: https://github.com/ysymyth/ReAct
Abstract and upstream README reviewed; full paper not yet reviewed. Original implementation requires OpenAI API credentials; do not adopt that dependency. Reuse existing smolagents observation/action loop instead of duplicating it.

## Acceptance criteria
Compare identical model revision, tasks, decoding and resource budgets with and without iterative tool feedback. Record actual tool arguments, execution errors, recovery success, final correctness and latency. Separate successful calls from correct answers. Use unseen tasks before promotion. No claimed improvement until measured. Existing 0.6B native tool pilot scored 0/3; preserve negative evidence. Do not promote to Windows preview before correctness and sandbox checks.
