---
translation_reviewed: 2026-10-28
related:
- brain-mind/snn-neuromorphic
- brain-mind/neuroscience
tags:
- neuroscience
- spiking neural networks
- neuron models
aliases:
  - 漏電積分發放模型
  - Leaky integrate-and-fire
  - LIF
---

# 漏電積分發放模型（LIF）

漏電積分發放（leaky integrate-and-fire，LIF）神經元，是最簡單、仍能捕捉神經元放電核心的脈衝模型。膜電位累積輸入電流、緩慢地向靜息電位洩漏，並在達到閾值時發出脈衝、隨後重設。它是脈衝網路的主力模型：夠簡單，能大規模模擬，同時仍能重現脈衝的時間。

本頁屬於[計算神經科學](../index.md)。它詳細說明一種神經元模型。

## 概述

真實神經元透過離子通道的動力學產生動作電位，[Hodgkin–Huxley 模型](../hodgkin-huxley/index.md)詳細描述了這個過程。多數網路研究並不需要這麼細的層次。LIF 模型只保留電位、洩漏與閾值，並把脈衝視為事件。這使它能快速用於大型網路與神經形態硬體，代價是失去脈衝的形狀。

## 核心概念

- **膜電位（membrane voltage）**：神經元膜兩側的電位，隨輸入上升，並朝靜息值衰減。
- **洩漏（leak）**：在兩次輸入之間，電位朝靜息值的衰減。
- **閾值（threshold）**：神經元發出脈衝的電位。
- **重設（reset）**：脈衝後電位回到較低的值，之後神經元才能再度放電。
- **不應期（refractory period）**：脈衝後的一小段時間，神經元在此期間不會反應，基本模型中常會加入此項。

## 問題

神經元以放電回應輸入，而脈衝的時間攜帶資訊。描述此過程的模型，需要捕捉閾值與洩漏，又不能付出完整離子通道模型的代價，才能模擬大量神經元組成的網路。

## 核心想法

把神經元視為漏電電容器。輸入電流為它充電，洩漏使它放電；當電位達到閾值時，模型記錄一次脈衝，並把電位重設。此模型是 Hodgkin–Huxley 圖像的簡化：它省略了塑造脈衝形狀的離子電流，只保留決定脈衝何時發生的積分與閾值。

## 方程式或演算法

膜電位 \(V\) 遵循

\[
\tau_m \frac{dV}{dt} = -(V - V_{rest}) + R\,I(t), \qquad V \geq V_{th} \;\Rightarrow\; \text{spike},\; V \leftarrow V_{reset}
\]

其中 \(\tau_m\) 為膜時間常數，\(R\) 為膜電阻，\(I(t)\) 為輸入電流，\(V_{rest}\)、\(V_{th}\) 與 \(V_{reset}\) 分別為靜息、閾值與重設電位。模擬時，此方程以小的時間步長積分，每當跨越閾值就記錄一次脈衝。

### 動態示意：時間加總

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/lif-temporal-summation-still.svg" data-motion-src="../../../assets/concept-animations/lif-temporal-summation-motion.svg" data-still-src="../../../assets/concept-animations/lif-temporal-summation-still.svg" alt="兩個相同大小的輸入脈衝具有不同間隔；間隔短的一組達到閾值並重設，間隔長的一組則低於閾值。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創動態教學圖，CC BY-SA 4.0。* MkDocs 提供播放／暫停（Enter 或空白鍵）；可聚焦外框後用左右方向鍵捲動，或在窄螢幕左右滑動。 [GitHub 靜態預覽](../../../assets/concept-animations/lif-temporal-summation-still.svg).

母主題的 LIF 動畫已介紹放電與重設機制，本圖則以相同的兩次輸入事件隔離**時序**的影響。設定正規化靜息與重設電位為 0、閾值為 1，橫軸為以膜時間常數表示的時間（t / tau）。每個理想化輸入事件增加 0.65；事件之間的電位以指數衰減，乘上 exp(−間隔 / tau)。間隔短的一組在時間 0.5 與 1 輸入，第二次輸入後、套用閾值規則前的電位為 0.65 exp(−0.5) + 0.65 ≈ 1.044；間隔長的一組在 0.5 與 2.5 輸入，對應電位為 0.65 exp(−2) + 0.65 ≈ 0.738。只有前者放電。圖中跨閾值的跳躍畫至閾值後立即重設為零；灰色短線表示預定的輸入時間，橘色三角形表示輸出脈衝事件，而非動作電位波形。

