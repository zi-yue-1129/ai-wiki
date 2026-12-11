---
related:
- theory/paradigms/online
- theory/paradigms/federated
- society/ethics
- applications/cybersecurity
aliases:
  - 金融
  - 財務
---

# Finance

## Landscape

| Area | Methods | Notes |
|---|---|---|
| Fraud detection | Gradient-boosted trees, graph neural networks over transaction networks, anomaly detection | One of the oldest and most successful ML uses |
| Credit scoring and underwriting | Logistic regression, boosting; alternative data | Regulated; explanations required for adverse decisions |
| Anti-money laundering (AML) / KYC | Network analysis, entity resolution, document AI | High false-positive rates are a major cost |
| Algorithmic and quantitative trading | Statistical arbitrage, ML signals, RL for execution | Low signal-to-noise; overfitting and regime change dominate |
| Market making and execution | Optimal execution, RL, microstructure models | |
| Risk management | Stress testing, VaR models, scenario generation | Model-risk management (SR 11-7 in the US) |
| Customer service and advice | Chatbots, robo-advisors, LLM copilots for advisers | Suitability and disclosure rules apply |
| Document processing | Earnings calls, filings, contracts, insurance claims | LLMs widely adopted |
| Insurance | Pricing, claims triage, telematics | Fairness and discrimination concerns |

## Why finance is hard for ML

- **Non-stationarity**: relationships change as markets adapt — including to the models themselves
- **Low signal-to-noise**: tiny predictable components
- **Backtest overfitting**: testing many strategies guarantees some look good by chance (Bailey & López de Prado, 2014)
- **Adversaries**: fraudsters adapt to detectors
- **Explainability requirements**: lending and insurance rules in many jurisdictions require reasons for adverse decisions

## Learning from incomplete labels and repeated trials

### Unknown transaction labels and masked supervision

The Elliptic dataset introduced by Weber et al. (2019) represents Bitcoin transactions as nodes, payment flows as directed edges, and only a subset of nodes has licit or illicit labels.[^finance-label-mask] For a binary supervised graph classifier, a missing label is not evidence that a transaction is licit.

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/finance-aml-label-mask-still.svg" width="640" data-motion-src="../../assets/concept-animations/finance-aml-label-mask-motion.svg" data-still-src="../../assets/concept-animations/finance-aml-label-mask-still.svg" alt="Five connected transaction nodes A through E have labels licit, unknown, illicit, unknown and licit. Only A, C and E contribute direct supervised loss; B and D are masked but remain in the graph.">
</div>

*Original instructional animation, CC BY-SA 4.0.* The moving markers illustrate one parallel round of message passing along available graph edges, including edges incident to unlabeled nodes. The loss mask then includes A, C and E while excluding B and D from direct supervised loss. The three labeled nodes, not all five, form the denominator if averaging unweighted per-node losses in this toy training graph. Unknown nodes can still affect neighboring representations and receive indirect gradients through the message-passing computation. A real loss mask must also exclude validation and test labels, and the graph must respect the information available at the prediction cutoff. This is a synthetic graph, not a reconstruction of the Elliptic dataset or its exact model implementation.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/finance-aml-label-mask-still.svg).

### Selecting the best historical trial

Bailey and López de Prado (2014) discuss selection bias when many historical strategy trials are searched for the best apparent performance.[^finance-trial-max] The maximum of the observed scores cannot decrease as additional trials are included.

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/finance-backtest-running-max-still.svg" width="640" data-motion-src="../../assets/concept-animations/finance-backtest-running-max-motion.svg" data-still-src="../../assets/concept-animations/finance-backtest-running-max-still.svg" alt="Five synthetic trials A to E have scores 0.3, 0.9, 0.5, 1.4 and 0.7. The running maximum takes values 0.3, 0.9, 0.9, 1.4 and 1.4; trial D is selected.">
</div>

*Original instructional animation, CC BY-SA 4.0.* The bars grow as each trial is evaluated; the orange staircase retains the highest completed score. Trial D wins the search with 1.4, but the maximum is an observed selection statistic, not an unbiased estimate of future performance. Even when candidates have equal true performance, noisy estimates can make the selected maximum optimistic on average. Dependence between trials and non-normal returns matter for statistical correction. Keep a genuinely untouched, chronological test set separate from selection; repeated tuning on that test set destroys its independence from selection. All values are illustrative scores, not returns, measured Sharpe ratios or investment recommendations; the animation is not a computation of the Deflated Sharpe Ratio.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/finance-backtest-running-max-still.svg).

## LLMs in finance

- BloombergGPT (Wu et al., 2023) is a finance-specific LLM.
- Uses: summarising filings and calls, research assistants, code for quants, compliance review, customer support
- Risks: hallucinated numbers, data leakage, herding if many firms use similar models

## Systemic risk

Widespread use of similar models and vendors could increase correlation, procyclicality and concentration risk, and automated strategies can interact in flash-crash dynamics.

## Key methods

Three methods are most relevant here. Each links to the page that explains it.

- [Graph neural networks](../../theory/models/gnn/message-passing/index.md): message passing over transaction networks, used to flag suspicious accounts (Weber et al., 2019).
- [Anomaly detection](../../theory/paradigms/unsupervised/anomaly-detection/index.md): models of normal activity that flag deviations, used for fraud detection.
- [Online learning](../../theory/paradigms/online/index.md): models updated as data arrive, a response to the non-stationarity of markets.

## References

### Seminal papers

- Weber et al. (2019). Anti-Money Laundering in Bitcoin: Experimenting with Graph Convolutional Networks for Financial Forensics. arXiv. https://arxiv.org/abs/1908.02591 — Graph convolutional networks for detecting illicit transactions in Bitcoin.
- Chen & Guestrin (2016). XGBoost: A Scalable Tree Boosting System. arXiv. https://arxiv.org/abs/1603.02754 — Gradient-boosted trees, the workhorse of fraud and credit models.
- Wu et al. (2023). BloombergGPT: A Large Language Model for Finance. arXiv. https://arxiv.org/abs/2303.17564 — A finance-specific large language model trained on financial and general data.
- Bailey & López de Prado (2014). The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting, and Non-Normality. *The Journal of Portfolio Management*. https://doi.org/10.3905/jpm.2014.40.5.094 — Adjusts Sharpe ratios for the number of strategies tested.

### Surveys and textbooks

- Dixon, Halperin & Bilokon (2020). *Machine Learning in Finance*. Springer. https://doi.org/10.1007/978-3-030-41068-1 — Textbook on machine learning methods used in finance.

[^finance-label-mask]: Weber et al. (2019). https://arxiv.org/abs/1908.02591 — Describes transaction graph construction, partially available licit and illicit labels, and graph classifiers.

[^finance-trial-max]: Bailey & López de Prado (2014). https://doi.org/10.3905/jpm.2014.40.5.094 — Discusses performance inflation due to multiple strategy trials and non-normal returns.
