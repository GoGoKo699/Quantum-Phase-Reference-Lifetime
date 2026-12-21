# Why neutral memory still has a finite lifetime

Suppose the receiver in the [model](model.md) gets each sign right with probability at least $`1-\varepsilon`$ in the marginal sense. Write $`b=1-2\varepsilon`$, with $`0\lt b\lt 1`$ fixed. Even if the multiplicity of every charge can grow arbitrarily with the horizon, the number of uses satisfies

```math
\log n=O_b(D^{2/3}).
```

The [counters](counters.md) attain this order. The proof below puts no bound on the number or size of those counters.

The idea is to look at the net charge change after **every prefix** of the stream. A single maximum of this change can hide many fluctuations. Comparing the maxima of two subintervals, then repeating the comparison on finer intervals, exposes them. Accurate sign guesses force these differences to be large in aggregate. The finite charge range limits the same aggregate from above.

## 1. Keep two complementary descriptions of each input

Take the first $`N=4^L`$ uses, where $`L=\lfloor\log_4 n\rfloor`$. We can end the experiment there because the guesses are irrevocable. Assume $`L\ge 1`$, since shorter experiments need no bound. If necessary, discard the last memory and output a fixed charge-zero state so the final cut also obeys the charge cap.

By covariance set the common phase to zero. For the proof, prepare each signal with an outside qubit called its idler in the state

```math
\frac{|00\rangle+|11\rangle}{\sqrt{2}}.
```

Only the signal enters the receiver. Measuring Pauli $`X_i`$ on idler $`i`$ prepares the fair sign $`s_i`$ on the signal. We may defer all these measurements until the end because the receiver never touches the idlers. With the reported signs $`g_i`$ stored as diagonal observables, the guarantee becomes

```math
\langle g_i X_i\rangle
=2\Pr(g_i=s_i)-1\ge b.
```

We shall also use the idler number $`Q_i=|1\rangle\langle 1|_i`$. It records the input number in the computational basis. We never need to measure both number and sign on the same qubit.

At each slot refine the instrument into Kraus operators of definite net discarded charge $`d_i`$. In fact, the Choi matrix of each covariant outcome commutes with output charge minus transposed input charge. Factoring each positive block gives the refinement. A Kraus operator with label $`d_i`$ maps total input charge $`a`$ to output charge $`a-d_i`$. The label includes any definite charge supplied by fresh ancillas and can be negative.

Keep a copy of each label outside the receiver, leaving its feedback policy unchanged. Summing the refinement recovers the original map even on inputs entangled with idlers. The labels lie between $`1-D`$ and $`D`$. For continuous outcomes with fixed input and output spaces the same block split applies to the Choi matrix measure, since each measurable outcome set gives a covariant map. If the receiver selects its memory according to the classical record, group the outcomes by their finite charge multiplicities first. There are only countably many such profiles. Only the finite strings of labels and signs need to be kept after averaging all other records.

On the final idlers and these records define the commuting observables

```math
A_t=\sum_{i=1}^t(Q_i-d_i).
```

In every computational basis string of nonzero probability, setting the idler numbers to $`q_i`$ fixes the corresponding signal numbers. Along that string an initial memory charge $`j`$ becomes $`j+A_t`$ at cut $`t`$. For a nonzero amplitude there must be an initial charge for which all the intervening charges fit. This remains necessary for coherent initial states and arbitrary multiplicities, since a path with a missing charge sector has zero amplitude. Hence on the state, simultaneously for all cuts,

```math
-(D-1)\le A_t\le D-1.
```

This support statement uses only the charge cap and covariance. The rest of the proof uses the idlers, the classical records and the sign biases.

## 2. Compare maxima at several time scales

Use a tree whose root is the full interval of $`N`$ slots. Split every nonsingleton interval $`I`$ into four consecutive children $`I_1,\ldots,I_4`$ of size $`m`$. For any interval $`J`$, let $`M_J`$ be the maximum of the $`A_t`$ for $`t\in J`$, evaluated on each common eigenvector. These are maxima of the **original** prefix sums, with no restart at the left endpoint.

For an internal node put

```math
\begin{aligned}
\Delta_I &= M_{I_2}-M_{I_4},\\
\mu_I &= \langle |\Delta_I|\rangle.
\end{aligned}
```

Since $`M_I`$ is the largest child maximum, the sum of the four shortfalls from it dominates the absolute difference of any two children. Thus

```math
\mu_I \le 4\langle M_I\rangle
-\sum_{k=1}^4\langle M_{I_k}\rangle.
```

Let $`\mathcal A_r f`$ denote the uniform average of node values $`f_I`$ at depth $`r`$, starting with the root at zero. Average this inequality at each depth, then sum. All intermediate maxima cancel, leaving four times the difference between the expected root maximum and the mean expected leaf value. Both lie in the allowed range, so

