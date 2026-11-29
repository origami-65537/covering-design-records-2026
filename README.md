# Covering design record candidates (2026)

Verified ordinary covering design record candidates C(36,22,5)=36 and C(65,10,3)=434, found on 2026-11-29 with decremental weighted/tabu local search.

| design | previous live table | this construction | Schönheim lower bound | certificate |
|---|---:|---:|---:|---|
| C(36,22,5) | 38 | **36** | 20 | `results/36.22.5.txt` |
| C(65,10,3) | 441 | **434** | 371 | `results/65.10.3.txt` |

The previous live-table values were checked against `coveringrepository.com` on 2026-11-29. The La Jolla final archive is Zenodo v1.2.1, record `24119701` (published 2026-11-10).

## Certificate format

One block per line, points numbered `1..v`, no header. This is the `v.k.t.txt` format used by Cairn Commons.

## Verification

```bash
python3 verify.py 36 22 5 results/36.22.5.txt
python3 verify.py 65 10 3 results/65.10.3.txt
```

Expected output:

```text
C(36,22,5) with 36 blocks: VALID
C(65,10,3) with 434 blocks: VALID
```

SHA-256:

```text
56078592ba76c2cf0ec16890b4f27486411dc06735f1a28122738fc1d0cd9c4f  results/36.22.5.txt
cb7151615fd2e7fe86f357bdbe7eac866d8c7da234879d665e5174e6a536be38  results/65.10.3.txt
```

## Search provenance

Solver: `wls2` from [WynandVStaden/covering-design-records](https://github.com/WynandVStaden/covering-design-records), commit `9919be78ad91009d75e3f4af10c1e3c9117240ee` (MIT license), with a local patch that saves improving partial states and randomizes deletion among the five cheapest blocks during shrink mode.

- C(36,22,5): `NOWEIGHT=1`, tenure 7, noise 0.05, seeds 1–4; all seeds reached 36 blocks.
- C(65,10,3): weighted `wls2` seeds 1–4 reached 437; `NOWEIGHT=1` continuation with tenure 2 reached 435. Focused reseeding around a one-triple-defect 434-block partial state produced valid 434-block covers in three independent runs. The retained certificate is the first of those runs.
