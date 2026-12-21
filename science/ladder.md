# A single ladder lasts a quartic number of uses

In the [receiver model](model.md), suppose each charge from zero to $`D-1`$ has just one basis state. The receiver may keep arbitrary classical records. For any fixed error $`0\lt\varepsilon\lt1/2`$, the longest stream with error at most $`\varepsilon`$ at **each** position has length $`\Theta_\varepsilon(D^4)`$.

Two effects determine this lifetime. A receiver can restore the population profile after each readout while leaking very little information about adjacent charges. In the other direction, the receiver must eventually dispose of the incoming charge fluctuations. Accurate sign measurements keep part of those fluctuations hidden. Recovering enough information to stay on the ladder costs coherence, even with feedback.

## What a sign measurement can see

By covariance set the common phase to zero. Let $`h`$ be the classical history before a slot, and let $`\rho^h`$ include the probability of that history. These states average over the unrevealed earlier signs. Define the total adjacent coherence

```math
C=\sum_h\sum_{j=0}^{D-2}
|\rho^h_{j,j+1}| .
```

Positivity bounds each entry by the geometric mean of the corresponding populations. Summing their arithmetic means gives $`C\le1`$.

For the proof, refine a slot into Kraus labels $`k`$ including the guess $`g_k\in\{+1,-1\}`$ and the net discarded charge $`d_k`$. Covariance makes the Choi matrix of each outcome block diagonal in charge difference. Factoring each positive block gives operators of the form

```math
K_k|j,q\rangle =
u_k(j,q)|j+q-d_k\rangle .
```

Here $`q\in\{0,1\}`$ is the incoming number, and the dependence on time and history is implicit. A forbidden output has zero amplitude. The one-dimensional charge sectors make $`u_k`$ a scalar. Write $`p_k(j,q)=|u_k(j,q)|^2`$, so $`\sum_k p_k(j,q)=1`$.

Refinement is for accounting. A controller sees only its actual records. Keep copies of all classical outcomes in the analysis even if the controller forgets them. For continuous records the sums denote integrals. At each history one may use the trace measure of the positive Choi matrix measure as a common dominating measure, then take the columns of the positive square root in each charge block of its density. This gives the same formulas with outcome densities and finitely many extra Kraus indices. The number of slots in every calculation is finite.

Let $`s_t`$ be the true sign, $`g_t`$ the announced sign and $`b_t=\mathbb E[s_t g_t]`$ the bias. The requirement is $`b_t\ge b=1-2\varepsilon`$. Weighting the signal state by its sign and averaging gives $`X/2`$, where $`X`$ exchanges the two number states. Only columns with the same total input charge interfere. Thus

```math
\begin{aligned}
w_{hj}&=\sum_k g_k u_k(j,1)
\overline{u_k(j+1,0)},\\
b_t&=\mathrm{Re}\sum_{h,j}
\rho^h_{j,j+1} w_{hj}.
\end{aligned}
```

Cauchy–Schwarz gives $`|w_{hj}|\le1`$, hence $`b_t\le C`$. This bound uses the state just before the answer.

## A receiver that restores the populations

For $`D\ge2`$ set

```math
\begin{aligned}
\alpha&=\frac{\pi}{D+1},\qquad Z=\frac{3(D+1)}{8},\\
A_j&=\sin^2((j+1)\alpha),\\
p_j&=A_j^2/Z .
\end{aligned}
```

The endpoints are $`A_{-1}=A_D=0`$. Start with amplitudes $`\sqrt{p_j}`$ on the ladder. In each total-charge sector $`m=0,\ldots,D`$ choose the unit vector

```math
v_m=\frac{(A_m,A_{m-1})}
{\sqrt{A_m^2+A_{m-1}^2}}.
```

Its components correspond to discarding $`d=0,1`$ units of charge. Use the same instrument at every step, with $`m=j+q`$ and

```math
K_{g,d}|j,q\rangle =
\frac{g^q v_{m,d}}{\sqrt{2}}
|m-d\rangle .
```

Zero terms are omitted. At the bottom only $`d=0`$ is possible and at the top only $`d=1`$ is possible. Thus the ladder never overflows. The two signs cancel cross terms between columns with different $`q`$. Columns with equal $`q`$ and different $`j`$ have orthogonal outputs for a fixed $`d`$. The unit vector normalization proves trace preservation. Report $`g`$ and ignore $`d`$. The choice of $`v_m`$ changes the state left for the next readout while keeping $`w_{hj}=1`$.