### 動態示意：恆定輸入與重複放電

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/lif-constant-drive-still.svg" data-motion-src="../../../assets/concept-animations/lif-constant-drive-motion.svg" data-still-src="../../../assets/concept-animations/lif-constant-drive-still.svg" alt="恆定驅動量 0.8 時電位趨近低於閾值的穩態；驅動量 2 時電位四次跨越閾值並重設。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創動態教學圖，CC BY-SA 4.0。* MkDocs 提供播放／暫停（Enter 或空白鍵）；可聚焦外框後用左右方向鍵捲動，或在窄螢幕左右滑動。 [GitHub 靜態預覽](../../../assets/concept-animations/lif-constant-drive-still.svg).

若正規化恆定驅動量為 d（不放電時會趨近的穩態電位），自重設開始的電位軌跡為 v = d(1 − exp(−t / tau))。驅動量 0.8 時電位趨近 0.8 而不放電；驅動量 2 時經過 tau ln(2) 達到閾值，接著重設並重複。在三個膜時間常數內，共於正規化時間約 0.693、1.386、2.079、2.773 放電四次。不考慮絕對不應期時，此超閾值條件的穩態放電率為 1 / (tau ln(2))；若存在非零不應期，則每次放電間隔會延長。

兩張圖均為使用正規化單位的人工解析算例，**並非生理實測或擬合參數**。參見參考文獻中 Gerstner et al.（2014）第 1.3 節的被動膜動力學、短脈衝與恆定電流跨閾值機制。移動游標依時間揭露預先計算的電位軌跡，動畫播放時間並非物理時間尺度。

## 結果

此模型的放電行為已有充分建立。在恆定輸入下，它的放電率隨高於閾值的輸入強度而上升，這捕捉了神經元的基本放電率行為。它的脈衝時間，是神經元如何以時間編碼輸入的一個有用（雖然簡化的）描述。其優點在於計算：LIF 網路可以大規模模擬，這也是多數脈衝網路研究的基礎。

## 限制

- **沒有脈衝形狀。**脈衝是事件，因此模型不描述離子通道、脈衝寬度或後超極化。
- **樹突被簡化。**每個神經元都是一個點，因此模型無法表示詳細模型中的非線性樹突運算。
- **參數固定。**標準 LIF 神經元不會調整閾值或洩漏，因此某些任務需要適應性變體，如適應性 LIF。

## 與其他主題的關聯

- **Hodgkin–Huxley 模型**：LIF 所簡化的詳細模型。見 [Hodgkin–Huxley](../hodgkin-huxley/index.md)。
- **脈衝神經網路**：LIF 神經元是脈衝網路常用的單元；訓練它們的學習規則見[脈衝神經網路與神經形態運算](../../snn-neuromorphic/index.md)，包括[脈衝時序依賴可塑性](../../snn-neuromorphic/stdp/index.md)。
- **母主題**：[計算神經科學](../index.md)。

## 應用

- **神經形態硬體**：許多晶片實作 LIF 類神經元，因為此模型計算成本低，且天生為事件驅動。
- **網路模型**：大型皮質迴路模擬通常以 LIF 神經元作為單元。

## 開放問題

- **網路需要多少細節？**詳細神經元的哪些特徵對網路功能重要，仍是開放問題，而這決定了 LIF 何時足夠。
- **如何加入適應性？**適應性變體改善了時間處理，但如何把適應性與學習結合，仍在探索中。

## 參考文獻

### 開創性論文

- Abbott, L. F.（1999）。Lapicque's introduction of the integrate-and-fire model neuron (1907). *Brain Research Bulletin*。https://doi.org/10.1016/S0361-9230(99)00161-6 — Lapicque 1907 年積分發放模型的歷史回顧，是 LIF 神經元的起源。
- Burkitt, A. N.（2006）。A review of the integrate-and-fire neuron model: I. Homogeneous synaptic input. *Biological Cybernetics*。https://doi.org/10.1007/s00422-006-0082-8 — 回顧積分發放模型在恆定與波動突觸輸入下的行為。
- Izhikevich, E. M.（2003）。Simple model of spiking neurons. *IEEE Transactions on Neural Networks*。https://doi.org/10.1109/TNN.2003.820440 — 比較簡單的脈衝模型，包括積分發放族，並說明哪些能重現皮質神經元的放電型態。

### 綜述與教科書

- Gerstner, W., Kistler, W. M., Naud, R. & Paninski, L.（2014）。*Neuronal Dynamics*。Cambridge University Press。https://neuronaldynamics.epfl.ch/ — 免費線上教科書，其中有關於積分發放神經元及其變體的章節。
- Hodgkin, A. L. & Huxley, A. F.（1952）。A quantitative description of membrane current and its application to conduction and excitation in nerve. *The Journal of Physiology*。https://doi.org/10.1113/jphysiol.1952.sp004764 — LIF 神經元所簡化的詳細電導模型。
