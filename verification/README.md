# Reproduce the finite examples

Run [check.py](check.py) from the repository root with Python 3.9 or newer. The script uses only the standard library. It requires no downloads or input files and refuses to run with assertions disabled.

```sh
python3 verification/check.py
```

The four checks should print these lines, with probabilities and biases rounded to eight decimal places.

```text
Ladder: D=32, slot=1048, success=0.95079375
Adaptive: minimum bias=0.58251846, loss=0.18605961
Counters: marginal success=0.62500000, whole word=0.21166992
Ceiling: 5 orthogonal contrasts, 257 height paths
```

The [model](../science/model.md) requires an answer at every slot. The third line illustrates why the score matters. Every slot has success probability 0.625, yet the whole word is right with probability about 0.212. Multiplying the four marginal probabilities would give about 0.153.

## What each calculation checks

**[Stationary ladder](../science/ladder.md).** For 2, 3, 4, 8, 16 and 32 levels, the program constructs separate transition rules for populations and adjacent coherences. It checks both ends of the ladder, the stationary distribution, the initial visibility and the bound on visibility lost in each update. In the 32-level case it applies 1,047 updates before scoring the next answer.

**[Adaptive ladder](../science/ladder.md).** A separate four-level receiver changes its amplitudes and phases in response to previous guesses and discarded charges. The program enumerates all four-slot number and outcome paths. It obtains the physical biases from idler flips and the final adjacent coherence by adding complex amplitudes within each branch. It then compares the two path distributions started one rung apart. In particular, it checks the shifted continuation law where both paths exist and exercises cases where only the lower path survives. The other assertions cover the distance, conditional variance, orthogonality and charge-balance estimates. The reported loss is the decrease in total adjacent coherence over the block.

**[Neutral counters](../science/counters.md).** For four slots, nine ladder levels and counter half-width one, the program enumerates all 16 incoming number words and all 2,187 basis labels of the seven counter packets. It checks modular decoding, including both extreme residuals, and tests the charge margins at every cut. For each complete reading record and final charge it retains a vector of amplitudes over the incoming number words. A normalized Walsh transform converts that vector to amplitudes for the error word. This works because the input and guess signs enter only through their product and guesses do not control later operations. Squaring and summing over records gives the full joint law. The script compares each marginal to the analytic packet-overlap formula.

**[General ceiling](../science/ceiling.md).** A two-level tree on 16 positions gives five contrasts. The program checks their squared lengths and pairwise orthogonality. It takes the low 16 bits of each multiple of 251 from index 0 through 256 as the input numbers, with alternating zero and one units discarded. For every contrast it checks the child maximum inequality, the effect of each relevant bit flip and the clipping bound at radii one and two.

These are deterministic finite checks. Floating-point equalities use absolute tolerance 2e-10. The asymptotic lifetime bounds and the extension to arbitrary adaptive receivers rely on the proofs linked above.
