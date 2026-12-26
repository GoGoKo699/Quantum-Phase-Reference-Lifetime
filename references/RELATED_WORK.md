# What changes when a receiver can remember?

The [lifetime theorem](../science/model.md) fixes a resource at **every cut** between arrivals and an error guarantee at **every position** in the stream. Both choices matter. An initial energy bound allows later growth. An all-correct requirement gives a different optimization even when the signals and the allowed devices coincide.

## The repeated measurement question

[Bartlett, Rudolph, Spekkens and Turner](https://arxiv.org/pdf/quant-ph/0602069), Section IV, Eqs. (14)–(27) and Fig. 4, study the same equiprobable signs. They obtain quadratic longevity numerically for the oscillator update they analyze, starting with a bounded-number optimal phase state or a coherent state. Their Eq. (20) is an averaged Lüders evolution with the measured signal discarded. Their oscillator has no hard upper wall during the evolution.

The distinction between an effect and an instrument is decisive. At an interior total charge the two signs in our [ladder receiver](../science/ladder.md) have the same comparison effects as their Eq. (14). At uninformative endpoints we guess fairly. After the comparison, the relative weights of the two possible transfers can still be selected coherently across sectors. Even if a postprocessing can be applied to the joint postmeasurement state, it need not be available on the reference alone after the signal has been discarded. The optimized quartic law concerns these possible updates and their adaptive alternatives. It makes no assertion of quartic scaling for the Lüders update.

[Bartlett, Rudolph and Spekkens](https://arxiv.org/pdf/quant-ph/0610030) review the symmetry and longevity question in Sections II and VI. The [reading bridge](../learning/ANCHOR_BRIDGE.md) connects the conventions.

## Same signs, different success event

[Streaming Phase Reference Readout](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/tree/54807b6bb264d87707c65d8783f15dda3bcf00a4) uses independent signs, a common angle and immediate decisions. Its [collective calculation](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/54807b6bb264d87707c65d8783f15dda3bcf00a4/science/exact-width.md) supplies the binomial kernel behind our whole-word comparison. Its [finite optimization](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/54807b6bb264d87707c65d8783f15dda3bcf00a4/science/finite-width.md) already contains the two-transfer sector instrument used here.

For a score that vanishes after a single error, a refined branch need only propagate the pure state on which all earlier answers were correct. One vector at each charge represents that state. For a marginal score, wrong earlier answers still count toward future performance. Their hidden alternatives can populate several states at one charge. The two-path comparison in the [feedback bound](../science/ladder.md#why-feedback-cannot-improve-the-power) identifies precisely the inference that fails when those states can differ. The neutral counter construction turns that distinction into a change of asymptotic law.

[Quantum Coherence Reuse](https://github.com/GoGoKo699/Quantum-Coherence-Reuse/blob/be82b4eff9176ebd94f12721189d629b9aa9bfec/science/construction.md) uses a sine-to-the-fourth population profile and normalization inside charge sectors. Its task is preparing coherent pairs from known charged inputs with approximate **joint** return of the token. We use that profile for a stationary population and bound the decay of adjacent entries in a destructive readout. In [Quantum Heralded Phase Reference](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/4198c054be6bb395cf3c152e11772910c2c57660/science/model.md) multiple copies of the same sign permit a conclusive result with exact token return. Each slot here supplies only one fair sign and abstention is excluded.

## A budget for mistakes on one run

[How long can a receiver read signs reliably?](https://github.com/GoGoKo699/Quantum-Off-the-Wall/blob/fcc1dec3ff8c739f31b475b91b28b656138ff966/science/stream-distortion.md) established the two endpoints of the charge law. A bounded number of mistakes needs order $`\sqrt n`$ levels. A fixed positive fraction below one half needs order $`(\log n)^{3/2}`$ with neutral storage at fixed confidence. The same analysis derived the joint angle mixture used in our [independent finite comparison](../verification/README.md#eight-slots-and-one-allowed-mistake) and treated growing confidence at fixed fractional tolerance.

For a square-root allowance, the earlier bounds left a factor $`(\log n)^{3/2}`$ between the necessary and sufficient charge ranges. Our [mistake budget theorem](../science/mistake-budget.md) proves that this factor is necessary. For general allowances the logarithm depends on the allowed count. The proof uses a Fejér kernel to retain a bound on prefix displacements while reducing the mean number of errors in the state used for analysis. Separating the creation and removal of an error then controls the number of useful time scales. A counter for each block of arrivals gives the matching construction.

The [streaming reliability exponent](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/54807b6bb264d87707c65d8783f15dda3bcf00a4/science/reliability.md) addresses a vanishing relative loss compared with reading a complete word simultaneously. In our run criterion the target probability is fixed, the number of allowed mistakes can grow, and the initial token is subject to the same charge cap as the later memory. The two bounds answer different questions even when no mistake is allowed.

## Correlations and finite references

[Åberg](https://arxiv.org/abs/1304.1060) uses a coherent reservoir and charge translations. [Vaccaro, Croke and Barnett](https://arxiv.org/abs/1804.05154) examine correlations between outputs. Such correlations are already a known reason to distinguish individual and collective performance. Here the [finite example](../verification/README.md) exhibits their effect directly on a word of guesses.

[Lostaglio and Müller](https://arxiv.org/pdf/1812.08214), Theorem 3, rule out indefinite weak broadcasting from a finite-dimensional reference. [Marvian and Spekkens](https://arxiv.org/pdf/1812.08766), Eq. (6), give a quantitative trade-off for an initially pure source. A sequence of readings generally leaves mixed states. Also, a bound depending on total Hilbert-space dimension would allow that dimension to grow with the requested horizon. The [prefix proof](../science/ceiling.md) bounds the horizon in terms of charge range alone, uniformly over finite multiplicities.

## Where the two scales have appeared before

**Laser coherence.** [Baker et al.](https://arxiv.org/abs/2009.05296) exhibit fourth-power coherence scaling and a shaped population profile. See also [Ostrowski et al., Theorem 1](https://arxiv.org/pdf/2208.14081) and their [optimized models](https://arxiv.org/abs/2208.14082). Their coherence measures the population of a beam mode. The laser bounds use assumptions on stationarity, endogenous phase and field correlations. Our score concerns a succession of classical guesses. Neither stationarity nor a model of optical emission is imposed on the receiver.

**Continual counting.** The [counter receiver](../science/counters.md) uses the binary time intervals of [Dwork et al.](https://www.microsoft.com/en-us/research/publication/differential-privacy-under-continual-observation/) and [Chan, Shi and Song](https://doi.org/10.1145/2043621.2043626). Bairaktari, Dahl and Larsen, [version 4](https://arxiv.org/abs/2607.00876v4), establish the three-halves power of the logarithm of the stream length for maximum error in approximate private counting with fixed parameters. See also [Harrison and Leeman](https://arxiv.org/abs/2609.17650v3) for pure privacy and small failure parameters.

There is a difference in both the hypothesis and the output. In private counting one releases estimates subject to probability comparisons on neighbouring streams. Here the input numbers are alternatives in a superposition. The required sign bias is an averaged interference term and gives no such worst-case privacy promise. The receiver uses coherent, bounded packets and reads only completed counters. The converse proves a bound directly on idler observables and charge displacements, without assuming an additive noise process or a privacy guarantee.

[Bibliographic records](references.bib) · [Main result](../README.md)
