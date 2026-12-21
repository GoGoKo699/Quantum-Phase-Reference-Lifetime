# Neutral counters extend the lifetime

A sign measurement combines two ways of reaching the same total charge. The receiver would like to track the incoming charge so that the reference never runs off its ladder. Recording each incoming number exactly would reveal which of those two alternatives occurred and destroy the interference.

The solution is to keep a few **coherent, imprecise counts** on different time scales. When an interval ends, its reading replaces the readings of its two halves. Its uncertainty then comes from one fresh packet, however many signals it covers. A single signal touches only logarithmically many packets. The packet width grows like the square root of that number, keeping their combined loss of interference small. This section proves both a hard charge bound on every branch and an exact formula for the [marginal sign bias](model.md).

## The tree and the packets

For $`n`$ slots let $`L=1+\lceil\log_2 n\rceil`$. Use a complete binary tree on $`2^{L-1}`$ leaves in time order. Each node represents an interval, split into equal left and right halves until a single slot remains. Stop after slot $`n`$ and discard unfinished counters. No dummy inputs are needed.

Choose positive integers $`B,W`$. Reserve $`LW`$ unused levels on each side of a central packet of $`B`$ levels. It suffices to have

```math
D\ge B+2LW.
```

The supplied aligned token has amplitudes $`a_u e^{i\theta(LW+u)}`$ at charges $`LW+u`$, where $`0\le u\lt B`$ and

```math
a_u=\sqrt{\frac{2}{B+1}}
\sin\frac{(u+1)\pi}{B+1}.
```

Work in the common phase gauge $`\theta=0`$. All operations below respect the symmetry.

At the start of each interval $`v`$, prepare an independent neutral counter. All its basis states have charge zero. It stores an integer modulo $`R=6W+1`$. Its initial amplitude at residue $`\xi\bmod R`$ is

```math
c_\xi=\frac{1}{\sqrt{W+1}}
\cos\frac{\pi\xi}{2W+2},
\qquad |\xi|\le W.
```

Other residues have zero amplitude. The coordinate $`\xi_v`$ of a packet is a basis label **in superposition**. Measuring it at initialization would remove the overlap needed below. Each slot belongs to exactly $`L`$ intervals, including its leaf.

## One slot, in time order

1. Open the intervals that start now. Controlled by the incoming qubit's number $`q\in\{0,1\}`$, add $`q`$ modulo $`R`$ to every counter containing the current slot. Keep the qubit coherent.
2. Measure all counters ending now in their residue basis. Decode them from shortest interval to longest. Keep the updated classical readings needed for future merges.
3. Compute the change $`d`$ of the estimated prefix count, defined below. Interfere the two input alternatives at fixed total charge, move the ladder by $`q-d`$ on each alternative and report the sign $`g`$. The control for later slots ignores $`g`$.

### How to decode a residue

On a number-basis path let $`N_v`$ denote the sum of the incoming numbers in interval $`v`$. The measured residue is that of the integer $`y_v=N_v+\xi_v`$. For a leaf, this integer lies between $`-W`$ and $`W+1`$, so it is unique. At a parent, both children $`a,c`$ already have decoded readings. Subtract their sum from the parent's residue, modulo $`R`$. The true difference is

```math
y_v-y_a-y_c
=\xi_v-\xi_a-\xi_c.
```

It lies in $`[-3W,3W]`$, a full set of residue representatives. Add that signed representative to the child sum to recover $`y_v`$. Thus even an interval containing millions of signals needs only $`6W+1`$ quantum counter states.

The decoded readings form a stack. Append the new leaf and replace completed sibling pairs by the parent reading until no pair remains. This leaves the maximal tree intervals $`\mathcal C_t`$ partitioning the first $`t`$ slots. There are at most $`L`$ of them. Set $`F_0=0`$ and use

```math
F_t=\sum_{v\in\mathcal C_t}y_v,
\qquad d=F_t-F_{t-1}.
```

### Why the ladder always fits

