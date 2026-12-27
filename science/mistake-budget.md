# How many charge levels buy a reliable run?

A receiver uses one finite phase reference to read a stream of independent fair signs. It must answer each sign immediately. A run of $`n`$ answers passes when it contains at most $`k`$ errors. If errors arrive together, a few bad runs can account for most of them. The accuracy of a typical answer alone therefore leaves the chance of passing undetermined.

Use the [same phase reference, signals and controls](model.md) with arbitrary finite neutral memory. Replace the per-position accuracy condition by $`\Pr(H\le k)\ge p`$, where $`H`$ counts errors. Let $`D_*`$ be the least number of charge levels that suffice at every cut, including initialization.

**Theorem.** Fix $`0\lt p\lt 1`$ and $`0\lt\delta\lt 1/2`$. Uniformly for integers $`0\le k\le\delta n`$,

```math
D_*=\Theta_{p,\delta}\!\left(
 \sqrt{\frac{n}{k+1}}\,[\log(k+2)]^{3/2}\right).
```

In particular, allowing $`\lfloor\sqrt n\rfloor`$ mistakes at 95% confidence costs order $`n^{1/4}(\log n)^{3/2}`$ levels. The one-sign error floor alone misses the entire logarithmic factor. With only $`\lfloor\log n\rfloor`$ mistakes the logarithm in that factor becomes $`\log\log n`$.

