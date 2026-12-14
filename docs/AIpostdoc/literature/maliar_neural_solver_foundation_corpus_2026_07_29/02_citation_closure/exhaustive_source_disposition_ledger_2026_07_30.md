# Exhaustive Source Disposition Ledger

Date: 2026-07-30

Status: `BOUNDED_SCREENING_COMPLETE_TECHNICAL_USE_SOURCE_GATED`

The JSONL file with the same stem is the row-level authority for all campaign records. This readable view prints every one of the seed paper's 39 references and every one of the 102 OpenAlex citing works. It also lists technically used and blocked/identity-conflict rows. The remaining broad-query records stay in JSONL because reproducing hundreds of generic or cross-domain metadata hits in prose would obscure rather than strengthen the survey.

A disposition answers whether a source bears on the survey question. `technical_claim_support=true` separately records whether relevant method, equations, assumptions, evaluation, and appendices were inspected. Thus a source can be screened as a plausible comparator yet remain unusable for substantive prose.

## Complete Seed Bibliography (39 Of 39)

| Ref. | Year | Title | Disposition | Technical use | Reason |
| ---: | ---: | --- | --- | --- | --- |
| 1 | 2013 | Stochastic extended path approach | `IMPROVEMENT_EVIDENCE` | no | Extended-path predecessor for stochastic dynamic-model solution. |
| 2 | 2018 | When inequality matters for macro and macro matters for inequality | `BACKGROUND_ONLY` | no | Heterogeneous-agent application context; not a solver-method contribution. |
| 3 | 2016 | Envelope condition method with an application to default risk models | `DIRECT_COMPARATOR` | no | Envelope-condition solution method provides a direct dynamic-programming comparator. |
| 4 | 2006 | Comparing solution methods for dynamic equilibrium economies | `EVALUATION_STANDARD` | no | Canonical comparison of dynamic-equilibrium solution methods. |
| 5 | 2020 | Deep equilibrium nets | `DUPLICATE_OR_SUPERSEDED` | no | Seed-bibliography observation of Deep Equilibrium Nets; the journal and inspected working-paper identities are retained separately. |
| 6 | 2020 | Solving discrete time heterogeneous agent models with aggregate risk and many idiosyncratic states by perturbation | `DIRECT_COMPARATOR` | no | High-dimensional heterogeneous-agent perturbation comparator. |
| 7 | 2006 | The method of endogenous gridpoints for solving dynamic stochastic optimization problems | `DIRECT_COMPARATOR` | no | Endogenous-grid dynamic-programming comparator. |
| 8 | 1982 | The use of antithetic variates in computer simulations | `IMPROVEMENT_EVIDENCE` | no | Antithetic-variates source for a variance-reduction mechanism, conditional on target preservation. |
| 9 | 2018 | Matlab, python, julia: what to choose in economics? | `IRRELEVANT_TO_SURVEY` | no | Programming-language comparison does not establish a solver mechanism or improvement. |
| 10 | 1997 | Solving dynamic models with aggregate shocks and heterogeneous agents | `BACKGROUND_ONLY` | no | Foundational heterogeneous-agent solution context. |
| 11 | 2010 | Comparison of solutions to the incomplete markets model with aggregate uncertainty | `EVALUATION_STANDARD` | no | Cross-method accuracy comparison for the incomplete-markets benchmark. |
| 12 | 1990 | Solving the stochastic growth model by parameterized expectations | `DIRECT_COMPARATOR` | no | Parameterized-expectations predecessor for Euler-equation solution. |
| 13 | 2018 | Machine learning for continuous-time economics | `DIRECT_COMPARATOR` | no | Continuous-time machine-learning solution route; relevant as a distinct model class. |
| 14 | 2001 | Approximating and simulating the real business cycle model: parameterized expectations, neural networks, and the genetic algorithm | `DIRECT_COMPARATOR` | no | Early neural parameterized-expectations application. |
| 15 | 2019 | Financial frictions and the wealth distribution | `BACKGROUND_ONLY` | no | Economic application motivating high-dimensional wealth-distribution solution. |
| 16 | 2016 | Deep learning | `BACKGROUND_ONLY` | no | General deep-learning prerequisite, not economic-solver evidence. |
| 17 | 2020 | Household savings and monetary policy under individual and aggregate stochastic volatility | `BACKGROUND_ONLY` | no | Application using the method; not independent improvement evidence. |
| 18 | 1996 | Smoothed fischer-burmeister equation methods for the complementarity problem | `IMPROVEMENT_EVIDENCE` | no | Mathematical source for Fischer--Burmeister complementarity handling. |
| 19 | 2011 | A reinforcement learning approach to solving incomplete market models with aggregate uncertainty | `DIRECT_COMPARATOR` | no | Reinforcement-learning solution of an incomplete-markets model. |
| 20 | 1992 | Projection methods for solving aggregate growth models | `DIRECT_COMPARATOR` | no | Canonical projection-method comparator. |
| 21 | 1998 | Numerical methods in economics | `BACKGROUND_ONLY` | no | General numerical-method textbook prerequisite. |
| 22 | 2011 | Numerically stable and accurate stochastic simulation approaches for solving dynamic economic models | `EVALUATION_STANDARD` | yes | Technically inspected source on integration error, numerical stability, and fresh residual evaluation for dynamic models. |
| 23 | 2017 | Lower Bounds on Approximation Errors to Numerical Solutions of Dynamic Economic Models | `BLOCKED_UNAVAILABLE` | no | Potentially decisive lower-bound accuracy standard, but the main article was not lawfully retrieved; the local file bearing its intended name is a different paper. |
| 24 | 1998 | Income and wealth heterogeneity in the macroeconomy | `BACKGROUND_ONLY` | no | Benchmark economic model, not a numerical-method improvement. |
| 25 | 2020 | When the U.S. catches a cold, Canada sneezes: A lower-bound tale told by deep learning | `DIRECT_COMPARATOR` | no | Deep-learning application to a nonlinear lower-bound model. |
| 26 | 2005 | Parameterized expectations algorithm: how to solve for labor easily | `DIRECT_COMPARATOR` | no | Parameterized-expectations implementation predecessor. |
| 27 | 2013 | Envelope condition method versus endogenous grid method for solving dynamic programming problems | `DIRECT_COMPARATOR` | no | Envelope-condition versus endogenous-grid comparison. |
| 28 | 2015 | Merging simulation and projection approaches to solve high-dimensional problems with an application to a new Keynesian model | `IMPROVEMENT_EVIDENCE` | no | Simulation-projection and adaptive-domain predecessor. |
| 29 | 2020 | Deep learning classification: modeling discrete labor choice | `IMPROVEMENT_EVIDENCE` | no | Constraint/regime classification extension of the source method. |
| 30 | 2014 | Numerical Methods for Large-Scale Dynamic Economic Models | `BACKGROUND_ONLY` | no | Large-scale numerical-method survey and prerequisite. |
| 31 | 2010 | Solving the incomplete markets model with aggregate uncertainty using the krusell-smith algorithm | `BACKGROUND_ONLY` | no | Krusell--Smith implementation context. |
| 32 | 2010 | Approximate and almost-exact aggregation in dynamic stochastic heterogeneous-agent models | `IMPROVEMENT_EVIDENCE` | no | Distributional model-reduction comparator. |
| 33 | 1958 | The perceptron: a probabilistic model for information storage and organization in the brain | `BACKGROUND_ONLY` | no | Historical neural-network foundation; no dynamic-economic solver mechanism. |
| 34 | 1996 | Numerical Dynamic Programming in Economics | `BACKGROUND_ONLY` | no | Dynamic-programming numerical-method prerequisite. |
| 35 | 1999 | Numerical Solution of Dynamic Economic Models | `BACKGROUND_ONLY` | no | General survey of dynamic-economic numerical solution. |
| 36 | 1993 | Estimating nonlinear time-series models using simulated vector autoregressions | `IRRELEVANT_TO_SURVEY` | no | Simulated-VAR estimation is a different inference target and does not inform the residual solver here. |
| 37 | 2009 | Economic dynamics: Theory and computation | `BACKGROUND_ONLY` | no | Dynamic-programming and computation textbook prerequisite. |
| 38 | 2019 | Machine learning projection methods for macro-finance models | `DUPLICATE_OR_SUPERSEDED` | no | Seed-bibliography observation of the machine-learning projection work; the inspected working-paper identity is retained. |
| 39 | 2018 | A method for solving and estimating heterogeneous agent macro models | `DOWNSTREAM_CONTEXT_ONLY` | yes | Technically inspected solution-and-estimation method; informs downstream validation but does not directly improve the Maliar residual solver. |