Write $`Q_t`$ for the sum through time $`t`$ and $`E_t=F_t-Q_t`$. On each path,

```math
E_t=\sum_{v\in\mathcal C_t}\xi_v,
\qquad |E_t|\le LW.
```

Starting at charge $`j_0`$, the retained charge after the slot is

```math
j_t=j_0+Q_t-F_t=j_0-E_t.
```

The two margins keep this in $`0,\ldots,D-1`$. Also $`d=q+E_t-E_{t-1}`$, so $`|d|\le K`$ for $`K=1+2LW`$. These are support bounds on all basis paths of the circuit. They therefore hold on their superposition without observing the input numbers or invoking a typical trajectory.

### A charge-conserving implementation

The counter additions commute with charge and the residue measurements act on neutral registers. Given their readings, $`d`$ is fixed. Write $`m=j+q`$ for the total input charge of ladder and signal. For each guess $`g\in\{+1,-1\}`$ use the map

```math
|j,q\rangle\longmapsto
\frac{g^q}{\sqrt2}|m-d\rangle .
```

This expression leaves the remaining counters untouched. It acts on valid columns with $`|d|\le K`$ and $`0\le m-d\lt D`$. **Do not record** $`m`$. Different $`m`$ give orthogonal output charges. Within a sector the two columns are orthogonal after summing over $`g`$, since $`\sum_g g=0`$. Each column has squared norm one after that sum, even in a one-column sector. Thus these maps form a complete instrument on the valid subspace.

For a physical dilation, supply a fresh charge eigenstate of charge $`K`$. In each valid sector send its charge to $`K+d`$ and write the sign amplitudes into a neutral two-state register, then measure that register. The output total is $`(m-d)+(K+d)=m+K`$. This direct sum of isometries can be completed to unitaries within total-charge sectors by adding unused neutral dimensions. Flag any invalid subspace or undecodable leaf residue separately. On that branch discard the input, reset the ladder to charge zero and give a fair sign in this and every remaining slot. This completes the channel on arbitrary inputs. The support bound ensures that the flag never fires here. Negative $`d`$ consumes charge from the supply, which has no phase coherence.

## Four slots with a negative transfer

Take $`n=4`$, $`W=1`$, $`B=3`$, $`D=9`$. Consider the number path $`(1,0,1,1)`$. The leaf readings are $`(2,0,2,0)`$, the two half readings are $`0,2`$, and the root reading is $`4`$. All seven offsets lie in $`[-1,1]`$. Net shift is measured from the initial ladder charge.

| Slot | Stack | Estimate | Transfer | Net shift |
| --- | --- | ---: | ---: | ---: |
| 1 | 2 | 2 | 2 | −1 |
| 2 | 0 | 0 | −2 | +1 |
| 3 | 0, 2 | 2 | 2 | 0 |
| 4 | 4 | 4 | 2 | −1 |

At slot 2 the parent residue is zero. Subtracting the leaf sum gives residue 5 modulo 7, which decodes to $`-2`$. Replacing the two leaves by their parent lowers the prefix estimate even though the true count did not decrease. This is one path for checking charge bookkeeping. The sign accuracy comes from interference between paths.

## Exact bias of every guess

Fix the slot under test. Average the independent earlier signs. Each earlier qubit is then $`I/2`$, so for this calculation alone we can condition on its number. Also condition on earlier completed readings. For each such history of positive probability the state before adding the new number factors into

- the initial ladder packet translated by $`-E_{t-1}`$,
- one independent translated packet for each still-open interval, shifted by that interval's preceding number sum,
- fresh packets for intervals starting now.

To see the factorization, fix the earlier numbers one by one. Each addition is then a definite translation. Measuring a completed counter acts on a separate factor. With its reading fixed, the ladder shift is definite and the earlier sign amplitude $`g^q/\sqrt2`$ is a scalar. Induction proves the claim. This conditioning is a way to compute the unconditional score. The receiver needs no separate access to the earlier numbers.

