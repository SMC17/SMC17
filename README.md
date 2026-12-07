# Sean Collins

Systems programmer. Zero-allocation **Zig** cores, **Elixir/OTP** shells, machine-checked claims.

Every number on this profile re-runs. Each project's README says how to run its checks.

## Featured work

| Repo | What it is | The proof |
| --- | --- | --- |
| [MarketDataSimulator](https://github.com/SMC17/MarketDataSimulator) | Deterministic exchange core and market-data recovery lab (.NET 10) | Price-time priority, exact replay, wire integrity as falsifiable invariants; self-serve labs in `docs/` |
| [jevy](https://github.com/SMC17/jevy) | Options market-making lab: Zig hot path, Python research layer | Simulation and paper only; no live brokers or venue keys; limits documented in the README |
| [zkdb-elixir](https://github.com/SMC17/zkdb-elixir) | Elixir/OTP bindings for the zkdb time-series engine via Erlang NIF | 8/8 ExUnit from a fresh clone; Zig data plane, Elixir control plane |
| [faiss-zig](https://github.com/SMC17/faiss-zig) | Pure-Zig vector search: Flat, HNSW, IVFFlat, IVFPQ | v0.7, four index families, per-index benchmarks in-repo |
| [strip](https://github.com/SMC17/strip) | Evidence-bearing aerospace computation substrate | US76 atmosphere + 6-DOF kernel; every result carries model, units, validity envelope and proof |
| [cfr-solver-zig](https://github.com/SMC17/cfr-solver-zig) | Counterfactual-regret trainer for Kuhn poker, in Zig | An independent Python verifier checks the exact value (-1/18) and both best responses with fractions; the trained policy must stay under 0.01 NashConv |

## Upstream

- [uber/h3#1303](https://github.com/uber/h3/pull/1303): docs: add the Zig binding to community bindings (open). The binding: [zig-h3](https://github.com/SMC17/zig-h3), all 70 H3 v4 functions, cross-validated against `libh3` v4.1.0.

## The rule

No claim without an oracle. No oracle without a mutation check. No merge without all three. If a number here ever fails to reproduce, that is a bug. File it.

[Writing](https://sunlitmoon.online) · [LinkedIn](https://www.linkedin.com/in/sean-collins17)
