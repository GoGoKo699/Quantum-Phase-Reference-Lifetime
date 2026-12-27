# A mistake budget on a single charge ladder

A pass means at most $`k`$ mistakes among $`n`$ immediate answers. The receiver may remember its entire classical record, but can keep only one quantum state per charge. Even if errors concentrate on a few failed runs, how small can the ladder be?

**Theorem.** In the [single-ladder model](model.md), let $`D_{\rm lad}`$ denote the least number of consecutive charge levels giving pass probability at least $`p`$. Fix $`0\lt p\lt1`$ and $`0\lt\delta\lt1/2`$. Uniformly for integers $`0\le k\le\delta n`$,

```math
D_{\rm lad}=\Theta_{p,\delta}\!\left(
\frac{\sqrt n}{(k+1)^{1/4}}\right).
```

The same order holds for a guarantee on every fixed sign word. The receiver can independently flip each sign with a private fair bit using a charge-diagonal gate, then undo the flip on its reported answer. This reproduces the uniform-word error law on every input. Conversely a guarantee on every word holds on average.

With $`k=\lfloor\sqrt n\rfloor`$, the cost is of order $`n^{3/8}`$. The [neutral counter receiver](mistake-budget.md) needs only order $`n^{1/4}(\log n)^{3/2}`$ levels. Extra quantum memory can improve the cost even though every one of its states transforms identically under phase rotations.

## An upper bound from restoring the populations

