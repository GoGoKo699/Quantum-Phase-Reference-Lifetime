# Thirty questions about phase reference lifetime

The first ten milestones build the measurement model from a single sign. The next twenty follow two receiver designs, their lifetime bounds and a separate guarantee for the total number of mistakes. Each group links to its source, and each question names the earlier steps it uses. The [reading bridge](ANCHOR_BRIDGE.md) gives the section numbers in the review by Bartlett, Rudolph and Spekkens.

## Background and preliminaries

### A sign needs a reference

Read [the model](../science/model.md) alongside review §§II.B–C and IV.A.1.

**M01 · What makes a plus sign different from a minus sign?**
Start with the two amplitudes of a signal. The sign changes their relative phase by half a turn while leaving both number probabilities unchanged.

**M02 · What does the common unknown angle hide?**
Using M01, average over the same rotation on the reference and signal. Explain why interference between different total charges disappears while relative phase can survive inside one sector.

**M03 · Where can two alternatives interfere?**
Apply M02 to the pair formed by one rung and an occupied signal, or the next rung and an empty signal. Their equal total charge explains why a sign reader needs adjacent reference coherences.

**M04 · Why can a counter be quantum yet carry no phase reference?**
Use M02 to distinguish the number of different charges from the dimension of a single charge sector. A rotation acts identically on every state in the counter, allowing superpositions within that sector.

### From a measurement to a stream

