# Research adoption gates

## ReAct (ICLR 2023)
Paper: https://arxiv.org/abs/2210.03629v3
Upstream: https://github.com/ysymyth/ReAct
Abstract and upstream README reviewed; full paper not yet reviewed. Original implementation requires OpenAI API credentials; do not adopt that dependency. Reuse existing smolagents observation/action loop instead of duplicating it.

## Acceptance criteria
Compare identical model revision, tasks, decoding and resource budgets with and without iterative tool feedback. Record actual tool arguments, execution errors, recovery success, final correctness and latency. Separate successful calls from correct answers. Use unseen tasks before promotion. No claimed improvement until measured. Existing 0.6B native tool pilot scored 0/3; preserve negative evidence. Do not promote to Windows preview before correctness and sandbox checks.


## Reflexion (2023)
Source: https://arxiv.org/abs/2303.11366v4 (abstract reviewed). Candidate: episodic textual feedback without weight updates. Test existing agent retry with verified execution feedback versus equal-budget retry without feedback. Separate same-task recovery from held-out transfer. Never store unverified self-generated claims as facts. No performance claim or implementation adoption yet; upstream license and full paper pending.


## Reasoning-preserving final answer extraction
Pilot run 52654889157: direct semantic 2/3, exact 0/3; delimiter semantic and exact 3/3. Delimiter mean 24.2924s. This is an output protocol plus prompt change, not model training. Raw output retained. The independent trial is required before promotion. Evidence: https://github.com/js775315672-spec/OFC-Studio/actions/runs/52654889157/artifacts/18201825993 .
