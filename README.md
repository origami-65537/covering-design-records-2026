# Covering design record candidates (2026)

Verified ordinary covering design record candidates found on 2026-11-29 with decremental weighted/tabu local search.

| design | previous live table | this construction | Schönheim lower bound | repository lower bound | certificate |
|---|---:|---:|---:|---:|---|
| C(31,17,6) | 131 | **130** | 97 | 97 | `results/31.17.6.txt` |
| C(36,22,5) | 38 | **36** | 20 | 26 | `results/36.22.5.txt` |
| C(39,17,4) | 71 | **69** | 44 | 51 | `results/39.17.4.txt` |
| C(65,10,3) | 441 | **434** | 371 | 384 | `results/65.10.3.txt` |

The previous live-table and repository lower-bound values were checked against `coveringrepository.com` on 2026-11-29. The La Jolla final archive is Zenodo v1.2.1, record `24119701` (published 2026-11-10).

## Certificate format

One block per line, points numbered `1..v`, no header. This is the `v.k.t.txt` format used by Cairn Commons.

## Verification

```bash
python3 verify.py 31 17 6 results/31.17.6.txt
python3 verify.py 36 22 5 results/36.22.5.txt
python3 verify.py 39 17 4 results/39.17.4.txt
python3 verify.py 65 10 3 results/65.10.3.txt
```

Expected output:

```text
C(31,17,6) with 130 blocks: VALID
C(36,22,5) with 36 blocks: VALID
C(39,17,4) with 69 blocks: VALID
C(65,10,3) with 434 blocks: VALID
```

SHA-256:

```text
bfd83e42c3bc80a644716c517706b363c876de2938e3af8eceb75e15032b373e  results/31.17.6.txt
56078592ba76c2cf0ec16890b4f27486411dc06735f1a28122738fc1d0cd9c4f  results/36.22.5.txt
31ed3d5e225246aaac91c7a29125b5588edb46446dc57536aa3c1edb8cd41c9b  results/39.17.4.txt
cb7151615fd2e7fe86f357bdbe7eac866d8c7da234879d665e5174e6a536be38  results/65.10.3.txt
```

## Structural notes

C(36,22,5) is unusually symmetric. Four independent 36-block solutions found during the search have the same colored incidence-graph canonical certificate, so they are mutually isomorphic. The color-preserving automorphism group has order 2,654,208 = 2^15 * 3^4 and is transitive on both points and blocks. The design is also self-dual; when point/block colors are removed, the full incidence automorphism group has order 5,308,416 and one orbit on all 72 incidence vertices.

In this C(36,22,5) construction, each block intersects the other blocks in 12, 15, or 18 points, with respective counts 24, 8, and 3. Point-pair replication has the same distribution. Perturbed states near the original 38-block construction repeatedly fell back into the same highly symmetric 36-block structure during local search.

## Search provenance

Solver: `wls2` from [WynandVStaden/covering-design-records](https://github.com/WynandVStaden/covering-design-records), commit `9919be78ad91009d75e3f4af10c1e3c9117240ee` (MIT license), with a local patch that saves improving partial states and randomizes deletion among the five cheapest blocks during shrink mode.

- C(31,17,6): weighted `wls2` seed 303 first reached a 130-block state with two uncovered 6-subsets; a fresh reseed initialized from that state reached a full 130-block cover in 16.4 seconds.
- C(36,22,5): `NOWEIGHT=1`, tenure 7, noise 0.05, seeds 1–4; all seeds reached 36 blocks.
- C(39,17,4): weighted `wls2` seed 314 first reached 70 blocks in 9.7 seconds. A focused 30-minute batch initialized from that 70-block cover then reached a full 69-block cover: seed 1004, tenure 3, noise 0.12, shrink target 69. Earlier 180-second runs at 69 blocks repeatedly stalled at one or two uncovered 4-subsets.
- C(65,10,3): weighted `wls2` seeds 1–4 reached 437; `NOWEIGHT=1` continuation with tenure 2 reached 435. Focused reseeding around a one-triple-defect 434-block partial state produced valid 434-block covers in three independent runs. The retained certificate is the first of those runs.

## License

Source code and documentation in this repository are licensed under the MIT License. The covering-design certificate data files under `results/` are dedicated to the public domain under CC0 1.0 Universal. See `LICENSE`.