Read review §§VI.A.2 and VI.B.2, the [receiver assumptions](../science/model.md) and [what a sign measurement can see](../science/ladder.md#what-a-sign-measurement-can-see).

**M05 · What does the next signal supply on average?**
Return to M01. The fair sign cancels the off-diagonal entries of its density matrix. Independence lets the receiver average earlier unrevealed signs this way even when it adapts its actions.

**M06 · What can one outcome do to charge?**
Combine M02 and M03. Resolve an outcome into contributions with definite net charge transfers. Explain why supplying a charge eigenstate allows a negative net transfer without supplying an orientation.

**M07 · What can survive between arrivals?**
Using M04 and M06, classify a guess, a live quantum counter and a discarded system. Distinguish the hard range of all retained charges from the resources used temporarily inside a slot.

**M08 · What does an accurate answer guarantee?**
Use M05 to relate the mean product of true and reported signs to the success probability for one position. Use the [four-slot check](../verification/README.md) to see why multiplying these probabilities can give the wrong whole-word score.

**M09 · Why does the state left after readout matter?**
Combine M03 and M08. A sign measurement fixes today's outcome probabilities. Its state update determines which adjacent coherences remain available tomorrow.

**M10 · What is being optimized?**
Bring M05–M09 together. Compare receivers at the same number of charge levels and the same fixed error tolerance at every slot. Allow classical feedback in both cases and change only the quantum multiplicity allowed between arrivals. Explain how a run can meet a total mistake target even when one position has large error.

## Narrative and innovation

### One state per charge

Follow [the ladder construction](../science/ladder.md#a-receiver-that-restores-the-populations) and [its feedback bound](../science/ladder.md#why-feedback-cannot-improve-the-power). Review §VI.B.2 motivates the back-action question.

**M11 · How much bias is available now?**
From M03 and M10, sum absolute adjacent coherences over the classical histories with their probabilities included. Explain why the bias cannot exceed this sum even if the receiver adjusts to every earlier guess.

**M12 · How can each rung regain its population?**
Use M05, M06 and M09. Split each total-charge sector between two possible transfers in proportion to the original populations of its two contributing rungs. Check how the endpoint sectors send all their weight one way.

**M13 · Why do the populations alone fail to predict lifetime?**
Compare M11 with M12. The overlap of neighbouring transfer amplitudes controls coherence loss. Trace how a sine-fourth population profile bounds the loss per use by a constant times $`D^{-4}`$, including contributions from the ends.

**M14 · How can a proof follow arbitrary feedback?**
Apply M11 to two hypothetical paths beginning one rung apart. The overlap of their record distributions bounds surviving coherence, even when contributions from several paths add at the same output.

**M15 · What uncertainty must a useful measurement leave?**
Combine M11 and M14. When record overlap stays high, good sign accuracy forces ambiguity about the incoming number. Subtract its conditional mean given the past and current label to isolate a residual with zero mean given the past.

**M16 · Can a later record resolve that uncertainty?**
Use M07 and M15. With a fixed record, the lower path receiving one unit and the upper path receiving zero reach the same charge. One state per charge forces identical continuations there. Identify exactly why this inference can fail with a neutral quantum register.

**M17 · Why is the quartic order optimal?**
Combine M13–M16. Over a block of length proportional to the squared ladder size, incoming fluctuations force the discarded charge to correlate with the residuals. Translate the resulting minimum coherence loss per block into a bound on the total number of blocks. Use the same bound after simulating skipped arrivals with maximally mixed qubits.

### Remembering incomplete counts

Read [the counter receiver](../science/counters.md) and [the finite example](../verification/README.md). Review §II.C explains the multiplicity space in which these counters act.

**M18 · Why keep an imprecise count?**
Start from M04 and M16. Compare a counter initialized at one known number with a coherent packet. The overlap of its two possible translations determines how much sign interference survives.

**M19 · Which counts must stay coherent?**
Using M18, draw the intervals covering four successive arrivals. Keep unfinished counts in quantum registers and replace completed sibling readings by their parent's reading. Explain why the number of live registers grows logarithmically.

**M20 · How can a small register count a long interval?**
Apply M19 to a completed parent. Subtract both decoded child readings from the parent residue. Only three bounded packet offsets remain, so the signed difference can be recovered without storing the full count coherently.

**M21 · How does a noisy estimate enforce a hard bound?**
Use M06, M19 and M20 to track the change of the prefix estimate. The ladder's displacement is minus the sum of the current cover's offsets. Check the negative transfer in the [four-slot example](../science/counters.md#four-slots-with-a-negative-transfer).

**M22 · Why can one still read the sign?**
Use M03, M05 and M18–M21. For the marginal calculation, condition on earlier numbers and completed readings. Match the two incoming alternatives at equal final charge and equal register labels to obtain the product of adjacent overlaps.

**M23 · What does the extra storage buy?**
Combine M19, M21 and M22. Let the packet width grow as the square root of the tree depth. The total guard space grows as depth to the three-halves power. Invert that relation and account separately for the number of neutral qubits.

### Why even unrestricted neutral storage has a limit

Read [the general upper bound](../science/ceiling.md). The proof returns to the symmetry in review §§II.B–C without assuming that a receiver uses counters.

**M24 · How can a proof track both sign and number?**
From M05 and M08, pair each signal with an outside qubit. Measuring that qubit in one basis prepares the sign ensemble, while its number basis indexes charge paths. Explain why the receiver gains no extra access.

**M25 · What remains bounded for every receiver?**
Use M06, M07 and M24 to subtract all net transfers from the input numbers through each slot. Every resulting prefix displacement must fit the charge range, regardless of the dimension at each charge.

**M26 · How does sign accuracy force the maxima to separate?**
From M24 and M25, split an interval into four children and compare the second and fourth maxima. Their difference is bounded by the total shortfall from the parent maximum. Contrast flips in the first and third children. Only the latter move one of the two maxima alone. Show how the commutator reads out a sign bias, and why clipping controls the cost of rare large differences.

**M27 · Which resource changes the lifetime?**
Combine M17, M23 and M26. Orthogonal contrasts across the tree let Bessel's inequality bound their total squared size. Explain why each scale costs a square root of the depth on average. Recover both [lifetime laws](../science/model.md) and use M16 to identify where the proof for a single ladder stops applying.

### How many answers must be right together?

Read [the ladder bound](../science/ladder-errors.md), [the neutral memory bound](../science/mistake-budget.md) and [the eight-slot example](../verification/README.md#eight-slots-and-one-allowed-mistake). Review §IV.A.1 supplies the number and phase alternatives used in the proof.

**M28 · How can a proof select accurate runs without losing the charge bound?**
Use M08, M24 and M25 to compare a sharp success projection with the polynomial filter. A term of degree $`r`$ in the mistake count can flip at most $`r`$ idlers. Derive the change in every prefix displacement and explain why the receiver never performs this selection. For a single ladder, show instead that a passing run has many clean blocks. Distinguish selecting block positions by their unconditional probabilities from conditioning the receiver on a correct answer.

**M29 · How many levels of the tree matter?**
Apply M26–M28 to a run allowing $`k`$ mistakes. Write a transverse flip as the sum of terms that create and remove an error. Bound the squared norms of the removal terms by the filtered mean error. Account for the extra cost per contrast and explain why stopping after about $`\log_4(k+1)`$ levels gives the required lower bound. Compare M17 with the [matching argument](../science/ladder-errors.md#finding-a-common-charge-difference). Color the pairs in a group of six strings at offsets one and two. For one color, check that adding singleton inputs restores the maximally mixed state. Use M17 on the rescaled ladder.

**M30 · Can a receiver attain that charge cost while answering immediately?**
Use M19–M22 and M29. Treat each of $`k+1`$ blocks as a leaf, center the charge during an unfinished block and allow room for fluctuations. Explain why comparing the full coherent states is enough to control the change in pass probability. For the ladder, sum the marginal error bounds and apply Markov's inequality. Identify why the reverse implication from reliable runs to a small expected error count can fail. Evaluate both charge requirements for two mistakes, the square root of the stream length and a fixed 10% allowance.
