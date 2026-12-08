---
status: complete
last_reviewed: 2026-10-28
tags:
- motor control
- internal models
- prediction
- neuroscience
aliases:
  - 內部前向模型
  - 前向模型
  - Internal forward model
  - Forward model
  - Efference copy
---

# Internal forward models (Kawato 1987; Wolpert, Ghahramani & Jordan 1995)

An internal forward model is a learned mapping, inside the nervous system, from a motor command and the current state of the body to the predicted next state. The brain can use such a prediction to act before delayed sensory feedback arrives, and to tell its own sensations apart from changes in the world. It is a long-standing idea in motor control, and it is also a basic component of model-based reinforcement learning.

This page is part of [Motor Control and the Cerebellum](../index.md). It covers one method in detail. Its relation to the other two methods is on the chapter overview.

## Overview

Suppose you move your hand and the world bumps it. The sensory signal arrives a fraction of a second after the event, and by then the next command has to be issued. A controller that only reacts to feedback would always be late. The forward-model idea is that the brain keeps a running prediction of what its movement will do, and corrects that prediction when the real feedback arrives.

## Problem

Motor control faces delays, noise and changing dynamics. Feedback from the eyes and skin takes time to reach the brain, so a controller that depends on it alone cannot make fast corrections. The brain must also infer the current state of the arm, such as its position and velocity, when sensors are noisy. The question is how the nervous system can plan and correct movement with these limits, and whether it represents the consequences of its own commands internally.

## Core idea

The central proposal is that the nervous system contains two complementary learned mappings. A forward model predicts the next sensory state from the current state and the outgoing command. An inverse model, which acts as the controller, produces a command that would bring about a desired state. The forward model's prediction is available immediately, so it can be combined with delayed feedback to give a better estimate of the current state.

Kawato, Furukawa and Suzuki (1987) proposed a hierarchical network for the control and learning of voluntary movement, in which dynamics and inverse-dynamics models are learned through practice. They tested it in computer simulations with a robotic manipulator. Wolpert, Ghahramani and Jordan (1995) propose an internal model for sensorimotor integration, in which predicted and sensed information are combined to estimate the state of the body.

## Equation or algorithm

A forward model predicts the next state from the current state and command:

$$
\hat{x}_{t+1} = f(x_t, u_t)
$$

The predicted state is then corrected when feedback arrives. In the linear case this is the update used by a Kalman filter:

$$
\hat{x}_{t+1} \leftarrow \hat{x}_{t+1} + K\,(y_{t+1} - \hat{y}_{t+1})
$$

Here \(y_{t+1}\) is the observed sensory feedback, \(\hat{y}_{t+1}\) is the predicted feedback, and \(K\) is a gain that sets how much the error changes the estimate. The forward model supplies the prediction. The gain sets how much the controller trusts the feedback relative to the prediction.

Learning is often described as error-driven. The mismatch between predicted and actual sensory feedback is used to adjust the forward model.

### Worked motion: prediction, delayed feedback, and correction

<img data-source-asset-urls src="../../../assets/concept-animations/forward-prediction-correction-still.svg" data-motion-src="../../../assets/concept-animations/forward-prediction-correction-motion.svg" data-still-src="../../../assets/concept-animations/forward-prediction-correction-still.svg" alt="Static overview of forward-model predicted state, delayed sensory feedback, and corrected estimate">

*Original instructional illustration (CC BY-SA 4.0).* On MkDocs, the static GitHub preview becomes a **12-second continuous animation** with Play/Pause, keyboard operation and reduced-motion support. The blue prediction advances before the orange delayed observation appears; the teal corrected estimate then moves partway toward the observation. [View the animated SVG directly](../../../assets/concept-animations/forward-prediction-correction-motion.svg).

For the deliberately **one-dimensional, illustrative** example, a prediction of 0.60 and an observation of 0.90 produce a sensory prediction error of +0.30. With scalar gain \(K=0.50\), the corrected estimate is \(0.60+0.50(0.90-0.60)=0.75\). These values are **not human neural recordings or estimates of physiological gain**. The diagram isolates the measurement-update step rather than the entire recurrent motor controller. This is consistent with the state-estimation framework discussed by Wolpert, Ghahramani and Jordan (1995), already cited below.

Focus the figure viewport with Tab, then use Left/Right to scroll; playback controls remain visible. Results hold until the whole demonstration restarts, rather than depicting the reset as another feedback correction.Top value cards and dashed guides are fixed summary references, not evidence that the observation has already arrived. Marker interpolation progressively reveals one algebraic update; it is not a simulation of a delay compensator or iterative filter.

### Worked motion: Prediction-error learning across trials