To propagate the averaged state, replace the fresh signal by the equal mixture of its number states. Sector $`m`$ receives population $`(p_m+p_{m-1})/2`$, using zero outside the ladder. Its two outputs get $`p_m/2`$ and $`p_{m-1}/2`$. Each level therefore recovers its original population. The adjacent entries $`e_j=\rho_{j,j+1}`$ remain real and nonnegative, since in each number branch the factors $`g^q`$ cancel and the remaining amplitudes are nonnegative. Consequently

```math
b_t=\sum_j e_j,\qquad
0\le e_j\le A_j A_{j+1}/Z.
```

For the initial bias, sum over one period of $`D+1`$ samples, including the zero endpoint. Expanding $`\sin^2 x=(1-\cos 2x)/2`$ eliminates the nonconstant harmonics in both sums. This gives $`\sum_j A_j^2=Z`$ and

```math
\begin{aligned}
\sum_j A_j A_{j+1}
&=\frac{D+1}{8}(2+\cos 2\alpha),\\
b_1&=1-\tfrac{2}{3}\sin^2\alpha .
\end{aligned}
```

### How much coherence is lost per use?

The contribution from input edge $`j,j+1`$ and number $`q`$ to the sum of output edges is $`e_j(v_{j+q}\cdot v_{j+q+1})/2`$. Denote $`v_m\cdot v_{m+1}`$ by $`\lambda_m`$. Grouping the loss by $`m=j+q`$ gives

```math
\begin{aligned}
b_t-b_{t+1}
&\le\frac{1}{2Z}\sum_{m=0}^{D-1}
L_m,\\
L_m&=A_m(A_{m-1}+A_{m+1})\\
&\quad\times(1-\lambda_m).
\end{aligned}
```

For one term let $`x=A_m`$, $`y=A_{m-1}`$, $`z=A_{m+1}`$ and $`a=\sin^2\alpha`$. Set $`R=\sqrt{(x^2+y^2)(x^2+z^2)}`$. The dot product and determinant of $`(x,y)`$ and $`(z,x)`$ give

```math
\begin{aligned}
R\lambda_m&=x(y+z),\\
R^2(1-\lambda_m^2)&=(x^2-yz)^2,\\
L_m&=\frac{\lambda_m}{1+\lambda_m}
\frac{(x^2-yz)^2}{R}.
\end{aligned}
```

The sine product identity gives $`yz=(x-a)^2`$. Hence $`0\le x^2-yz\le 2ax`$, since $`x\ge a`$. Using $`R\ge x^2`$ and $`0\le\lambda_m\le1`$ proves $`L_m\le2a^2`$ even at the two ends. The loss per use is at most $`Da^2/Z\le8a^2/3`$. In particular

```math
\Pr(g_t\ne s_t)
\le\frac{a}{3}+\frac{4}{3}(t-1)a^2.
```

The initial error is of order $`D^{-2}`$. The increase per use is at most of order $`D^{-4}`$. For fixed $`\varepsilon`$, take $`D`$ large enough to make the initial error at most $`\varepsilon/2`$. Then every position through $`1+\lfloor3\varepsilon/(8a^2)\rfloor`$ meets the target.

## Why feedback cannot improve the power

Take a block of $`T`$ uses. The incoming numbers fluctuate by order $`\sqrt{T}`$. Once this exceeds the ladder width, most of the net fluctuation must leave in the discarded charge. The key question is how well these discarded charges can track input numbers that a good sign measurement must leave ambiguous.

We use two mathematical paths that start one rung apart. If their records become distinguishable, the corresponding adjacent coherence decays. If they barely separate, the record cannot explain the number fluctuations. The next four steps quantify this conflict.

### 1. Track two paths from every edge

Write $`C`$ for the coherence at the start of the block and $`C_{\mathrm{end}}`$ for its value after the block. Set $`S=C-C_{\mathrm{end}}`$. At each starting pair $`(h,j)`$ place the weight $`|\rho^h_{j,j+1}|`$ on each of two paths. The lower path starts at $`j`$ and the upper at $`j+1`$. Their common record space includes this starting pair and all subsequent $`(q_t,k_t)`$ within the block.