## Complete OpenAlex Citing Set (102 Of 102)

| No. | Year | Title | Disposition | Technical use | Reason |
| ---: | ---: | --- | --- | --- | --- |
| 1 | 2017 | Macro, Finance, and Macro Finance: Solving Nonlinear Models in Continuous Time with Machine Learning | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 2 | 2018 | Machine Learning for Dynamic Incentive Problems | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 3 | 2018 | Machine Learning Projection Methods for Macro-Finance Models | `DUPLICATE_OR_SUPERSEDED` | no | Earlier title/version observation of the machine-learning projection work; later inspected and published identities are retained. |
| 4 | 2019 | Deep Equilibrium Nets | `DUPLICATE_OR_SUPERSEDED` | yes | Working-paper identity for Deep Equilibrium Nets; retained as the technically inspected version behind the journal-version boundary. |
| 5 | 2019 | Self-Justified Equilibria: Existence and Computation | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 6 | 2019 | Shapley Regressions: A Framework for Statistical Inference on Machine Learning Models | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 7 | 2020 | High-Dimensional Dynamic Stochastic Model Representation | `DUPLICATE_OR_SUPERSEDED` | no | SSRN identity of the high-dimensional stochastic-representation paper; technical claims use the inspected arXiv version. |
| 8 | 2021 | A Machine Learning Projection Method for Macro-Finance Models | `DUPLICATE_OR_SUPERSEDED` | no | SSRN version of the machine-learning projection paper; the inspected Federal Reserve working paper is the retained technical source. |
| 9 | 2021 | Deep Learning Classification: Modeling Discrete Labor Choice | `DIRECT_COMPARATOR` | no | Addresses a neural or closely related global solution method for dynamic economic models. |
| 10 | 2021 | Deep Structural Estimation: With an Application to Option Pricing | `DOWNSTREAM_CONTEXT_ONLY` | no | Bears on later estimation or inference use, not directly on Maliar solver quality. |
| 11 | 2021 | DeepHAM: A Global Solution Method for Heterogeneous Agent Models with Aggregate Shocks | `DIRECT_COMPARATOR` | yes | DeepHAM working-paper identity; technical claims use the inspected arXiv version of the same work. |
| 12 | 2021 | Simple Allocation Rules and Optimal Portfolio Choice Over the Lifecycle | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 13 | 2021 | Sparse grids for dynamic economic models | `IMPROVEMENT_EVIDENCE` | no | Potentially informs a concrete state-coverage, integration, constraint, architecture, or optimization improvement. |
| 14 | 2022 | A Machine Learning Framework for Asset Pricing | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 15 | 2022 | A Machine Learning Projection Method for Macro-Finance Models | `DIRECT_COMPARATOR` | yes | Technically inspected working-paper version of a machine-learning projection solver for macro-finance equilibrium models. |
| 16 | 2022 | A Probabilistic Solution to High-Dimensional Continuous-Time Macro-Finance Models | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 17 | 2022 | Application of Machine Learning in the producer's optimal control problem with non-stable demand | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 18 | 2022 | DEEP EQUILIBRIUM NETS | `DIRECT_COMPARATOR` | yes | Direct neural equilibrium-residual solver; technical claims use the inspected author working paper with an explicit journal-version boundary. |
| 19 | 2022 | Deep learning classification: Modeling discrete labor choice | `DIRECT_COMPARATOR` | no | Addresses a neural or closely related global solution method for dynamic economic models. |
| 20 | 2022 | Estimating Nonlinear Heterogeneous Agents Models with Neural Networks | `DOWNSTREAM_CONTEXT_ONLY` | yes | Technically inspected parameter-conditioned neural solution and learned-likelihood method; solver ideas are conditional and estimation claims remain downstream. |
| 21 | 2022 | Estimating Nonlinear Heterogeneous Agents Models with Neural Networks | `DUPLICATE_OR_SUPERSEDED` | no | SSRN version of Kase--Melosi--Rottner; the inspected Federal Reserve working paper is retained. |
| 22 | 2022 | Explainable Gated Recurrent Unit to explore the effect of co-exposure to multiple air pollutants and meteorological conditions on mental health outcomes | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 23 | 2022 | Fast Upper-Envelope Scan for Discrete-Continuous Dynamic Programming | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 24 | 2022 | High-Dimensional Dynamic Stochastic Model Representation | `DUPLICATE_OR_SUPERSEDED` | no | Published identity of the high-dimensional stochastic-representation paper; technical claims use the inspected arXiv version. |
| 25 | 2022 | Numerical Analysis of a Functional Equation for the Stochastic Optimal Control Problem | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 26 | 2022 | Numerical Analysis of the Model of Optimal Savings and Borrowing | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 27 | 2022 | Optimizing High Dimensional Stochastic Forestry Viareinforcement Learning | `IRRELEVANT_TO_SURVEY` | no | Shares generic neural, dynamic, equilibrium, Monte Carlo, or accuracy vocabulary but studies a different scientific domain and target. |
| 28 | 2022 | Optimizing high-dimensional stochastic forestry via reinforcement learning | `IRRELEVANT_TO_SURVEY` | no | Shares generic neural, dynamic, equilibrium, Monte Carlo, or accuracy vocabulary but studies a different scientific domain and target. |
| 29 | 2022 | Quantum Monte Carlo for Economics: Stress Testing and Macroeconomic Deep Learning | `BACKGROUND_ONLY` | no | Provides a prerequisite model or numerical-method background but does not discriminate among proposed improvements. |
| 30 | 2022 | Ricardian Business Cycles | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 31 | 2022 | The Problem of Automating Economic Modelling | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 32 | 2023 | A Perturbational Approach for Approximating Heterogeneous Agent Models | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 33 | 2023 | A Probabilistic Solution to High-Dimensional Continuous-Time Macro and Finance Models | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 34 | 2023 | Applications of Machine Learning Techniques in Macroeconomic Analysis – A Review | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 35 | 2023 | Architecture-Preserving Provable Repair of Deep Neural Networks | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 36 | 2023 | Artificial Neural Networks to Solve Dynamic Programming Problems: A Bias-Corrected Monte Carlo Operator | `IMPROVEMENT_EVIDENCE` | yes | Technically inspected bias-corrected Monte Carlo operator that generalizes AiO through off-diagonal shock-pair products. |
| 37 | 2023 | Breaking the Curse of Dimensionality in Heterogeneous-Agent Models: A Deep Learning-Based Probabilistic Approach | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 38 | 2023 | Computing Longitudinal Moments for Heterogeneous Agent Models | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 39 | 2023 | Development and justification of the system methodological approach to assessing the investment business project implementation efficiency under conditions of the external market environment factors impact | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 40 | 2023 | Economics-Inspired Neural Networks with Stabilizing Homotopies | `IMPROVEMENT_EVIDENCE` | yes | Technically inspected homotopy and market-clearing-layer mechanisms for stabilizing neural equilibrium training. |
| 41 | 2023 | Forecasting and stabilizing chaotic regimes in two macroeconomic models via artificial intelligence technologies and control methods | `IRRELEVANT_TO_SURVEY` | no | Studies empirical forecasting rather than structural dynamic-model solution or validation. |
| 42 | 2023 | Gingado: A Machine Learning Library Focused on Economics and Finance | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 43 | 2023 | Inequality and the Zero Lower Bound | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 44 | 2023 | Inequality and the Zero Lower Bound | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 45 | 2023 | Inequality and the Zero Lower Bound | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 46 | 2023 | Multi-Agent Economic Modeling Automation Technologies | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 47 | 2023 | Quantum monte carlo for economics: Stress testing and macroeconomic deep learning | `BACKGROUND_ONLY` | no | Provides a prerequisite model or numerical-method background but does not discriminate among proposed improvements. |
| 48 | 2023 | Robust Nonlinear Transition Dynamics in HANK | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 49 | 2023 | Variation Approach and Principle of Maximum in Theory of Dynamic Systems | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 50 | 2024 | A machine learning projection method for macro‐finance models | `DUPLICATE_OR_SUPERSEDED` | no | Published version of the machine-learning projection paper; positive technical claims are anchored to the inspected working-paper version. |
| 51 | 2024 | Analysis of landslide deformation mechanisms and coupling effects under rainfall and reservoir water level effects | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 52 | 2024 | Artificial neural networks to solve dynamic programming problems: A bias-corrected Monte Carlo operator | `DUPLICATE_OR_SUPERSEDED` | no | Published identity of the bias-corrected Monte Carlo paper; technical claims use the inspected working paper with a version boundary. |
| 53 | 2024 | Can AI Replace Stock Analysts? Evidence from Deep Learning Financial Statements | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 54 | 2024 | Climate Change Through the Lens of Macroeconomic Modeling | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 55 | 2024 | Deep Learning for Search and Matching Models | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 56 | 2024 | Global Solutions to Master Equations for Continuous Time Heterogeneous Agent Macroeconomic Models | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 57 | 2024 | Inequality and the zero lower bound | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 58 | 2024 | Inequality and the zero lower bound | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 59 | 2024 | Machine Learning for Continuous-Time Finance | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 60 | 2024 | Machine Learning-Driven Economic Modeling for Enhanced Unemployment Rate Prediction and Analysis | `IRRELEVANT_TO_SURVEY` | no | Studies empirical forecasting rather than structural dynamic-model solution or validation. |
| 61 | 2024 | Neural Network Learning for Nonlinear Economies | `DUPLICATE_OR_SUPERSEDED` | no | Working-paper version of the agent-learning paper; it is outside the numerical-solver target for the same reason as the journal version. |
| 62 | 2024 | Neural network learning for nonlinear economies | `IRRELEVANT_TO_SURVEY` | no | Studies economic agents learning expectations and equilibrium selection, not a researcher computing policy functions or reducing residual-solver error. |
| 63 | 2024 | Probabilistic Machine Learning: New Frontiers for Modeling Consumers and their Choices | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 64 | 2024 | Probabilistic Machine Learning: New Frontiers for Modeling Consumers and their Choices | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 65 | 2024 | Quantum Algorithms | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 66 | 2024 | Solving constrained consumption–investment problems by decomposition algorithms | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 67 | 2024 | Tackling Large Outliers in Macroeconomic Data with Vector Artificial Neural Network Autoregression | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 68 | 2024 | Taming the Curse of Dimensionality: Quantitative Economics with Deep Learning | `BACKGROUND_ONLY` | no | Provides a prerequisite model or numerical-method background but does not discriminate among proposed improvements. |
| 69 | 2024 | Taming the curse of dimensionality: quantitative economics with deep learning | `BACKGROUND_ONLY` | no | Provides a prerequisite model or numerical-method background but does not discriminate among proposed improvements. |
| 70 | 2024 | The Global Life-Cycle Optimizer – Analyzing Fiscal Policy's Potential to Dramatically Distort Labor Supply and Saving | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 71 | 2024 | Unhedgeable Risks and their Relation to Pricing Kernels Implicit in Options | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 72 | 2025 | Analysis of a Company Model in Conditions of Unstable Demand Using Reinforcement Learning Methods | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 73 | 2025 | Back in time. fast. Accelerated time iterations | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 74 | 2025 | Capital Accumulation and Economic Growth: A Marxist-AI Analytical Framework Based on Chinese Data | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 75 | 2025 | Climate Change Through the Lens of Macroeconomic Modeling | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 76 | 2025 | Deep Learning and Low-Discrepancy Sampling for Efficient Approximate Dynamic Programming | `IMPROVEMENT_EVIDENCE` | no | Potentially informs a concrete state-coverage, integration, constraint, architecture, or optimization improvement. |
| 77 | 2025 | Deep Learning for Search and Matching Models | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 78 | 2025 | Deep Learning for Solving and Estimating Dynamic Macro-finance Models | `DIRECT_COMPARATOR` | no | Addresses a neural or closely related global solution method for dynamic economic models. |
| 79 | 2025 | Deep Learning in the Sequence Space | `DIRECT_COMPARATOR` | no | Addresses a neural or closely related global solution method for dynamic economic models. |
| 80 | 2025 | Deep Reinforcement Learning in a Search-Matching Model of Labor Market Fluctuations | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 81 | 2025 | Economic Theory on the Labor Market and Structural Econometrics in the Era of Artificial Intelligence | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 82 | 2025 | Finite Differences on Sparse Grids for Continuous-Time Heterogeneous Agent Models | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 83 | 2025 | HANK on speed: Robust nonlinear solutions using automatic differentiation | `IMPROVEMENT_EVIDENCE` | no | Potentially informs a concrete state-coverage, integration, constraint, architecture, or optimization improvement. |
| 84 | 2025 | Heterogeneity, Macroeconomic Dynamics, and Monetary Policy: Theoretical and Computational Perspectives | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 85 | 2025 | Mapping the Intellectual Structure of AI-Driven Economic Forecasting: A Scientometric Analysis From 1991 to 2024 | `IRRELEVANT_TO_SURVEY` | no | Studies empirical forecasting rather than structural dynamic-model solution or validation. |
| 86 | 2025 | Merging Deep Learning Neural Networks with the Stochastic Parameterized Expectations Algorithm for Solving Nonlinear Rational Expectations Models | `DIRECT_COMPARATOR` | no | Addresses a neural or closely related global solution method for dynamic economic models. |
| 87 | 2025 | Modeling Aspiration Levels in Risky Choices: A Mean-Variance Approach with Neural Network Benchmarks | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 88 | 2025 | Monetary policy with persistent supply shocks | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 89 | 2025 | Scalable global solution techniques for high-dimensional models in Dynare | `DIRECT_COMPARATOR` | no | Addresses a neural or closely related global solution method for dynamic economic models. |
| 90 | 2025 | Scalable Global Solution Techniques for High-Dimensional Models in Dynare | `DIRECT_COMPARATOR` | no | Addresses a neural or closely related global solution method for dynamic economic models. |
| 91 | 2025 | Short-term forecasting of inflation, output of goods and services using machine learning | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |
| 92 | 2025 | Solving High-Dimensional Dynamic Programming Using Set Transformer | `IMPROVEMENT_EVIDENCE` | no | Potentially informs a concrete state-coverage, integration, constraint, architecture, or optimization improvement. |
| 93 | 2025 | Tensor-Train Approximation for High-Dimensional Economic Models | `IMPROVEMENT_EVIDENCE` | no | Potentially informs a concrete state-coverage, integration, constraint, architecture, or optimization improvement. |
| 94 | 2025 | The delayed era of network economics: ongoing opportunities for dynamic socio-economic network models | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 95 | 2026 | Asset Pricing with Endogenous Default&amp;nbsp; | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 96 | 2026 | Consumption and Savings with Large Language Model Agents | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 97 | 2026 | Deep surrogates for finance: With an application to option pricing | `IRRELEVANT_TO_SURVEY` | no | Shares generic neural, dynamic, equilibrium, Monte Carlo, or accuracy vocabulary but studies a different scientific domain and target. |
| 98 | 2026 | DeepHAM: A global solution method for heterogeneous agent models with aggregate shocks | `DUPLICATE_OR_SUPERSEDED` | no | Published DeepHAM version; retained as a version observation, while technical claims use the inspected preprint with a version boundary. |
| 99 | 2026 | General Equilibrium Models with Heterogeneous Households: A Grid-Free Approach via Stochastic Dual Dynamic Programming | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 100 | 2026 | Improving economic impact assessment of climate change with machine learning | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 101 | 2026 | Institutional Asset Pricing with Segmentation and Household Heterogeneity&amp;nbsp; | `BACKGROUND_ONLY` | no | Economic or computational context is plausible, but metadata does not identify a direct method, improvement, or evaluation role. |
| 102 | 2026 | Student Startup Success Prediction Using Support Vector Machines and Neural Networks | `IRRELEVANT_TO_SURVEY` | no | No inspected metadata mechanism links the work to solving or validating dynamic economic models. |