<img data-source-asset-urls src="../../../assets/concept-animations/forward-error-learning-still.svg" data-motion-src="../../../assets/concept-animations/forward-error-learning-motion.svg" data-still-src="../../../assets/concept-animations/forward-error-learning-still.svg" alt="Blue prediction rises from zero to 0.5, 0.75 and 0.875 as the dashed error to target one shrinks.">

*Original instructional illustration (CC BY-SA 4.0).* GitHub shows the completed static preview; MkDocs provides a 10-second continuous animation with Play/Pause, keyboard and reduced-motion support. Focus the figure viewport with Tab and use Left/Right to scroll. [View the animated SVG directly](../../../assets/concept-animations/forward-error-learning-motion.svg).

Unlike the preceding measurement correction, this example changes a model parameter across trials. Let a scalar forward model predict `y_hat = w u` with repeated command `u = 1`, observed consequence `y = 1`, initial `w = 0`, and squared loss `L = (y_hat − y)^2 / 2`. Gradient descent with learning rate 0.5 gives `w_next = w + 0.5 (1 − w)`. The three predictions are 0.5, 0.75 and 0.875; the remaining errors are 0.5, 0.25 and 0.125. The blue points are the discrete updates; the connecting lines reveal them progressively, not additional observations. The orange guides mark the remaining prediction errors. Shadmehr, Smith and Krakauer (2010), cited below, review sensory prediction error-driven motor adaptation. This is a schematic supervised-learning calculation, not their fitted adaptation model, a physiological measurement, or a claim that the brain implements gradient descent.

### Worked motion: Delayed observation and command replay

<img data-source-asset-urls src="../../../assets/concept-animations/forward-delayed-replay-still.svg" data-motion-src="../../../assets/concept-animations/forward-delayed-replay-motion.svg" data-still-src="../../../assets/concept-animations/forward-delayed-replay-still.svg" alt="An observation of 0.5 for time zero arrives at time two; replaying the two stored unit commands corrects the latest estimate from 2 to 2.5.">

*Original instructional illustration (CC BY-SA 4.0).* GitHub shows the completed static preview; MkDocs provides a 10-second continuous animation with Play/Pause, keyboard operation and reduced-motion support. Focus the figure viewport with Tab, then scroll with Left/Right. [View the animated SVG directly](../../../assets/concept-animations/forward-delayed-replay-motion.svg).

The previous measurement-update illustration uses a matched prediction and observation. A genuinely late observation must instead be associated with its own timestamp. For a schematic deterministic system `x_next = x + u`, start with an estimate of zero and save the two already executed commands (+1, +1); the predicted states at times 0, 1 and 2 are (0, 1, 2). At time 2 an exact observation of the state at time 0 arrives with value 0.5. Replace the historical estimate with 0.5 (equivalent to unit gain in this scalar example), then recompute the predictions using the saved commands: (0.5, 1.5, 2.5). The orange dashed arrow identifies the measurement timestamp, and the green segments reveal the recomputation; the commands are replayed in the model, not physically executed again. Treating 0.5 as a current observation would incorrectly pull the estimate backward. With noisy measurements or uncertain dynamics, gains, covariances and intervening observations also matter. This is an illustrative delayed-measurement calculation, not an empirical result or a reconstruction of the biological algorithm.

### Worked motion: Non-unique inverse commands

<img data-source-asset-urls src="../../../assets/concept-animations/inverse-command-redundancy-still.svg" data-motion-src="../../../assets/concept-animations/inverse-command-redundancy-motion.svg" data-still-src="../../../assets/concept-animations/inverse-command-redundancy-still.svg" alt="A point moves along the line u1 plus u2 equals one while command bars trade magnitude and squared effort reaches its minimum at equal sharing.">

*Original instructional illustration (CC BY-SA 4.0).* GitHub shows the completed static preview; MkDocs provides a 10-second continuous animation with Play/Pause, keyboard operation and reduced-motion support. Focus the figure viewport with Tab, then scroll with Left/Right. [View the animated SVG directly](../../../assets/concept-animations/inverse-command-redundancy-motion.svg).

A forward mapping need not have a unique inverse. Suppose two nonnegative scalar actuators have the same unit effect, so the output displacement is `y = u1 + u2`, and the desired displacement is 1. All pairs on the blue line from (0, 1) to (1, 0) achieve that goal; their differences lie in the null space of the forward mapping. If effort is `J = u1^2 + u2^2`, substituting `u2 = 1 − u1` gives `J = 2(u1 − 0.5)^2 + 0.5`. The equal split (0.5, 0.5) is the unique minimum for this cost; either endpoint costs 1. The moving marker and synchronized bars compare feasible commands, not successive learning updates or an optimization trajectory. The effort bar uses sampled interpolation of the quadratic function. Real inverse dynamics may involve nonlinearities, asymmetric actuator costs, and constraints; these are schematic numbers, not measured muscle activity. This example connects the distinction between forward and inverse models above to the redundancy discussed in the [optimal feedback control](../optimal-feedback-control/index.md) page.

