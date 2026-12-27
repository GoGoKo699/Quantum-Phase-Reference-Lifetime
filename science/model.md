# What counts as another use?

A source and receiver share an orientation in phase space once. The source keeps sending a fair random sign relative to that orientation. The receiver has to answer now, before seeing the next sign. Can it keep doing so by changing how it stores the evidence of earlier interactions?

## The experiment

At slot $`t`$ the signal is a qubit of charges zero and one, in the state

```math
|\psi_{s_t}(\theta)\rangle
=\frac{|0\rangle+s_t e^{i\theta}|1\rangle}{\sqrt2}.
```

The $`s_t`$ are independent uniform signs. The same unknown $`\theta`$ rotates every signal and the initial memory by $`e^{i\theta Q}`$ with the appropriate number operator $`Q`$. The receiver may choose the initial state in the zero-phase description. One physical token with this alignment is supplied. There is no external phase readout, no replacement token and no correctness feedback.

Before signal $`t+1`$ arrives the receiver announces $`g_t\in\{+1,-1\}`$. It must always answer. For the marginal lifetime theorem we require at every slot

```math
\begin{aligned}
\Pr(g_t\ne s_t)&\le\varepsilon,\\
\mathbb E[s_t g_t]&\ge b=1-2\varepsilon .
\end{aligned}
```

These are equivalent. The probability includes the true signs and all receiver outcomes. It is unconditional at each fixed position. A rare, badly damaged branch may perform poorly. The receiver cannot designate even one fixed position for a completely random guess and then average over positions. We impose no requirement to return the token.

## Physical operations and memory

For each classical history and outcome the instrument is covariant. With $`U_\phi`$ and $`V_\phi`$ denoting the input and output phase rotations and $`\mathcal E`$ the outcome map, this means

```math
\mathcal E(U_\phi\rho U_\phi^\dagger)
=V_\phi\mathcal E(\rho)V_\phi^\dagger.
```

The sum over outcomes preserves trace. All classical records, including private feedback, are invariant. In particular they cannot store a continuously transforming classical angle. Covariance makes the success probability independent of $`\theta`$, so the proofs set it to zero. This choice of coordinates gives the device no new operation.

The retained system starts and ends each slot within charges $`0,\ldots,D-1`$. There are $`D`$ possible charges and the span is $`D-1`$. Include **all** persistent quantum systems. The incoming qubit and ancillas discarded within the slot are transient. The final memory can be discarded. Both receivers may keep unlimited neutral classical records and use time-dependent feedback.

| Receiver | Quantum storage between slots |
| --- | --- |
| Ladder | One basis state at each charge. No other retained quantum system. |
| With neutral memory | Any finite multiplicity at each charge. It may depend on the horizon. |

A multiplicity space is a set of orthogonal states with the same charge. Every such finite memory embeds into a ladder tensored with a register on which phase rotations act trivially. Conversely that register gives precisely this freedom. It may carry superpositions and entanglement, even though phase rotations of the reference act as the identity on the register itself.

Fresh ancillary inputs must be jointly invariant and initially independent of the receiver's stored state and the signals. Definite charges may be supplied or removed. Negative net discarded charge means a net supply. The cap concerns retained charge range. It does not bound the total number of excitations consumed, the multiplicity in the second model, the precision of control or the elapsed time. Arbitrary operations inside a fixed total-charge sector are allowed. No additional memory may return through an environment.

## Lifetime theorem

Fix $`0\lt\varepsilon\lt1/2`$. Let $`N_{\rm lad}`$ and $`N_{\rm mem}`$ be the longest admissible lengths at the given $`D,\varepsilon`$, optimizing the state and the entire causal policy for the requested horizon. As $`D`$ grows,

```math
\begin{aligned}
N_{\rm lad}&=\Theta_\varepsilon(D^4),\\
\log N_{\rm mem}&=\Theta_\varepsilon(D^{2/3}).
\end{aligned}
```