For the incoming alternatives $`q=0,1`$, the two amplitudes interfere only when their final ladder charges and every counter label agree. Closed labels include the measured residues. One may keep orthogonal copies of these residues and sum over their values at the end. Equal labels give equal $`d`$, so agreement of the output charges requires the starting ladder index for $`q=0`$ to exceed the one for $`q=1`$ by one. Each counter similarly needs neighbouring initial residues. These conditions are sufficient as well. There is no additional record of $`q`$.

Consequently the cross term is a product of adjacent overlaps. For the ladder and for one counter they are, respectively,

```math
\begin{aligned}
\alpha&=\sum_u a_u a_{u+1}\\
   &=\cos\frac{\pi}{B+1},\\
\beta&=\sum_\xi c_\xi c_{\xi+1}\\
   &=\cos\frac{\pi}{2W+2}.
\end{aligned}
```

Both are normalized sine vectors on their supports. Multiplying the sine recurrence by each component and summing gives these identities with zero exterior amplitudes. The unused counter residues prevent any extra endpoint overlap on the cycle. Translations leave the overlaps unchanged.

The incoming amplitudes are $`1/\sqrt2,s/\sqrt2`$. Including the factor $`g^q/\sqrt2`$ from the instrument, the probability for each sign is

```math
\Pr(g\mid s)=\frac{1+gs\,\alpha \beta^L}{2}.
```

The expression is independent of the conditioned history, hence valid after averaging. The exact marginal bias is $`\alpha \beta^L`$ at every slot. It does not imply that the errors are independent.

## Choosing the sizes and counting resources

Use

```math
\begin{aligned}
 B&=\left\lceil\frac{\pi}{\sqrt{2\varepsilon}}\right\rceil,\\
 W&=\left\lceil\pi\sqrt{\frac{L}{8\varepsilon}}\right\rceil.
\end{aligned}
```

The bound $`1-\cos x\le x^2/2`$ gives $`1-\alpha\le\varepsilon`$ and $`L(1-\beta)\le\varepsilon`$. Thus the bias is at least $`b=1-2\varepsilon`$. At fixed error the sufficient number of levels is $`O_\varepsilon(L^{3/2})`$. Taking $`L`$ to be a sufficiently small constant times $`D^{2/3}`$, rounded down, achieves $`\exp(\Omega_\varepsilon(D^{2/3}))`$ uses. The [converse with arbitrary neutral memory](ceiling.md) matches this exponent.

- **Retained quantum systems.** Besides the ladder there are at most $`L`$ neutral counters of $`\lceil\log_2 R\rceil`$ qubits each. This costs $`O_\varepsilon(L\log(L+1))`$ neutral qubits. The unused states of a binary encoding can be left fixed by modular additions.
- **Preparation and controls.** The aligned token is supplied once. Fewer than $`4n`$ neutral packets are prepared over the run, one per opened node. Each can be built from a basis state by at most $`2W`$ real two-level rotations within the neutral space, by reversing successive eliminations of its components. Each slot uses $`L`$ controlled modular increments, at most $`L`$ residue measurements and one charge-sector sign instrument.
- **Classical storage.** The stack and temporary readings use $`O(L\log(n+W+2))`$ bits since each interval reading lies between $`-W`$ and $`n+W`$. The slot index specifies all openings and closures. Up to $`L`$ merges per slot require only integer additions, subtractions and residue reduction. Guesses are streamed out.
- **Temporary charge.** A fresh supply with levels $`0,\ldots,2K`$ initialized at $`K`$ suffices each slot, in addition to the incoming signal and neutral scratch space. Preparing such eigenstates, discarding charge and implementing ideal sector operations are allowed costs outside the interarrival charge range. Laboratory time and gate synthesis precision remain unpriced.

The [related work](../references/RELATED_WORK.md) traces the binary counting method. Its role here is to keep all prefix errors bounded while revealing sufficiently little about each individual number for the phase measurement to work.
