# Relation to prior work

The setting is a single calibrated noise layer followed by one **shared**, exactly unbiased signed correction for a prescribed observable subspace. The relevant prior work separates three questions: how to represent an inverse map, which observable constraints must actually be met, and how to infer or extrapolate a noise model. This project addresses the second question with a sharp finite-register formula under the stated depolarizing model. It inherits the quasiprobability sampling framework from earlier work.

## Probabilistic error cancellation and full-map optimality

- K. Temme, S. Bravyi, and J. M. Gambetta, [Error Mitigation for Short-Depth Quantum Circuits](https://doi.org/10.1103/PhysRevLett.119.180509), *Physical Review Letters* **119**, 180509 (2017); [arXiv:1612.02058](https://arxiv.org/abs/1612.02058). This paper introduces the randomized-circuit quasiprobability approach to error cancellation alongside zero-noise extrapolation.
- J. Jiang, K. Wang, and X. Wang, [Physical Implementability of Linear Maps and Its Application in Error Mitigation](https://doi.org/10.22331/q-2021-12-07-600), *Quantum* **5**, 600 (2021); [arXiv:2012.10959v2](https://arxiv.org/abs/2012.10959v2). They minimize the signed CPTP decomposition cost of a specified linear map, study it via semidefinite programming, and prove tensor-product additivity of its logarithmic measure. In the case of full inverse maps for parallel noise, collective correction cannot improve the product cost.
- R. Takagi, [Optimal resource cost for error mitigation](https://doi.org/10.1103/PhysRevResearch.3.033178), *Physical Review Research* **3**, 033178 (2021); [arXiv:2006.12509v3](https://arxiv.org/abs/2006.12509v3). Theorem 2 gives the exact optimal resource cost of depolarizing-noise cancellation. Specializing Eq. (9) to dimension two and retention parameter $\alpha=1-\epsilon$ gives precisely

  ```math
  r=\frac{3/\alpha-1}{2}.
  ```

These results give the baseline used here. At full Pauli weight $k=m$, the required inverse on the entire operator space is fixed, and its minimum signed norm is $r^m$. Our finite theorem reproduces that value. The new optimization is over **completions** of the inverse restricted to the subspace of weight at most $k$: the correction's action on higher-weight observables is deliberately unconstrained. It is not the exact tensor-product inverse, so the Chebyshev bound for fixed $k$ does not contradict the additivity result for a fixed full map.

## Observable-dependent mitigation and classical processing

- M. C. Tran, K. Sharma, and K. Temme, [Locality and Error Mitigation of Quantum Circuits](https://arxiv.org/abs/2303.06496) (2023). Their local PEC estimator (LoPEC, Eqs. 12–14) uses the backward light cone of a known target observable to decide which factors of the conventional PEC weight to retain. It is unbiased, while the variance depends on noise in that light cone, rather than on all cancelled noise terms.
- D. Qin, Y. Li, and Y. Zhou, [Classical Noise Inversion for Error-Propagatable Circuits with Minimal Overhead under General Gate-Dependent Noise](https://arxiv.org/abs/2510.20686v2) (2025; revised 2026). Their classical noise inversion and its partial variant exploit error-propagatable circuits and measurement processing, with noise compression grouping noise effects that act identically on the measurement record. They also consider classical shadows.

A target-specific light cone or an informationally rich measurement record can permit cheaper mitigation. For instance, a known Pauli expectation under a local depolarizing layer can always be divided by its attenuation factor. Such methods do not need to meet our common-map condition. The present correction handles every admissible observable, on any support, with one branch-dependent scalar determined without access to the client's later measurement setting. It does not claim to beat LoPEC, classical noise inversion, or direct Pauli rescaling when their respective richer measurement or target information is available.

## Restricted noise models and Pauli paths

R. Zhang, Z. Zong, Y.-C. Zheng, R.-C. Guo, Z. Zhang, Y. Ye, W. Sun, S. Huai, S. Zhou, S. Zhang, and Z. Wei, [Learning Target-Equivalent Noise Channels with Applications in Hamiltonian Simulation](https://arxiv.org/abs/2612.16668) (preprint, 2026), studies learning a sparse Pauli–Lindblad model sufficient to reproduce a target family of noisy expectation values. Under its angle-independent noise assumption, agreement on the complete structure-matched Clifford family transfers to arbitrary rotation angles. It develops mitigation applications using the learned model and reports a finite-step Ising dynamics experiment.

Its Appendix C also studies a directly relevant comparison: a single independent local depolarizing layer, where the relevant Pauli at that layer can have weight proportional to system size. Eqs. (C11)–(C15) derive the exponential signed-insertion norm required in that high-weight regime at fixed error rate and recover the full inverse benchmark. Eqs. (C18)–(C19) examine approximation error within a prescribed Pauli insertion set. Those results motivate specifying exactly which Pauli paths are required.

Here the noise itself is assumed known, so noise learning is not a contribution. Instead, the problem is the exact least signed norm over **all** CPTP corrections when the complete readout span through weight $k$ must be restored. The bound on readout weight is not a bound on the number of qubits in an individual correction mask. The optimum can use high-cardinality Pauli masks and shared classical correlations. The low-fixed-weight result and the high-weight obstructions concern different regimes; there is no claim of cancelling arbitrary high-weight paths at dimension-independent cost.

## Approximate inverses and polynomial extrapolation

- C. Piveteau, D. Sutter, and S. Woerner, [Quasiprobability decompositions with reduced sampling overhead](https://doi.org/10.1038/s41534-022-00517-3), *npj Quantum Information* **8**, 12 (2022); [arXiv:2101.09290](https://arxiv.org/abs/2101.09290). Their optimization framework permits an accuracy-versus-cost tradeoff in constructing approximate quasiprobability decompositions. Here the relaxation instead removes constraints outside a prescribed subspace: all constraints retained in the problem are enforced exactly.
- M. Krebsbach, B. Trauzettel, and A. Calzona, [Optimization of Richardson extrapolation for quantum error mitigation](https://doi.org/10.1103/PhysRevA.106.062436), *Physical Review A* **106**, 062436 (2022); [arXiv:2201.08080v3](https://arxiv.org/abs/2201.08080v3). They optimize Richardson-node choices and statistical error, comparing choices including Chebyshev nodes.
- P. Mohammadipour and X. Li, [Direct Analysis of Zero-Noise Extrapolation: Polynomial Methods, Error Bounds, and Simultaneous Physical-Algorithmic Error Mitigation](https://doi.org/10.22331/q-2025-11-14-1909), *Quantum* **9**, 1909 (2025); [arXiv:2502.20673v6](https://arxiv.org/abs/2502.20673v6). They analyze polynomial extrapolation/least-squares methods, quantifying approximation bias, variance, and joint physical and Trotter-error mitigation.

The Chebyshev polynomial and signed interpolation weights are inherited approximation-theoretic ingredients, familiar in extrapolation. The present task has a different interpretation: the moments that encode the exact shared-channel constraints are finite polynomials on the **integer correction-mask weight grid**. The sharp discrete alternation certificate is a lower bound against every admissible CPTP ensemble, not merely a design rule for selecting extrapolation nodes. In the identical-noise case no truncation of a generic noise-response Taylor series is needed, and the protocol does not require tuning hardware noise strengths. Exactness on the promised span follows from the channel identities themselves.

## Limits of the cost claim

More general lower bounds on error-mitigation performance are developed by R. Takagi, S. Endo, S. Minagawa, and M. Gu in [Fundamental limits of quantum error mitigation](https://doi.org/10.1038/s41534-022-00618-z), *npj Quantum Information* **8**, 114 (2022); [arXiv:2109.04457](https://arxiv.org/abs/2109.04457), including exponential depth dependence for local depolarizing noise in layered circuits. K. Tsubouchi, T. Sagawa, and N. Yoshioka also study general unbiased-estimation costs through quantum estimation theory in [Universal cost bound of quantum error mitigation based on quantum estimation theory](https://arxiv.org/abs/2208.09385) (2022).

Our optimum is the minimum signed CPTP norm for the stated common correction; its square governs the ordinary signed-sampling second moment for binary readouts. It is not a general information-theoretic lower bound on sample complexity, and it excludes the cost of calibrating $\alpha$, correction errors, readout circuitry, and unrestricted noisy evolution between layers. Fixed readout weight at one cut does not imply fixed total active noise across an arbitrary deep circuit.

In summary, the contribution relative to these comparisons is the exact finite-grid optimality law and its mask construction for an observable-independent, depolarizing-noise correction restricted to the full low-Pauli-weight span. No general priority claim is made beyond the specific comparison of models and conclusions above.

[Back to the project overview](../README.md) · [Model and operational meaning](model.md)
