# Sean Collins

I write systems code, mostly in **Zig**, with **Elixir/OTP** around it where something has to stay up. The habit that ties it together: a result should come with a way to check it.

## Start with one of these

| Project | The problem | How it checks itself |
| --- | --- | --- |
| [zig-h3](https://github.com/SMC17/zig-h3) | Uber's H3 hexagonal grid from Zig | Wrapper over `libh3` v4.1.0, with a second pure-Zig path tested against it. `zig build test`: 211/211 |
| [zkdb](https://github.com/SMC17/zkdb) | A small columnar time-series database with q-style verbs and asof joins | `zig build test demo`: 50/50, then writes a column, reopens it and sums it |
| [faiss-zig](https://github.com/SMC17/faiss-zig) | Vector search in plain Zig: Flat, HNSW, IVFFlat, IVFPQ | `zig build test`: 76/76, including SIMD against scalar |
| [cfr-solver-zig](https://github.com/SMC17/cfr-solver-zig) | Solving Kuhn poker by counterfactual regret | A separate Python script scores the policy exactly with fractions (game value -1/18) |

Counts are from Linux x86_64, Zig 0.16.0, on December 29, 2026.

## Also building

| Project | What it is |
| --- | --- |
| [MarketDataSimulator](https://github.com/SMC17/MarketDataSimulator) | A teaching exchange in .NET: price-time priority, snapshot and incremental market data, replay |
| [jevy](https://github.com/SMC17/jevy) | Options market-making lab in Zig with a Python research layer. Simulation and paper only |
| [zkdb-elixir](https://github.com/SMC17/zkdb-elixir) | zkdb from Elixir, through an Erlang NIF |
| [strip](https://github.com/SMC17/strip) | Aerospace computations that carry their model, units and validity range with each result |

## Upstream

[uber/h3#1303](https://github.com/uber/h3/pull/1303) adds the Zig binding to H3's community bindings list (open).

---

[Sunlit Moon](https://sunlitmoon.online) · [LinkedIn](https://www.linkedin.com/in/sean-collins17)
