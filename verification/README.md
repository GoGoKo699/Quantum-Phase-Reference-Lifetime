# Reproduce the finite examples

From the repository root, run [check.py](check.py), [check_mistake_budget.py](check_mistake_budget.py) and [check_ladder_errors.py](check_ladder_errors.py) with Python 3.9 or newer. All three scripts use only the standard library and need no downloads or input files. Keep assertions enabled.

```sh
python3 verification/check.py
python3 verification/check_mistake_budget.py
python3 verification/check_ladder_errors.py
```

The first two scripts should print these lines, with probabilities and biases rounded to eight decimal places.

```text
Ladder: D=32, slot=1048, success=0.95079375
Adaptive: minimum bias=0.58251846, loss=0.18605961
Counters: marginal success=0.62500000, whole word=0.21166992
Ceiling: 5 orthogonal contrasts, 257 height paths
Eight slots: P(H<=1)=0.40490653, P(H=0)=0.22202437
PASS: filter, contrasts, two error laws, overflow and 45 guards
```

The [model](../science/model.md) requires an answer at every slot. The third line illustrates why the score matters. Every slot has success probability 0.625, yet the whole word is right with probability about 0.212. Multiplying the four marginal probabilities would give about 0.153.

## What each calculation checks

**[Stationary ladder](../science/ladder.md).** For 2, 3, 4, 8, 16 and 32 levels, the program constructs separate transition rules for populations and adjacent coherences. It checks both ends of the ladder, the stationary distribution, the initial visibility and the bound on visibility lost in each update. In the 32-level case it applies 1,047 updates before scoring the next answer.

**[Adaptive ladder](../science/ladder.md).** A separate four-level receiver changes its amplitudes and phases in response to previous guesses and discarded charges. The program enumerates all four-slot number and outcome paths. It obtains the physical biases from idler flips and the final adjacent coherence by adding complex amplitudes within each branch. It then compares the two path distributions started one rung apart. In particular, it checks the shifted continuation law where both paths exist and exercises cases where only the lower path survives. The other assertions cover the distance, conditional variance, orthogonality and charge-balance estimates. The reported loss is the decrease in total adjacent coherence over the block.

**[Neutral counters](../science/counters.md).** For four slots, nine ladder levels and counter half-width one, the program enumerates all 16 incoming number words and all 2,187 basis labels of the seven counter packets. It checks modular decoding, including both extreme residuals, and tests the charge margins at every cut. For each complete reading record and final charge it retains a vector of amplitudes over the incoming number words. A normalized Walsh transform converts that vector to amplitudes for the error word. This works because the input and guess signs enter only through their product and guesses do not control later operations. Squaring and summing over records gives the full joint law. The script compares each marginal to the analytic packet-overlap formula.

**[General ceiling](../science/ceiling.md).** A two-level tree on 16 positions gives five contrasts. The program checks their squared lengths and pairwise orthogonality. It takes the low 16 bits of each multiple of 251 from index 0 through 256 as the input numbers, with alternating zero and one units discarded. For every contrast it checks the child maximum inequality, the effect of each relevant bit flip and the clipping bound at radii one and two.

## Eight slots and one allowed mistake

The [mistake budget check](check_mistake_budget.py) puts four arrivals in each of two counter leaves. Its root covers both leaves. The token and all three packets have amplitudes $`(1/2,1/\sqrt2,1/2)`$ on consecutive positions. With nine charge levels and counter modulus seven, two calculations of the full distribution of the mistake count agree.

1. **Number paths.** Enumerate the 256 input strings and 81 initial charge and packet labels. Track each prefix inside the two blocks and decode the three counter readings. Group amplitudes by readings and final charge before the Walsh transform. This retains interference among compatible paths.
2. **Shared angles.** Use the [angle mixture](https://github.com/GoGoKo699/Quantum-Off-the-Wall/blob/fcc1dec3ff8c739f31b475b91b28b656138ff966/science/stream-distortion.md) for a receiver without overflow. The token and root angles affect all eight answers, and each leaf angle affects four. Given those angles the count in each block is binomial with error probability equal to the squared sine of half the accumulated angle. Average over the leaf angles first, then combine the two blocks at fixed common angle. Eleven equally spaced samples per angle integrate the trigonometric polynomial exactly in real arithmetic. The largest frequency is eight from the answers plus two from the packet density.

The mean count is $`4-\sqrt2`$. The probability of an error-free record is about 0.22202. Treating the answers as independent gives only 0.04401. Reducing the ladder to seven levels produces overflow on $`1/128`$ of the probability mass. The check does not claim that this mass equals the change in pass probability. For 45 choices of length, block count and confidence, a separate integer recurrence counts the number paths that respect the [guard width](../science/mistake-budget.md#charge-overflow-and-coherent-interference).

## Checks of the lower bound

The same script tests the filter inequalities for lengths 8, 16, 32, 64 and 256 at every integer allowance up to one third of the length. On 16 idlers, a Walsh transform checks that filters with $`m=2,3,4`$ have no terms flipping more than $`m-1`$ numbers. As a negative control the sharp projector onto at most one mistake has normalized Walsh coefficient $`-15/256`$ on the term flipping all sixteen. A fixed-seed complex state on these idlers tests the creation and removal commutator, Bessel bound and total transverse norm for two levels of the tree.

These are finite checks. The original script uses an absolute tolerance of 2e-10. The mistake budget script checks equalities with absolute and relative tolerances of 1e-10. The asymptotic claims and coverage of all adaptive strategies rely on the [lifetime proof](../science/ceiling.md) and the [mistake budget proof](../science/mistake-budget.md).

## One ladder and a block of signs

[The third script](check_ladder_errors.py) tests the [block proof](../science/ladder-errors.md) with eight charge levels. Direct propagation for four positive signs and an independent calculation using the measurement on number strings agree on the probability of no errors. Diagonal sign flips give the same probability for every word.

```text
Four slots: clean=0.84045504, mean errors=0.18848439, bound=0.26544078
0000 and 1010: bias=0.70501195, whole parity=0.00000000
PASS: 36 matchings, 26928 transitions, 8430 negative discards
```

Why multiply just two guesses? Only positions one and three differ between the two number strings. Their product reads the relative sign with bias $`16\,\mathrm{Re}\,\rho_{xy}`$, which agrees with a direct superposition test. Including the other guesses reduces the bias to zero. The probability of two or more mistakes is about 0.02538, below half the mean count, about 0.09424.

For blocks of two to four signs, the program checks that each color gives disjoint pairs with the same charge gap. It checks the group projection, recovered input weights and bias, then verifies the quotient charge update for ladders up to sixteen levels and gaps through nine. Numerical equalities use absolute tolerance $`10^{-10}`$. These small examples test the reduction. The asymptotic result uses the lifetime theorem for all adaptive receivers.