Constants may depend on the fixed error tolerance. The second statement gives the order of the logarithm, without identifying a sharp constant in the exponent. At $`D=1`$ all memory states are phase invariant, so the first sign is already inaccessible. At error tolerance one half even random answers last forever.

The [ladder argument](ladder.md) builds a population-preserving measurement and proves a matching bound for every adaptive ladder instrument. The [counter construction](counters.md) achieves the second law using at most $`O_\varepsilon(\log n\,\log\log(4n))`$ neutral qubits for $`n\ge2`$. The [prefix argument](ceiling.md) gives the matching bound even without a limit on neutral dimension. The minimum auxiliary memory for each intermediate lifetime remains open here.

## Passing a run with at most k mistakes

Keep the same signals, charge cap, mandatory answers and allowed operations. For either receiver, fix the number of arrivals $`n`$ and score a run by the total number of wrong signs $`H`$. Require $`\Pr(H\le k)\ge p`$ in place of the marginal guarantee. No receiver sees $`H`$ or learns whether it has exhausted its allowance.

With any fixed $`0\lt p\lt1`$ and $`0\lt\delta\lt1/2`$, the [single-ladder theorem](ladder-errors.md) gives the minimum number of levels with one quantum state per charge,

```math
D_{\rm lad}=\Theta_{p,\delta}\!\left(\frac{\sqrt n}{(k+1)^{1/4}}\right).
```

The stationary receiver suffices. For the lower bound, clean blocks yield sign tests on a ladder with wider rung spacing. At a fixed positive allowance fraction below one half the minimum is of order $`n^{1/4}`$.

The [neutral memory theorem](mistake-budget.md) gives the second cost below. Both formulas hold uniformly for $`0\le k\le\delta n`$,

```math
D_*=\Theta_{p,\delta}\!\left(
\sqrt{\frac{n}{k+1}}\,[\log(k+2)]^{3/2}\right).
```

For a bounded number of mistakes, a constant chance of passing needs order $`\sqrt n`$ levels. Allowing a fixed positive fraction below one half reduces the order to $`(\log n)^{3/2}`$. Between these extremes the [receiver](mistake-budget.md#upper-bound-with-one-counter-leaf-per-block) changes how often it closes counters, while the [converse](mistake-budget.md#lower-bound-from-the-entire-error-record) tracks how many time scales still require accurate signs.

## A check on what the theorem means

In the [four-slot example](counters.md#four-slots-with-a-negative-transfer) each sign succeeds with probability $`5/8`$. Direct [enumeration](../verification/README.md) gives about 0.21167 for all four correct. Multiplying four marginal probabilities gives about 0.15259. The discrepancy measures dependence between answers.

For a general warning, even a simultaneous receiver with a token occupying $`D`$ charges has whole-word success bounded above by

```math
P_{\rm all}\le D\,4^{-n}\binom{2n}{n}.
```

Here is a short derivation of the bound from the [streaming readout benchmark](../references/RELATED_WORK.md). Purify the token within neutral degeneracies and let $`r_j`$ be its nonnegative sector norms, so $`\sum_j r_j^2=1`$. In a fixed total-charge sector each signal number string selects one token charge and at most one populated token vector. The sign labels act by distinct binary characters on those strings. Average the measurement over sign flips and the corresponding permutation of answers. Its all-plus effect then has diagonal $`2^{-n}`$ by normalization, so positivity bounds every entry in magnitude by the same number. Weighting by the all-plus amplitudes and summing sectors gives

```math
\begin{aligned}
p_k&=2^{-n}\binom{n}{k},\\
P_{\rm all}&\le\sum_m\left(\sum_j r_j p_{m-j}\right)^2\\
&\le \left(\sum_j r_j\right)^2\sum_k p_k^2 .
\end{aligned}
```

Extend $`p_k`$ by zero. The last step is the triangle inequality for translated vectors. Cauchy–Schwarz and the central binomial identity finish the calculation. This is $`O(D/\sqrt n)`$. Thus the probability of a completely correct record must vanish when $`n/D^2`$ diverges, including at both lifetime scales above. The receiver can still be reliable at every individual position.