The [earlier stream comparison](https://github.com/GoGoKo699/Quantum-Off-the-Wall/blob/fcc1dec3ff8c739f31b475b91b28b656138ff966/science/stream-distortion.md) gave the bounded-error-count and fixed-fraction endpoints, and posed the square-root question. The [whole-word reliability law](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/54807b6bb264d87707c65d8783f15dda3bcf00a4/science/reliability.md) compares the probability of zero mistakes to an optimized simultaneous receiver. Here the target is an absolute pass probability. The result above resolves how the charge requirement changes between those endpoints.

The same bounds hold when one receiver must meet the target for every fixed input word. The receiver can privately flip each sign with a fair independent charge-diagonal operation, keep its internal decisions unchanged and undo the flip on each reported answer. The error law then equals that of the uniform source. Conversely a guarantee on every word holds under the uniform distribution.

## Lower bound from the entire error record

Set $`K=k+1`$. The main case is $`K\to\infty`$ with $`K/n`$ small. We first show that a constant probability of passing implies a useful state for the converse. This state need never be prepared by the receiver.

### Smooth selection preserves prefix bounds

Use the [idler construction and charge labels](ceiling.md) for all $`n`$ slots. Let $`|\Psi\rangle`$ purify the final state with all reported signs $`g_i`$ and the discarded charges $`d_i`$ recorded. On the idlers let $`Q_i=|1\rangle\langle1|_i`$ and use Pauli operators $`X_i,Y_i`$. We have two descriptions of this same state.

- The error count is measured by $`H=\sum_i h_i`$ with $`h_i=(1-g_i X_i)/2`$. Its probability on $`[0,k]`$ is at least $`p`$.
- Every computational basis path in the support satisfies $`|A_t|\le D-1`$ for every prefix, where $`A_t=\sum_{i\le t}(Q_i-d_i)`$.

A sharp projection onto success could move a basis string arbitrarily far in charge. Instead take $`m=\lfloor\sqrt{n/K}\rfloor`$ and apply a normalized Fejér kernel. For an eigenvalue $`h`$ put $`a=\arcsin\sqrt{h/n}`$ and define

```math
F(h)=\left(\frac{\sin(ma)}{m\sin a}\right)^2,\quad F(0)=1.
```

The squared modulus of the geometric sum $`m^{-1}\sum_{j=0}^{m-1}e^{2ija}`$ gives this expression. Pairing opposite frequencies shows that it is a polynomial of degree at most $`m-1`$ in $`\cos(2a)=1-2h/n`$. Also,

```math
\begin{aligned}
0\le F(h)&\le 1,\\
F(h)&\ge 4/\pi^2\quad(h\le k),\\
hF(h)^2&\le n/m^2 .
\end{aligned}
```

Indeed $`ma\le(\pi/2)m\sqrt{h/n}\le\pi/2`$ in the middle inequality. For the last use $`hF(h)\le n/m^2`$.

Normalize $`F(H)|\Psi\rangle`$ to a vector $`|\Phi\rangle`$. The squared norm before normalization is at least $`16p/\pi^4`$. Since $`m\ge\sqrt{n/K}/2`$,

```math
\langle H\rangle_\Phi\le C_p K,
\qquad C_p=\pi^4/(4p).
```

After expanding in Pauli flips, each term of the filter flips at most $`m-1`$ idlers in the number basis and leaves both classical records intact. Thus on the new support $`|A_t|\le D+m`$ **simultaneously for all prefixes**. This is the only change needed to the support argument. The next two steps use the filtered state. This operation belongs only to the proof. No receiver may discard a run based on the hidden errors.

### Why only the coarse time scales enter

Let $`N=4^{\lfloor\log_4 n\rfloor}`$ and $`J=\lfloor\log_4 K\rfloor`$. Use only the first $`J`$ levels of the four-way tree on the first $`N`$ slots. Each internal interval $`I`$ has four equal children. The unit vector $`v_I`$ equals $`\sqrt{2/|I|}`$ on child one, its negative on child three, and zero elsewhere. These rows are orthonormal since a coarser row is constant across the support of each finer row it contains.

Write $`U(v)=\sum_i v_i g_i Y_i`$. In the eigenbasis of $`g_i X_i`$, let $`a_i`$ take the error eigenstate to the correct eigenstate and kill the correct one. Choose phases so $`g_i Y_i=\mathrm{i}(a_i-a_i^\dagger)`$. The maps are controlled by the recorded $`g_i`$. Different sites commute and $`a_i^\dagger a_i=h_i`$. For real unit $`v`$ put $`a(v)=\sum_i v_i a_i`$. Then

```math
\left[a(v),a(v)^\dagger\right]=\sum_i v_i^2(1-2h_i)\le 1,
```

```math
\|U(v)\Phi\|^2\le 4\|a(v)\Phi\|^2+2.
```

For the second inequality use $`\|(a-a^\dagger)\Phi\|^2\le2\|a\Phi\|^2+2\|a^\dagger\Phi\|^2`$ with $`a=a(v)`$. Bessel's inequality applied to $`a_i|\Phi\rangle`$ bounds the sum of the annihilation terms by $`\langle H\rangle_\Phi`$. The additive two per row matters. Stopping after $`J`$ levels keeps the row count $`(4^J-1)/3`$ below $`K`$. Hence

```math
\sum_I\|U(v_I)\Phi\|^2\le (4C_p+2)K.
```

Extending all the way to individual slots would give an upper bound of order $`n`$ here, losing the dependence on the mistake allowance.

### A good contrast forces a large displacement

Write $`M_A=\max_{t\in A} A_t`$ for the maximum of the original prefix values over an interval $`A`$. Put

```math
\begin{aligned}
\Delta_I&=M_{I_2}-M_{I_4},\quad
\mu_I=\langle |\Delta_I|\rangle_\Phi,\\
B_I&=\sqrt{8/|I|}\,U(v_I),\quad
u_I=\|B_I\Phi\|.
\end{aligned}
```

Let $`\mathcal A_r`$ average over nodes at depth $`r`$. The [prefix maxima argument](ceiling.md) and the preceding sum yield

```math
\begin{aligned}
\sum_{r=0}^{J-1}\mathcal A_r\mu&\le8(D+m),\\
\sum_{r=0}^{J-1}\mathcal A_r u^2&\le\frac{8(4C_p+2)K}{N}.
\end{aligned}
```

The first inequality telescopes because $`|\Delta_I|`$ is bounded by the sum of all four child shortfalls from the parent maximum. For the second, each node at depth $`r`$ has size $`N/4^r`$.

Call a node good if the mean error on its third child is at most $`1/4`$. At each depth the third children are disjoint and together have size $`N/4`$. The mean of their error fractions is at most $`4C_pK/N`$. For $`K\le n/(128C_p)`$, at least half the nodes at every depth are good.

At a good node the [clipped commutator](ceiling.md) gives

```math
(1+16\mu_I)u_I\ge1/8.
```

The commutator of $`\Delta_I`$ with $`B_I`$, divided by $`\mathrm{i}`$, has expectation equal to the mean sign bias in the third child, at least $`1/2`$. A flip in the first child shifts both maxima equally. A flip in the third changes only the fourth maximum. Clipping at $`R=\max(1,\lceil16\mu_I\rceil)`$ loses at most $`\sqrt{\mu_I/R}\le1/4`$ in the commutator expectation. The omitted part has increments of magnitude at most one, supported where $`|\Delta_I|\ge R`$. The retained commutator has magnitude at most $`2Ru_I`$. The proof uses the child average and holds without a minimum bias at every individual slot.

Choose a level uniformly and then a node uniformly. Conditional on a good node the mean of $`u_I^2`$ is $`O_p(K/(JN))`$. Jensen's inequality for the inverse square root gives a conditional mean of $`1/u_I`$ at least a constant times $`\sqrt{JN/K}`$. Since good nodes have probability at least one half,

```math
J+128(D+m)\ge c_p J^{3/2}\sqrt{n/K}.
```

For large enough $`K`$, the terms $`J`$ and $`m\le\sqrt{n/K}`$ can be absorbed, proving the desired lower bound in this range.

### The two ends of the range

The [one-sign floor](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/54807b6bb264d87707c65d8783f15dda3bcf00a4/science/approximate-width.md) is $`q_D=\sin^2(\pi/(2D+2))`$. In fact, if $`r_j`$ is the square root of the total population at charge $`j`$, positivity bounds the adjacent coherence by $`r_j r_{j+1}`$ in trace norm, even with neutral multiplicities. This follows by purifying and taking the partial trace of the outer product of the two charge components. Summing adjacent coherences bounds the sign bias by $`\sum_j r_j r_{j+1}\le\cos(\pi/(D+1))`$ by the top eigenvalue of the path adjacency matrix divided by two.

Even conditional on all earlier errors and reports the next sign is fresh, so the number of errors stochastically dominates a binomial count with parameters $`n,q_D`$. Generate successive error indicators by comparing independent uniform draws to their conditional error probabilities. Testing those same draws against $`q_D`$ can only decrease the count. If $`nq_D`$ is at least $`2K`$, Chebyshev's inequality bounds the pass probability by $`4/(nq_D)`$. Since $`q_D\ge1/(D+1)^2`$, a fixed positive pass probability forces $`D=\Omega_p(\sqrt{n/K})`$. This covers all $`K`$ below the fixed threshold in the previous argument.

For $`K\gt n/(128C_p)`$, $`n/K`$ stays bounded. We recall the [fixed-fraction argument](https://github.com/GoGoKo699/Quantum-Off-the-Wall/blob/fcc1dec3ff8c739f31b475b91b28b656138ff966/science/stream-distortion.md) to see why concentrating the errors on bad runs cannot avoid the charge cost.

Put $`b=1-2\delta`$. Let $`N_D`$ be the [marginal lifetime](model.md) at bias $`b/4`$, and $`M=\max(1,\lceil4N_D/b\rceil)`$. If $`n\ge M`$, partition the stream into blocks of lengths $`\ell`$ between $`M`$ and $`2M-1`$. At each block boundary, condition on the past. Include earlier true signs only in the analysis. Covariance ensures that the conditioned stored state is an admissible new token. Future signs remain independent. At most $`N_D`$ positions in this block have conditional marginal bias at least $`b/4`$. Otherwise fix this set of accurate positions at the boundary, use them for real inputs and simulate all other positions with fresh maximally mixed qubits. This reproduces their marginal scores since the receiver gets no correctness feedback. It contradicts the definition of $`N_D`$.

The sum of true signs times guesses in each block lies in $`[-\ell,\ell]`$ and has conditional mean at most $`N_D+b\ell/4\le b\ell/2`$. Passing requires a total score of at least $`bn`$. The conditional Hoeffding bound and $`\sum\ell^2\le2Mn`$ give pass probability at most $`\exp(-b^2n/(16M))`$. Thus $`n=O_{p,\delta}(M)`$ in both cases. The [general ceiling](ceiling.md) now gives $`D=\Omega_{p,\delta}((\log n)^{3/2})`$ as required.

## Upper bound with one counter leaf per block

The [counter receiver](counters.md) would give a factor $`(\log n)^{3/2}`$ if it opened a new leaf at every sign. Instead, split the inputs into $`K`$ consecutive blocks whose lengths differ by at most one. Write $`h=\lceil n/K\rceil`$ and $`L=1+\lceil\log_2 K\rceil`$. Put the blocks in the first $`K`$ leaves of a complete tree with $`L`$ levels. Stop immediately after the last block.

Set $`\varepsilon=(1-p)K/(2n)`$. Use the original sine token of width $`B`$ and neutral packets of half-width $`W`$ with

```math
B=\left\lceil\frac{\pi}{\sqrt{2\varepsilon}}\right\rceil,
\quad W=\left\lceil\pi\sqrt{\frac L{8\varepsilon}}\right\rceil.
```

1. Each input still increments the $`L`$ live counters coherently and receives an immediate answer. Each leaf counter stays open for its whole block. Use modulus $`R=\max(h+2W+1,6W+1)`$. The leaf reading lies in $`[-W,h+W]`$. Parent readings unwrap using the same difference of three packet offsets as before.
2. At every completed block use the usual sum of the maximal completed node readings as the prefix estimate. Within an unfinished block add $`\lfloor r/2\rfloor`$ to that sum after $`r`$ arrivals in the block. On closure replace this provisional estimate by the decoded readings. At each slot transfer the change of the estimate, with the original sector sign instrument. Its magnitude is bounded by $`h+2LW+1`$. During a block the provisional estimate changes by zero or one. At closure the actual block count and the old provisional count both lie between zero and $`h`$. The change in the sum of packet offsets has magnitude at most $`2LW`$.
3. For analysis first give the ladder enough room for every possible number path. The original [overlap calculation](counters.md) gives each answer a bias of $`\cos(\pi/(B+1))\cos^L(\pi/(2W+2))`$. Even within a block, conditioning on previous numbers and closed readings translates each open packet and the token without changing their adjacent overlaps. Whenever two alternatives interfere they give identical completed readings and therefore the same transfer. Consequently $`\mathbb E H\le n\varepsilon`$ and $`\Pr(H\ge K)\le(1-p)/2`$ by Markov's inequality.
4. Limit the physical ladder to $`D=B+2(LW+u+1)`$ with the token centered. Set $`\eta=(1-p)^2/16`$ and choose guard width

```math
u=\left\lceil\sqrt{(h/2)\ln(2K/\eta)}\right\rceil .
```

On an invalid sector give a fair answer and continue guessing fairly, as in the original instrument. The cap holds on every branch.

### Charge overflow and coherent interference

In the Bell-idler description, the computational number strings have equal squared weights. Call a string safe if the absolute deviation of its running number sum from $`r/2`$ within each block stays at most $`u`$. The maximal Hoeffding bound in one block is $`2\exp(-2u^2/h)`$, obtained by stopping the exponential supermartingale for centered fair bits at the first crossing, with both signs included. A union bound leaves unsafe mass at most $`\eta`$.

On a safe string the displacement from the initial charge has magnitude at most $`LW+u+1`$. Completed intervals contribute at most $`LW`$ from their offsets, and the unfinished block contributes at most $`u+1`$ after rounding. Thus every charge in the initial packet stays on the physical ladder throughout. Embed that ladder in the larger comparison ladder and use the same dilations for all valid columns. In a common output space the two purified final vectors agree after projection onto the safe **idler number strings**. In particular the construction uses the same discarded charges and completed readings on those strings. Each complementary projection has norm at most $`\sqrt\eta`$ because the receiver never changes the idlers. By the triangle inequality the vector difference has norm at most $`2\sqrt\eta`$, which bounds the pure-state trace distance and hence the change of pass probability. This step respects interference between number strings when signs are read. A classical union bound on observed sign errors would not justify the comparison.

The physical failure probability is at most $`(1-p)/2+2\sqrt\eta=1-p`$. The charge allowance has the claimed order, since $`LW=O_p(\sqrt{n/K}\,L^{3/2})`$ and $`u=O_p(\sqrt{(n/K)L})`$.

## Resources and checks

The construction uses one aligned token, at most $`L\lceil\log_2 R\rceil`$ neutral counter qubits, $`O(L\log(n+W+2))`$ classical bits and fewer than $`4K`$ packet preparations. Each slot uses $`L`$ controlled increments, up to $`L`$ readings, integer arithmetic, one sign instrument and a fresh charge eigenstate of charge $`h+2LW+1`$ with twice that range available. The [original implementation](counters.md) gives the sector dilation and packet preparation. Timing, synthesis precision and noise remain unpriced. The theorem treats fixed pass probability and does not optimize the neutral memory size. With only [one state per charge](ladder-errors.md), the minimum instead has order $`\sqrt n/(k+1)^{1/4}`$.

The [finite checks](../verification/check_mistake_budget.py) test the low-degree filter, the norm budget and an eight-slot receiver. With two four-slot leaves, $`W=1`$, $`B=3`$ and nine charge levels, the chance of at most one mistake is about 0.40491. The all-correct probability is about 0.22202, compared with 0.04401 from multiplying the marginals. Removing one guard level on each side causes overflow with probability $`1/128`$. These checks show both the effect of correlations and the need to control overflow.