## Sources Authorized For Technical Claims

| Year | Title | Role | Review basis |
| ---: | --- | --- | --- |
| 2022 | A Machine Learning Projection Method for Macro-Finance Models | `DIRECT_COMPARATOR` | working_paper_full_text_technical_read |
| 2018 | A method for solving and estimating heterogeneous agent macro models | `DOWNSTREAM_CONTEXT_ONLY` | published_full_text_technical_read |
| 2023 | Artificial Neural Networks to Solve Dynamic Programming Problems: A Bias-Corrected Monte Carlo Operator | `IMPROVEMENT_EVIDENCE` | working_paper_full_text_technical_read |
| 2022 | DEEP EQUILIBRIUM NETS | `DIRECT_COMPARATOR` | author_working_paper_and_repository_technical_read_journal_version_boundary |
| 2019 | Deep Equilibrium Nets | `DUPLICATE_OR_SUPERSEDED` | author_working_paper_full_text_technical_read |
| 2021 | Deep learning for solving dynamic economic models. | `CORE_METHOD` | published_full_text_technical_read |
| 2024 | Deep-MacroFin: Informed Equilibrium Neural Network for Continuous-Time Economic Models | `DIRECT_COMPARATOR` | arxiv_full_text_technical_read |
| 2021 | DeepHAM: A Global Solution Method for Heterogeneous Agent Models with Aggregate Shocks | `DIRECT_COMPARATOR` | arxiv_version_full_text_technical_read |
| 2021 | DeepHAM: A Global Solution Method for Heterogeneous Agent Models with Aggregate Shocks | `DIRECT_COMPARATOR` | arxiv_full_text_technical_read |
| 2023 | Economics-Inspired Neural Networks with Stabilizing Homotopies | `IMPROVEMENT_EVIDENCE` | public_preprint_full_text_technical_read |
| 2022 | Estimating Nonlinear Heterogeneous Agents Models with Neural Networks | `DOWNSTREAM_CONTEXT_ONLY` | working_paper_full_text_technical_read |
| 2020 | Gradient Surgery for Multi-Task Learning | `IMPROVEMENT_EVIDENCE` | arxiv_full_text_technical_read_conditional_cross_domain |
| 2018 | GradNorm: Gradient Normalization for Adaptive Loss Balancing in Deep Multitask Networks | `IMPROVEMENT_EVIDENCE` | arxiv_full_text_technical_read_conditional_cross_domain |
| 2022 | High-Dimensional Dynamic Stochastic Model Representation | `DIRECT_COMPARATOR` | arxiv_full_text_technical_read |
| 2011 | Numerically stable and accurate stochastic simulation approaches for solving dynamic economic models | `EVALUATION_STANDARD` | published_full_text_technical_read |
| 2018 | On Nesting Monte Carlo Estimators | `IMPROVEMENT_EVIDENCE` | arxiv_full_text_technical_read |
| 2017 | Sobolev Training for Neural Networks | `IMPROVEMENT_EVIDENCE` | arxiv_full_text_technical_read_conditional_cross_domain |