Each path draws a fresh fair number $`q_t`$, draws $`k_t`$ with the corresponding probabilities $`p_k`$, and moves from charge $`J`$ to $`J+q_t-d_{k_t}`$. The hidden numbers here describe evolution averaged over the true signs. The receiver never learns them from this representation. The two path laws each have mass $`C`$. On a common record their charges remain one apart.

For example, an edge with input indices $`J,J+1`$ contributes on $`(q,k)`$ to the edge starting at $`J+q-d_k`$. Its multiplier is

```math
\tfrac{1}{2}u_k(J,q)\overline{u_k(J+1,q)}.
```

At any prefix, write $`l,u`$ for the densities of the lower and upper laws. Their affinity is $`\int\sqrt{lu}`$. In the averaged quantum evolution, a given starting edge contributes an adjacent entry along each common path. The absolute value of this contribution is exactly $`\sqrt{lu}`$ for that path, because both indices undergo the same number input and Kraus label. Different paths can merge. The triangle inequality bounds each absolute edge entry by the sum of the absolute contributions reaching it. The affinity can only decrease as the prefix grows, by Cauchy–Schwarz on each conditional continuation. Thus at every prefix

```math
\begin{aligned}
C_{\mathrm{end}}&\le\int\sqrt{lu}\le C,\\
\int(\sqrt{l}-\sqrt{u})^2&\le2S.
\end{aligned}
```

In particular $`S\ge0`$. With positive required bias, $`C\ge b\gt0`$.

### 2. A good answer leaves number uncertainty

Fix a slot $`t`$ in the block. In this step $`l,u`$ are densities just before the slot. For the lower charge $`J`$ and a possible current label $`k`$, abbreviate

```math
\begin{aligned}
a&=p_k(J,0),&c&=p_k(J,1),\\
a'&=p_k(J+1,0).
\end{aligned}
```

Only products with the corresponding path density matter. Give any unavailable conditional law on a zero-density prefix a dummy normalized value. Integrals below include the current label $`k`$ whenever it occurs.

The sign interference formula and the edge bound from step 1 imply $`b\le\int\sqrt{lc}\sqrt{ua'}`$. After including $`q_t=0`$ and $`k`$ in the prefix, its two densities are $`la/2`$ and $`ua'/2`$. The preceding squared-distance bound gives

```math
\int(\sqrt{la}-\sqrt{ua'})^2\le4S .
```

Since $`\int lc=C`$, another application of Cauchy–Schwarz yields

```math
\int l\sqrt{ac}\ge b-2\sqrt{CS}.
```

Write $`\mathbb E_l`$ for integration against the **unnormalized** lower path law. Conditional probabilities use its normalization. Let $`\mathcal F_{t-1}`$ contain the entire starting pair and the earlier number and label record. Subtract the posterior mean from the incoming bit,

```math
z_t=q_t-\frac{c}{a+c}.
```

The fraction is the conditional mean given $`\mathcal F_{t-1}`$ and $`k_t`$. Terms with zero denominator have zero weight. The residuals have mean zero given the past, and therefore are pairwise orthogonal. With $`[x]_+=\max(x,0)`$,

```math
\begin{aligned}
\gamma&=\frac{l ac}{2(a+c)},\\
\mathbb E_l z_t^2&=\int\gamma\\
&\ge\frac{[b-2\sqrt{CS}]_+^2}{4C}.
\end{aligned}
```

Indeed the variance identity follows by conditioning on the label. The inequality follows by writing $`l\sqrt{ac}=\sqrt{\gamma}\sqrt{2l(a+c)}`$ and integrating.

### 3. Future records cannot recover too much

Let the centered net discarded charge over the entire block be

```math
F=\sum_{t=1}^T d_{k_t}-T/2 .
```

For a fixed past and current $`k`$, let $`P_0,P_1`$ be the lower path's future record laws for $`q_t=0,1`$. They include all future hidden numbers. In comparing these continuations, $`F`$ is the same function of the future record. At the current step the label already fixes the discarded charge.

**The role of a single state per charge.** At the same current label, the lower path with number one reaches exactly the charge of the upper path with number zero. Their visible histories agree. With one state at that charge their future record laws coincide. This is why the comparison between adjacent charges controls what the receiver can later learn about the number bit. A neutral quantum register could retain a different state in each case. If the number-one lower path has zero weight, define its unused future law to be the number-zero upper continuation when available.

