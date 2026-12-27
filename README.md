# Quantum Phase Reference Lifetime

How many times can a receiver read a sign using the same finite phase reference? **Memory that carries no phase of its own changes the answer from a polynomial to a stretched exponential.**

A source sends independent fair signs encoded as the relative phase of a qubit. Each answer is due before the next qubit arrives. The receiver gets one aligned token and retains at most $`D`$ consecutive charge levels. All operations respect phase rotations. Classical feedback is available throughout.

At any fixed error tolerance $`0\lt\varepsilon\lt1/2`$ for **each individual answer**, the longest stream obeys the following laws as $`D`$ grows.

| Retained memory | Number of uses |
| --- | --- |
| One state per charge, plus classical records | $`\Theta_\varepsilon(D^4)`$ |
| Same charge range, plus neutral quantum storage | $`\exp(\Theta_\varepsilon(D^{2/3}))`$ |

Here a neutral register has the same charge in every state. It can count incoming excitations coherently. It cannot supply a phase standard. Its size is allowed to grow with the stream length.

## How the receivers work

The two signs differ only in an interference term. Measuring the incoming excitation number exactly would erase the sign. Ignoring the accumulated number entirely risks pushing the token off the ladder.

- **One ladder.** Interfere the two alternatives of equal total charge. Shape the charge transferred out in each sector so the distribution on the ladder is restored on average. The remaining loss in sign bias per use is at most of order $`D^{-4}`$.
- **Neutral quantum storage.** Count on several time scales at once. Each counter starts in a superposition of nearby integers. Read it only when its interval ends, then use completed counts to adjust the charge. For $`n`$ answers, $`O_\varepsilon(\log n\,\log\log(4n))`$ neutral qubits suffice, with $`O_\varepsilon((1+\log n)^{3/2})`$ charge levels.

Both methods always answer. Fresh charge eigenstates and ideal operations within charge sectors are allowed. No true signs are fed back. The guarantee averages over earlier outcomes at each position. Errors may be correlated, and the probability that the entire record is correct goes to zero at either lifetime scale.

## How many mistakes can a run tolerate?

A run of $`n`$ signs passes if at most $`k`$ answers are wrong. How many consecutive charge levels give a 95% chance of passing? The table gives the order of the minimum size. It applies to any fixed confidence strictly between zero and one. The last row holds uniformly for $`0\le k\le\delta n`$ with fixed $`0\lt\delta\lt1/2`$.

| Allowance | [One ladder](science/ladder-errors.md) | [With neutral storage](science/mistake-budget.md) |
| --- | --- | --- |
| Two mistakes | $`\sqrt n`$ | $`\sqrt n`$ |
| $`\lfloor\sqrt n\rfloor`$ | $`n^{3/8}`$ | $`n^{1/4}(\log n)^{3/2}`$ |
| $`\lfloor n/10\rfloor`$ | $`n^{1/4}`$ | $`(\log n)^{3/2}`$ |
| General $`k`$ | $`\sqrt n/(k+1)^{1/4}`$ | $`\sqrt{n/(k+1)}\,[\log(k+2)]^{3/2}`$ |

All mistakes count. The orders also hold when every fixed input word must meet the target. For a bounded allowance the two receivers need the same order of charge levels. For every growing allowance, neutral storage saves an asymptotically growing factor.

Why is the ladder more expensive? Divide the stream into $`2(k+1)`$ equal blocks, dropping a short suffix. A passing run must get at least half the blocks entirely right. Each sufficiently reliable long block can read a single sign whose two components differ by many charge units. Measuring the ladder in these larger units leaves fewer rungs. The quartic lifetime bound then limits the number of reliable blocks.

With neutral storage, the receiver gives each of $`k+1`$ blocks a counter and combines completed counts in a binary tree. It keeps answering inside each block. A polynomial filter gives more weight to accurate runs while limiting the change in charge at every earlier time.

## Read the result

| Question | Where to start |
| --- | --- |
| What is counted, and what changes if every answer must be correct? | [Model, theorem and joint-success bound](science/model.md) |
| Why can no adaptive ladder receiver beat the fourth power? | [Population restoration and the two-path proof](science/ladder.md) |
| How does a counter fit into finite memory, even when counts grow? | [Modular counters and a four-slot example](science/counters.md) |
| Why does even unrestricted neutral storage have a ceiling? | [Prefix maxima and incompatible observables](science/ceiling.md) |
| How does a clean block yield one sign with a large charge gap? | [Matching number strings and rescaling the ladder](science/ladder-errors.md) |
| What if only a few answers can be wrong with neutral memory? | [Error counts, blocked counters and the matching bound](science/mistake-budget.md) |
| Which earlier results are used? | [Related work and attribution](references/RELATED_WORK.md) |

## Learn and reproduce

Start with the [reference-frame bridge](learning/ANCHOR_BRIDGE.md) and the [30 milestones](learning/MILESTONES.md). The [reading guide](llms.txt) indexes the arguments by question.

Run `python3 verification/check.py`, `python3 verification/check_mistake_budget.py` and `python3 verification/check_ladder_errors.py` from the repository root. The [verification guide](verification/README.md) explains the finite tests and their limits. The matching asymptotic bounds depend on the proofs above.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
