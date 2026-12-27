# From one relative phase to a lifetime

A sender gives you a small reference and then sends qubits one by one. Each qubit is either in phase with the reference or half a turn out of phase. You must answer before the next one arrives. What should you leave in the receiver after each guess?

The starting point is Stephen D. Bartlett, Terry Rudolph and Robert W. Spekkens, [*Reference frames, superselection rules, and quantum information*](https://arxiv.org/pdf/quant-ph/0610030), Rev. Mod. Phys. **79**, 555 (2007), [DOI](https://doi.org/10.1103/RevModPhys.79.555). Section and equation numbers below refer to arXiv version 3, dated 10 April 2007.

## Where the sign is stored

In §II.B, Eqs. (2.1) and (2.4)–(2.7), the review's total photon number generates a phase rotation. Here **charge** plays that role. The reference charge is the rung index, the signal charge is zero or one, and the same unknown angle rotates them both. Averaging over this angle erases interference between distinct total charges. Alternatives at the same total charge retain their relative phase.

For a concrete first use, take two reference levels with equal amplitudes. Set the common phase to zero, which leaves all allowed outcome probabilities unchanged. With the reference listed first and the sign denoted by $`s`$, the joint input is

```math
\frac{|00\rangle+s|01\rangle
+|10\rangle+s|11\rangle}{2}.
```

Total charge one occurs with probability one half. There the two signs give orthogonal states, distinguished by the sum and difference of the two basis vectors. Total charges zero and two occur with probability one quarter each. Each has only one basis vector, so the receiver guesses fairly. The total success probability is three quarters. A single reference charge would give only one half.

This calculation uses the pair of alternatives in §IV.A.1, Eqs. (4.8)–(4.9). The review maps a qubit into a chosen total-charge sector. Here the token and signal arrive separately, and their product occupies several sectors. The endpoints contribute real errors. The [ladder proof](../science/ladder.md) sums the interference available from all adjacent rungs.

## What the receiver can keep

Section II.C decomposes a representation into charge sectors and multiplicity spaces. For a phase rotation, every vector of one charge acquires the same phase. If several orthogonal vectors have that charge, the receiver can store quantum information in their relative amplitudes. A neutral counter uses exactly this freedom. Its different readings all have charge zero.

Section VI.A.2 treats the reference as part of a joint measurement. Section VI.B.2 asks how back-action affects later measurements. Its worked example uses a spin direction and averages earlier outcomes. It also discusses an optical phase reference and quadratic longevity. The [model here](../science/model.md) places a hard cap on the retained charge at every arrival, allows classical feedback and optimizes the state update. The two receivers differ in whether one charge can carry multiple orthogonal quantum states.

The distinction is visible even before studying optimality. Measuring the total charge in the two-level example is harmless for the first guess. A projective measurement of that charge erases the coherence between adjacent sectors that a later guess needs, even if its result is forgotten. The [ladder receiver](../science/ladder.md) performs the sign comparison coherently across sectors and adjusts how much charge to discard.

## How the lifetime bounds follow

The review supplies the symmetry and the question about reuse. The steps below are developed in this project's proofs.

1. [One state per charge](../science/ladder.md). Restoring populations keeps the reference away from its boundaries. Preserving adjacent coherences also requires neighbouring sectors to leave almost indistinguishable transfer records. The reverse argument compares two paths one rung apart and bounds how long feedback can hide their difference.
2. [Extra neutral storage](../science/counters.md). A coherent counter can respond to the input number without distinguishing its two values perfectly. Several counters keep estimates for intervals of different lengths. Their combined error limits the displacement of the reference on every path.
3. [Arbitrary receivers](../science/ceiling.md). A proof using an outside qubit for each signal turns charge conservation into bounds on all prefix sums. Comparing interval maxima and using orthogonal contrasts shows why increasing the number of neutral states still leaves a finite lifetime.

The [four-slot calculation](../verification/README.md) gives success probability 0.625 at each position and about 0.212 for the complete word. Independent errors would give about 0.153 for the word. This is why the [thirty milestones](MILESTONES.md) treat the scoring rule as part of the physics.

## From one wrong sign to a failed run

Imagine two receivers that each miss a tenth of the signs on average. One makes exactly one error in ten on every run. The other is always right on nine runs in ten and always wrong on the rest. A rule allowing 10% mistakes gives the first receiver a perfect pass rate and the second a 90% pass rate. This is a comparison of scoring rules. The physical receiver still has to obey the symmetry and the charge cap.

To derive the [charge requirement for a mistake budget](../science/mistake-budget.md), return to the two alternatives in §IV.A.1. In the proof, an outside qubit keeps a coherent copy of the incoming number. Reading that outside qubit in the sign basis reveals which sign was sent. Reading its number instead lets us track the charge of a possible path. The receiver has access to neither reading.

A sharp test for a successful run in the sign basis can mix paths that differ in many input numbers. A polynomial of degree three in the mistake count changes at most three input numbers in any term. Each prefix charge can then move by at most three units. This observation turns a pass probability into a bound that can still use the symmetry argument from §II.B. The [eight-slot check](../verification/README.md#eight-slots-and-one-allowed-mistake) lets you compare the direct charge paths with a calculation using shared angles.

## What if two rungs are one step apart in the new units?

Take the alternatives $`0000`$ and $`1010`$ in a block of four arrivals. Counting excitations gives zero or two. To read the relative sign, multiply guesses one and three. In the [four-sign check](../verification/README.md#one-ladder-and-a-block-of-signs), compare this with multiplying all four guesses.

Average an eight-level ladder over rotations by zero and half a turn as in the symmetry average of §II.B. The signal above is unchanged. Every coherence between even and odd rungs disappears. Label the two classes and renumber the rungs within each class from zero through three. Discarding one unit sends an even rung to an odd one and vice versa. Check what happens to rung four for both signal alternatives. Why does a second quantum state at each charge survive this reduction? The [block proof](../science/ladder-errors.md) explains how to find many pairs with a common gap.

For the earlier analyses, the role of counting trees and the precise distinction from whole-word readout, see [related work](../references/RELATED_WORK.md).