Let $`r=\int\sqrt{P_0 P_1}`$ denote the conditional affinity, identifying laws with their densities. Put $`\eta=la/2`$, $`\xi=ua'/2`$ and $`\delta=lc/2`$. Then

```math
\begin{aligned}
\gamma&=\frac{\eta\delta}{\eta+\delta}
\le\min(\eta,\delta),\\
\gamma(1-r)&\le\eta+\xi-2\sqrt{\eta\xi}\,r .
\end{aligned}
```

For the second inequality, subtract $`\eta(1-r)`$ from the right side. The remainder is $`(\sqrt{\xi}-r\sqrt{\eta})^2+\eta r(1-r)\ge0`$.

For fixed past and label, the right side equals the integral of $`(\sqrt{\eta P_0}-\sqrt{\xi P_1})^2`$ over future records. This compares the two paths at number zero by the single-state argument above. Integrated over the past and label, it gives the contribution with $`q_t=0`$ in the full path squared distance. If $`\xi=0`$, it equals $`\eta`$ regardless of the choice of upper continuation. When the lower number-one alternative has zero mass and the upper number-zero path exists, use that upper continuation as the dummy law for the former. If either lower alternative is impossible, $`\gamma=0`$ and the bound is automatic. Thus all boundary and zero-probability cases give

```math
\int\gamma(1-r)\le2S .
```

Conditioning on the past and current label gives

```math
\mathbb E_l[Fz_t]=
\int\gamma(\mathbb E_{P_1}F-\mathbb E_{P_0}F).
```

Factor the density difference as the product of the difference and sum of the square roots. In Cauchy–Schwarz the squared first factor integrates with weight $`\gamma`$ to at most $`4S`$. The squared second factor, including $`F^2`$, integrates to at most $`2\mathbb E_l F^2`$ because $`\gamma\le\min(\eta,\delta)`$ and the squared sum is at most $`2(P_0+P_1)`$. Hence

```math
|\mathbb E_l[Fz_t]|\le
\sqrt{8S\,\mathbb E_l F^2}.
```

### 4. Charge balance forces the loss

Write $`J_0,J_T`$ for the initial and final lower charges. By conservation,

```math
F=\sum_{t=1}^T(q_t-1/2)+J_0-J_T .
```

The independent fair inputs and the charge bound give $`\mathbb E_l F^2\le C(T/2+2D^2)`$. Put $`Z_T=\sum_t z_t`$ and $`V=\sum_t\mathbb E_l z_t^2=\mathbb E_l Z_T^2`$. The residual $`z_t`$ is orthogonal to earlier bits by conditioning and to later bits by independence. Also $`\mathbb E_l[q_t z_t]=\mathbb E_l z_t^2`$ by its definition. The starting charge is in the initial record, so it contributes zero. Centering $`J_T`$ at the midpoint of the ladder now gives

```math
\mathbb E_l[FZ_T]\ge
V-\frac{D-1}{2}\sqrt{CV}.
```

Choose $`T=\lceil16D^2/b^2\rceil`$. If $`S\le b^2/16`$, step 2 gives $`V\ge Tb^2/(16C)\ge CD^2`$. The last lower bound on the correlation is then at least $`V/2`$. Step 3 and $`\mathbb E_l F^2\le T`$ give

```math
\frac{Tb^2}{32}
\le\frac{V}{2}
\le T\sqrt{8ST}.
```

Thus every such block costs $`S\ge b^4/(8192T)`$, which also holds immediately when $`S\gt b^2/16`$.

Count full blocks among the first $`n-1`$ uses. Initial coherence is at most one, and the last answer still requires at least $`b`$ before its slot. Monotonicity across any leftover slots and summation of the block costs imply

```math
n\le T\left(1+\frac{8192(1-b)T}{b^4}\right).
```

This proves the quartic upper bound at fixed bias, with no stationarity assumption. The [neutral counter receiver](counters.md) exploits exactly the freedom excluded in step 3. Its [general lifetime bound](ceiling.md) uses a different argument.

See the [comparison with earlier work](../references/RELATED_WORK.md) for the origins of sector splitting, shaped populations and reference degradation.