```math
\sum_{r=0}^{L-1}\mathcal A_r \mu
\le 8(D-1).
```

## 3. Turn sign accuracy into a lower bound on a gap

Write $`U_i=g_i Y_i`$, using the Pauli $`Y`$ on the idler. For a node define

```math
B_I=\frac{1}{m}\left(
\sum_{i\in I_1} U_i-
\sum_{i\in I_3} U_i\right).
```

Here is why four children are useful. A number flip in the first child shifts every prefix in both comparison intervals by the same amount. It leaves $`\Delta_I`$ unchanged. A flip in the third child shifts every prefix in the fourth child and none in the second. In this case $`\Delta_I`$ equals a term independent of $`Q_i`$ minus $`Q_i`$. The difference of the two sums in $`B_I`$ therefore singles out one group in the commutator while giving the coefficients zero total sum. The latter property will make different scales orthogonal.

Using $`[Q_i,Y_i]=\mathrm{i} X_i`$ and writing $`\Delta=\Delta_I`$, we obtain

```math
\frac{\langle [\Delta,B_I]\rangle}
{\mathrm{i}}
=\frac{1}{m}\sum_{i\in I_3}
\langle g_i X_i\rangle\ge b.
```

A norm bound using only the largest possible gap would lose the bound on the sum of the mean gaps. Instead clip $`\Delta`$ to the interval $`[-R,R]`$, obtaining $`F`$, where

```math
R=R_I=\max\left\{1,
\left\lceil\frac{4\mu_I}{b^2}\right\rceil
\right\}.
```

To check the clipping error, let $`H=\Delta-F`$. A flip from the third child changes the integer gap by one, so the change of $`H`$ is at most one in magnitude and is zero whenever the starting gap has magnitude less than $`R`$. A flip from the first child leaves $`H`$ unchanged. These statements hold on the full basis, even for flips that leave the support of the state.

Let $`|\Psi\rangle`$ purify the final state. Each $`U_i`$ permutes the basis up to phases. Consequently, for $`i\in I_3`$,

```math
\begin{aligned}
\|[H,U_i]|\Psi\rangle\|^2
&\le \Pr(|\Delta|\ge R)\\
&\le \mu_I/R\le b^2/4.
\end{aligned}
```

The first inequality follows by summing the squared changes of $`H`$ weighted by the basis probabilities. Averaging the commutators over the third child costs at most $`b/2`$ in expectation by Cauchy–Schwarz. Hence $`|\langle [F,B_I]\rangle|\ge b/2`$. Define $`u_I=\|B_I|\Psi\rangle\|`$. Since $`\|F\|\le R`$, the two terms of the commutator have combined magnitude at most $`2R u_I`$. We have shown

```math
R_I u_I\ge b/4.
```

## 4. Sum the cost across scales

The vector on the slots with entries $`+1`$ on the first child, $`-1`$ on the third and zero elsewhere has Euclidean norm $`\sqrt{2m}`$. Normalize one such vector for every internal node. These vectors are orthonormal. Nodes with disjoint intervals have disjoint supports. For nested nodes the coarser vector is constant across the finer interval and the finer vector sums to zero.

Apply Bessel's inequality to the list of Hilbert-space vectors $`U_i|\Psi\rangle`$, or equivalently to each coordinate of that list in an orthonormal basis. The coefficient at node $`I`$ is $`\sqrt{m/2}\, B_I|\Psi\rangle`$. Each input vector has norm one, so

```math
\sum_{I\ \mathrm{internal}}
\frac{|I|}{8} u_I^2\le N.
```

There are $`4^r`$ intervals of length $`N/4^r`$ at depth $`r`$. Dividing by $`N/8`$ gives

```math
\sum_{r=0}^{L-1}\mathcal A_r u^2\le 8.
```

Choose a depth uniformly among the $`L`$ internal depths and a node uniformly at that depth. By the last inequality the mean squared $`u_I`$ is at most $`8/L`$. Apply Jensen's inequality to $`x\mapsto x^{-1/2}`$ and use the node bound from Section 3. The mean $`R_I`$ is at least $`(b/4)\sqrt{L/8}`$. But $`R_I\le 1+4\mu_I/b^2`$, so summing over depths and using Section 2 gives

```math
\frac{bL^{3/2}}{4\sqrt{8}}
\le L+\frac{32(D-1)}{b^2}.
```

At fixed positive bias the left side grows faster than the linear term. Thus $`L=O_b(D^{2/3})`$, which proves the claimed ceiling since $`n\lt 4^{L+1}`$.

The three-halves power comes from multiplying the number of scales by the square-root cost per scale, averaged over the tree. This cost survives unrestricted neutral storage because that storage changes neither the prefix charge bound nor the idler commutators. For the stronger restriction to a single state at each charge, see the [ladder proof](ladder.md). The [related work](../references/RELATED_WORK.md) discusses the connection to continual counting.