## Results

The experimental evidence for forward models is indirect. The forward model is not observed directly, so its existence is inferred from behaviour. Wolpert, Ghahramani and Jordan (1995) argue for an internal model of sensorimotor integration, and Wolpert, Miall and Kawato (1998) review internal models in the cerebellum.

## Limitations

- **Indirect evidence.** A forward model is inferred from behaviour and from the way errors spread, not read off a neuron. Other explanations of the same data are possible.
- **Form of the model is unclear.** It is not settled whether the brain learns an exact model of the body or an approximate one that works only in the situations it has been trained on.
- **Where the model is stored is uncertain.** The cerebellum is a leading candidate. [Cerebellar Supervised Learning](../marr-albus-ito/index.md) describes Ito's hypothesis (Ito, 2008) that the cerebellum encodes such models. Other regions may share the role.
- **Prediction and adaptation are linked.** Shadmehr, Smith and Krakauer (2010) review evidence that forward models remain calibrated through motor adaptation, which is driven by sensory prediction errors.

## Connections

- **Optimal control.** Optimal feedback control needs an estimate of the body's state, which the forward model supplies. See [Optimal Feedback Control](../optimal-feedback-control/index.md).
- **Cerebellum.** The cerebellum is proposed to learn internal models, which links this page to [Cerebellar Supervised Learning](../marr-albus-ito/index.md).
- **World models and model-based RL.** A learned model of the environment that predicts the outcome of actions is the AI counterpart of a forward model. See [World Models](../../../theory/models/world-models/index.md) and [Model-Based vs Model-Free Control](../../decision-reward/model-based-vs-model-free/index.md).

## Applications

- **Robotics.** State estimation that combines a dynamics prediction with delayed sensors is standard in robot control. See [Robotics](../../../applications/robotics/index.md).
- **Model-based reinforcement learning.** Agents that learn a forward model of the environment and plan with it apply the same idea; see [Reinforcement Learning](../../../theory/paradigms/reinforcement-learning/index.md).

## Open questions

- **Where are forward models learned and kept?** The cerebellum is a candidate, but the full network is not mapped.
- **Are forward models exact or approximate?** Whether the brain's models are general or tied to particular tasks is debated.
- **Are perception and action served by the same models?** The same prediction may support both, but the evidence for a shared model is still being studied.

## References

### Seminal papers

- Kawato, M., Furukawa, K. & Suzuki, R. (1987). A hierarchical neural-network model for control and learning of voluntary movement. *Biological Cybernetics*, 57(3), 169–185. https://doi.org/10.1007/BF00364149 — Proposes a hierarchical network in which dynamics and inverse-dynamics models are learned through practice, tested in simulation with a robotic manipulator.
- Wolpert, D. M., Ghahramani, Z. & Jordan, M. I. (1995). An internal model for sensorimotor integration. *Science*, 269(5232), 1880–1882. https://doi.org/10.1126/science.7569931 — Proposes an internal model for sensorimotor integration, combining predicted and sensed information.

### Surveys and textbooks

- Ito, M. (2008). Control of mental activities by internal models in the cerebellum. *Nature Reviews Neuroscience*, 9(4), 304–313. https://doi.org/10.1038/nrn2332 — Reviews the proposal that the cerebellum holds internal models, the basis of the Ito hypothesis discussed above.
- Wolpert, D. M., Miall, R. C. & Kawato, M. (1998). Internal models in the cerebellum. *Trends in Cognitive Sciences*, 2(9), 338–347. https://doi.org/10.1016/S1364-6613(98)01221-2 — Reviews internal models in the cerebellum.
- Kawato, M. (1999). Internal models for motor control and trajectory planning. *Current Opinion in Neurobiology*, 9(6), 718–727. https://doi.org/10.1016/S0959-4388(99)00028-8 — Discusses internal models for motor control and trajectory planning.
- Shadmehr, R., Smith, M. A. & Krakauer, J. W. (2010). Error correction, sensory prediction, and adaptation in motor control. *Annual Review of Neuroscience*, 33, 89–108. https://doi.org/10.1146/annurev-neuro-060909-153135 — Reviews evidence that forward models stay calibrated through motor adaptation driven by sensory prediction errors.