## Blocked And Identity-Conflict Rows

| Year | Title | Disposition | Exact blocker or mismatch |
| ---: | --- | --- | --- |
| 2026 | A Block-Coordinate Homotopy Method for Multi-Region DSGE Models with Occasionally Binding Constraints | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2025 | A differentiable Gillespie algorithm for simulating chemical kinetics, parameter estimation, and designing synthetic biological circuits | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2015 | A Tractable Framework for Analyzing a Class of Nonstationary Markov Models | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2004 | Adaptative Monte Carlo Method, A Variance Reduction Technique | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2022 | Adaptive Split-Merge Sampling of Dirichlet Mixture Models | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2007 | Computing Stochastic Dynamic Economic Models with a Large Number of State Variables: A Description and Application of a Smolyak-Collocation Method | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2026 | Deep Learning for Solving and Estimating Dynamic Models in Economics and Finance | `BLOCKED_UNAVAILABLE` | Potentially relevant solver-and-estimation tutorial, but only metadata and abstract were available after SSRN HTTP 403. |
| 2025 | Deep Learning for Solving Economic Models | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2022 | Differentiable State-Space Models and Hamiltonian Monte Carlo Estimation | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2026 | Discrete Laplacian–Based Weight Window Smoothing Method for Variance Reduction in Monte Carlo Shielding Simulations | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2022 | Efficient solution and computation of models with occasionally binding constraints | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2025 | eLife Assessment: A differentiable Gillespie algorithm for simulating chemical kinetics, parameter estimation, and designing synthetic biological circuits | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2016 | How Destructive is Innovation? [misfiled as lower-bounds paper] | `UNRESOLVED_IDENTITY` | The downloaded file is an unrelated innovation paper, not Judd et al. (2017); it is quarantined and cannot support the requested accuracy claim. |
| 2024 | Linked Links. A Research Project: The Multiple Superimposed Soft Networks as Network Profiles | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2017 | Lower Bounds on Approximation Errors to Numerical Solutions of Dynamic Economic Models | `BLOCKED_UNAVAILABLE` | Potentially decisive lower-bound accuracy standard, but the main article was not lawfully retrieved; the local file bearing its intended name is a different paper. |
| 2015 | Monetary Policy with Diverse Private Expectations | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2014 | OccBin: A Toolkit for Solving Dynamic Models with Occasionally Binding Constraints Easily | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2006 | Optimal Monetary Policy under Commitment with a Zero Bound on Nominal Interest Rates | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2026 | Residual Equidistribution Driven Adaptive Sampling algorithm for Physics Informed Neural Networks | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2013 | Sequential Monte Carlo Sampling for DSGE Models | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2012 | Sequential Monte Carlo Sampling for DSGE Models | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2026 | Sequential solution for DSGE models with deep neural networks | `BLOCKED_UNAVAILABLE` | Metadata nominates a sequential neural DSGE solver, but SSRN returned HTTP 403 and equations, objective, diagnostics, and appendices were not inspected. |
| 2013 | Smolyak Method for Solving Dynamic Economic Models: Lagrange Interpolation, Anisotropic Grid and Adaptive Domain | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 1998 | Solving Dynamic Equilibrium Models by a Method of Undetermined Coefficients | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |
| 2024 | Spooky Boundaries at a Distance: Inductive Bias, Dynamic Models, and Behavioral Macro | `UNRESOLVED_IDENTITY` | Provider records conflict on a stable scholarly identity; no technical inference is allowed. |

## Coverage Boundary

The machine ledger contains 986 unique identities/observations after adding depth-2 equation and mechanism sources. Every `IRRELEVANT_TO_SURVEY` row has a nonempty reason. Exhaustive coverage means complete screening of the declared campaign surface, not universal coverage of private, paywalled, unindexed, future, or Google Scholar-only literature.