Write $`K=k+1`$ and let $`H`$ count mistakes. Use the [stationary instrument](ladder.md#a-receiver-that-restores-the-populations) at every arrival. Its first error probability is at most $`a/3`$ and the increase per slot is at most $`4a^2/3`$, where $`a=\sin^2(\pi/(D+1))`$. Hence

```math
\Pr(H\ge K)\le\frac{\mathbb E H}{K}
\le \frac{na+2n(n-1)a^2}{3K}.
```

Take $`D=\lceil C\sqrt n/K^{1/4}\rceil`$. Both terms are uniformly small for a sufficiently large constant $`C`$ depending on $`p`$. The receiver counts no errors itself. It uses one token, the two possible transfers per measurement and no persistent counter.

## Turning a reliable block into one readable sign

The difficult direction is to extract many informative measurements from a probability of passing. A lower bound on **mean** mistakes alone would allow most mistakes to occur on failed runs.

Use $`B=2K`$ disjoint consecutive blocks of length $`L=\lfloor n/B\rfloor`$, ignoring any suffix. First suppose $`L`$ is large enough in terms of $`p`$. On a passing run at least $`B-k`$ blocks are correct in full. The **unconditional** probability of a clean block, averaged over block positions, is therefore at least $`p/2`$. At least a fraction $`p/4`$ of the blocks have individual clean probability at least $`p/4`$. Fix one such position. The selection uses the receiver's probability law alone.

### Where is the interference?

Set the common phase to zero. Average over the incoming reference and classical history at this block, keeping their correlations. Since the new signs are independent, the block induces a POVM $`G_g`$ on its $`L`$ inputs, indexed by the word of guesses $`g`$. With $`N=2^L`$, let $`Z_g`$ be diagonal in the number basis with entry $`Z_g(x)=\prod_{i:x_i=1}g_i`$. Define

```math
\rho=N^{-1}\sum_g Z_g G_g^{\mathsf T}Z_g,
\qquad |u\rangle=N^{-1/2}\sum_x |x\rangle .
```

This is a positive matrix with every diagonal entry $`1/N`$ by completeness. The input sign word $`g`$ is $`Z_g|u\rangle`$. Its amplitudes are real, so $`\langle u|\rho|u\rangle`$ equals the clean probability. The receiver never needs to prepare this auxiliary matrix.

### Finding a common charge difference

We need disjoint pairs of number strings whose charges differ by the same amount, of order $`\sqrt L`$. First group the strings to control how much of the success probability could come from the diagonal.

1. Put the strings of weight $`w`$ in row $`w`$ in any fixed order, aligned at the left. Each column occupies consecutive rows by unimodality of the binomial coefficients. There are $`\binom{L}{\lfloor L/2\rfloor}`$ columns.
2. In each column separate rows by residue modulo $`s=\lfloor c_p\sqrt L\rfloor`$. Cut each resulting list into consecutive groups of at most $`M=\lceil32/p\rceil`$ entries, using full groups first. Neighbours in a group have weight difference $`s`$.

The number $`J`$ of groups has at most one remainder per column and residue, so

```math
J/N\le 1/M+s\binom{L}{\lfloor L/2\rfloor}/N\le p/8 .
```

Here we use the central binomial bound, choose a sufficiently small fixed $`c_p\gt0`$ and take $`L`$ large enough that $`s\ge c_p\sqrt L/2`$.

The normalized uniform vectors on the groups are orthogonal and span a space containing $`u`$. Their projector thus has expectation at least $`p/4`$ in $`\rho`$. Its diagonal contributes exactly $`J/N`$. The remaining contribution satisfies

```math
\sum_C\ \sum_{x\prec y\in C}
\frac{2\,\mathrm{Re}\,\rho_{xy}}{|C|}\ge p/8 ,
```

where $`C`$ runs over groups and $`x\prec y`$ means that $`x`$ is earlier than $`y`$.

Number positions from zero inside each group. Give the pair at positions $`i,i+t`$ the color $`(t,\lfloor i/t\rfloor\bmod 2)`$. For fixed $`t`$ two pairs sharing a string have opposite colors. Each color therefore forms a matching, with charge gap $`h=ts`$. There are at most $`2(M-1)`$ colors. One matching contributes at least $`p/(16M)`$, even if some terms are negative. Among the good block positions, at least a fraction $`1/(M-1)`$ admit such a choice with the same $`t`$. Keep those positions. The selected pairs may differ between blocks.

### Reading the new sign

Imagine a signal with charges zero and $`h`$ and fair relative sign $`z`$. For each selected pair in group $`C`$, choose the following branch with probability $`2/(N|C|)`$. Embed the two signal levels into $`x,y`$ respectively, producing $`(|x\rangle+z|y\rangle)/\sqrt2`$ at phase zero. Their charge difference is exactly $`h`$, so the embedding needs only a fixed charge translation. Run the original block and answer with $`Z_g(x)Z_g(y)`$, the parity on the positions where the strings differ.

Each paired endpoint now has mass $`1/(N|C|)`$ averaged over the sign. Supply the rest of its mass up to $`1/N`$ as a singleton number string, and all the mass of every unpaired endpoint the same way. On singleton branches discard the signal and guess fairly. Disjointness makes every probability nonnegative.

The averaged block input is exactly $`I/N`$. Ignore the simulation choices in the original controller and use the original guesses for its feedback. The joint history and memory entering the next block have their original marginal law. At unselected blocks run the controller on maximally mixed dummy inputs. By induction each retained block has its original incoming law, regardless of earlier correlations.

For a selected pair, subtracting the two sign probabilities and dividing by two leaves the real off-diagonal entry of $`G_g`$. Multiplication by the parity and the branch weight gives $`2\,\mathrm{Re}\,\rho_{xy}/|C|`$ after summing over $`g`$. The new bias is exactly the matching contribution. It is bounded below by a positive constant at **every** selected position.

For example, $`0000`$ and $`1010`$ differ at positions one and three. The correct parity is $`g_{1}g_{3}`$. Including the other guesses can destroy all bias, as the [finite example](../verification/README.md#one-ladder-and-a-block-of-signs) illustrates.

## Counting the available rungs

Each simulated block is one covariant instrument in a new problem. Its internal registers are transient. Skipped blocks can be composed with neighbouring instruments. The new input already has gap $`h`$ by definition. The next step changes charge units in this whole experiment.

Average the initial memory under rotations by multiples of $`2\pi/h`$. Each new signal is invariant under those rotations, so covariance leaves the guess statistics unchanged. This removes coherences between different residues modulo $`h`$. Retain the residue $`u_0`$ as a classical label. In a Kraus branch of fixed net discard $`d`$, a starting charge $`u_0+hj`$ and incoming number $`hq`$, with $`q=0,1`$, give

```math
\begin{aligned}
u_1&=(u_0-d)\bmod h,\\
j'&=j+q-(d+u_1-u_0)/h .
\end{aligned}
```

The outgoing residue is independent of the coherent alternative $`q`$. Refinement by discard is allowed by the [charge-sector decomposition](ladder.md#what-a-sign-measurement-can-see). The quotient map has integer net discard and exactly the same amplitudes. Trace preservation on each residue follows by restriction to its input subspace. Shorter residue classes can be padded with unused levels and completed by a separate number measurement on the unused subspace.

We have an ordinary sign receiver with classical feedback and a single ladder of $`W=\lceil D/h\rceil`$ levels. Positive bias forces $`W\ge2`$. The [quartic lifetime bound](ladder.md#why-feedback-cannot-improve-the-power) applies to the selected slots, of which there are at least a constant times $`K`$. Therefore $`W=\Omega_p(K^{1/4})`$. Since $`D\ge hW/2`$ and $`h\ge s`$,

```math
D=\Omega_p(\sqrt L\, K^{1/4})
=\Omega_p(\sqrt n/K^{1/4}).
```

Retaining quantum multiplicity at fixed charge would carry that same multiplicity into the quotient. This is precisely where the single-ladder restriction matters.

## Short blocks and a fixed error fraction

When $`L`$ is bounded in terms of $`p`$, including $`L=0`$, we have $`K=\Omega_p(n)`$. The required lower bound reduces to order $`n^{1/4}`$. Here is the [fixed-fraction argument](mistake-budget.md#the-two-ends-of-the-range) with the ladder lifetime.

Set $`b=1-2\delta`$ and let $`A=O_\delta(D^4)`$ bound the number of slots achievable at marginal bias $`b/4`$. Partition into intervals of lengths between $`M_0=\lceil4(A+1)/b\rceil`$ and $`2M_0`$, unless $`n\lt M_0`$ when the result already holds. Conditional on the past at each interval start, even revealing past true signs in the analysis, the stored state is an admissible token. At most $`A`$ positions in the interval can have conditional bias at least $`b/4`$. Otherwise use only those positions and simulate every other arrival with a maximally mixed input, contradicting the lifetime bound.

The sum of true signs times guesses in an interval of length $`\ell`$ lies in $`[-\ell,\ell]`$ with conditional mean at most $`b\ell/2`$. A pass requires total score at least $`bn`$. Conditional Hoeffding and $`\sum\ell^2\le2M_0n`$ give pass probability at most $`\exp(-b^2n/(16M_0))`$. A fixed positive pass probability implies $`n=O_{p,\delta}(D^4)`$, completing the proof. The constants may depend on confidence and the limiting error fraction.
