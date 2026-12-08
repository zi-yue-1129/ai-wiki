---
translation_reviewed: 2026-10-28
related:
- brain-mind/attention-brain-machine
tags:
- neuroscience
- attention
- uncertainty
aliases:
  - Yu & Dayan 2005
  - Uncertainty, neuromodulation, and attention
  - 基於不確定性的神經調節
  - Expected and unexpected uncertainty
  - 預期不確定性與非預期不確定性
---

# 基於不確定性的神經調節（Yu & Dayan, 2005）

Yu 與 Dayan 提出，兩種神經調節物質分別回答關於不確定性的兩個不同問題。乙醯膽鹼訊號一個預測線索已知不可靠；正腎上腺素訊號環境已改變，使舊有預期失效。兩者都會降低大腦對自上而下預期的依賴。

本頁屬於[多巴胺之外的神經調節物質](../index.md)，該頁比較本章中的各種理論。

## 概要

想像一盞燈通常預測獎勵，但有時會錯。學習這盞燈代表什麼應該緩慢而謹慎。現在假設任務規則在沒有預警下改變，剛才可靠的燈現在毫無意義，大腦應該快速更新。兩種情況都涉及不確定性，但需要相反的反應。Yu 與 Dayan 主張大腦把它們區分開，並把各自分配給一種神經調節物質。

## 核心概念

- **線索效度（cue validity）**：線索預測其相關結果的可靠程度。
- **預期不確定性**：在某個情境中，線索與結果關係的已知雜訊所造成的不確定性。
- **非預期不確定性**：代理人未曾預料到的情境改變所造成的不確定性。
- **自上而下的預期**：指導知覺的預測，與自下而上的感覺輸入相對。

## 問題

乙醯膽鹼與正腎上腺素都影響注意力與學習，而在實驗中兩者的效果很難分開。問題在於各自回報的計算變數是什麼。

## 核心想法

作者把知覺視為貝氏推論：大腦結合先前預期與感覺證據，估計正在發生什麼。兩種不確定性需要不同的反應。預期不確定性是某個線索在特定情境中已知不完美時殘留的不確定性，論文提出乙醯膽鹼訊號這一種。非預期不確定性出現於環境以目前模型無法預期的方式改變時，論文提出由正腎上腺素訊號，並認為正腎上腺素會在改變後提升學習。

兩種訊號都會降低自上而下預期相對於自下而上輸入的權重。兩者也會交互作用。乙醯膽鹼設定了由正腎上腺素驅動、用來判斷情境已改變的門檻，這是拮抗的交互作用。兩者也會在每個試次中合作預測下一個目標。

## 方程式或演算法

論文建立了線索效度與情境改變的機率模型。本頁不重現其方程式。一般而言，代理人對線索是否有效、情境是否已改變保有一個信念，每次新觀察都會更新這個信念。預期不確定性高時，對有雜訊線索的信念會變寬，因此一次結果只會小幅移動它。非預期不確定性高時則表示改變很可能發生，因此新結果會被賦予更大的權重。

### 教學動畫：已知雜訊與情境改變

<div class="concept-motion-scroll" tabindex="0" role="region" aria-label="已知雜訊與情境改變">
<img data-source-asset-urls src="../../../assets/concept-animations/yu-dayan-mismatch-evidence-still.svg" data-motion-src="../../../assets/concept-animations/yu-dayan-mismatch-evidence-motion.svg" data-still-src="../../../assets/concept-animations/yu-dayan-mismatch-evidence-still.svg" width="640" alt="對可靠線索與含雜訊線索觀察相同不一致結果，將先驗質量乘上似然後正規化，情境改變的後驗機率分別為 47.1% 與 18.2%。">
</div>

[靜態預覽](../../../assets/concept-animations/yu-dayan-mismatch-evidence-still.svg)

兩側都觀察到相同的不一致結果，且情境改變的先驗機率皆為 0.1。假設改變後出現不一致結果的機率均為 0.8；在穩定情境下，左側可靠線索的不一致機率為 0.1，右側含雜訊線索則為 0.4。將各假說的先驗機率乘上對應似然，得到穩定與改變的未正規化質量 (0.09, 0.08) 與 (0.36, 0.08)。各自除以總和後，情境改變的後驗機率分別為 0.08/0.17 ≈ 47.1% 與 0.08/0.44 ≈ 18.2%。線索本來就有較大雜訊時，相同的不一致結果較不足以支持情境改變。長條在計算階段之間的連續變化僅為視覺插值，不代表後驗機率的連續時間軌跡。此雙假說貝氏算例說明 Yu 與 Dayan（2005）提出的區分，不是原論文完整情境模型或神經調節物質的實測資料。機率皆為教學假設。

在 MkDocs 網站使用 **Play/Pause（播放／暫停）**（聚焦後按 Enter 或空白鍵）；偏好減少動態效果時保留靜態圖。窄螢幕可聚焦圖表區域並水平捲動。GitHub 讀者可開啟上方靜態預覽。原創插圖採用 **CC BY-SA 4.0** 授權。

## 結果

論文沒有提出新的大型資料集。它把自己的模型與既有實驗比較，主要是線索任務與迷宮學習。

- 在線索任務中，效度效應（有效線索相對於無效線索的優勢）會隨膽鹼能操弄而改變：尼古丁使其降低，東莨菪鹼使其升高。模型定性地重現了這一點，即預期不確定性的改變。
- 在迷宮學習中，提高正腎上腺素會加快偵測線索的改變。模型把這與非預期不確定性連結。

論文也提出一種擴展的線索任務，其中線索身分與線索效度都會改變，作為該理論的檢驗。

## 限制

- **定性比較。** 模型只與少數任務的藥理結果比較，吻合程度是定性的。
- **模型構念。** 預期與非預期不確定性無法直接記錄，因此各訊號與其神經調節物質的連結，是從行為與藥物推論而來。
- **再分析。** 論文重新分析已發表的實驗，本身沒有報告新的資料集。
- **後續測量。** 瞳孔相關覺醒的研究（Nassar et al., 2012）顯示，覺醒程度會調節新資料改變信念的強度。它們測量的是代理指標，也沒有直接檢驗乙醯膽鹼與正腎上腺素的分工。

## 連結

- **預測編碼。** 以不確定性加權預測誤差是[預測編碼與自由能](../../predictive-coding/index.md)的核心。本理論描述了神經調節物質可能如何設定這種加權。
- **注意力。** 論文把不確定性視為注意力的驅動因素。見[大腦與機器中的注意力](../../attention-brain-machine/index.md)。
- **Doya 的理論。** [以神經調節實現的元學習（Doya, 2002）](../doya-2002/index.md)把乙醯膽鹼對應到學習率，把正腎上腺素對應到動作隨機性。兩種理論的對應不同，最好一起閱讀。
- **探索。** 由不確定性驅動的探索見強化學習章節的[探索](../../../theory/paradigms/reinforcement-learning/exploration/index.md)頁。

## 應用

- **瞳孔指標。** 人類研究用瞳孔大小測量覺醒以及驅動學習率的變數。Nassar et al.（2012）是把覺醒理論連到行為的例子。
- **AI 中具不確定性意識的學習。** 在偵測到改變後提高學習量，或依估計不確定性縮放更新量的方法，與本模型具有相同的功能邏輯。它們是工程上的選擇，並不是論文理論的實作。

## 開放問題

- **兩種訊號能否分開？** 模型假設乙醯膽鹼與正腎上腺素攜帶不同的不確定性訊號，而兩者的效應在實驗中很難分開。
- **改變偵測如何運作？** 模型假設有一個改變偵測過程會驅動正腎上腺素，而大腦如何實作它並不清楚。
- **模型能否推廣？** 多數檢驗使用線索任務與迷宮，因此它能否延伸到更豐富的自然環境並不清楚。

## 參考文獻

### Seminal papers

- Yu, A. J. & Dayan, P. (2005). Uncertainty, Neuromodulation, and Attention. *Neuron*, 46(4), 681–692. https://doi.org/10.1016/j.neuron.2005.04.026 — 原始論文。提出乙醯膽鹼訊號預期不確定性、正腎上腺素訊號非預期不確定性，並模擬其對注意力與學習的效果。
- Dayan, P. & Yu, A. J. (2006). Phasic norepinephrine: a neural interrupt signal for unexpected events. *Network: Computation in Neural Systems*, 17(4), 335–350. https://doi.org/10.1080/09548980601004024 — 提出相位正腎上腺素是非預期事件的神經中斷訊號。
- Nassar, M. R., Rumsey, K. M., Wilson, R. C., Parikh, K., Heasly, B. & Gold, J. I. (2012). Rational regulation of learning dynamics by pupil-linked arousal systems. *Nature Neuroscience*, 15(7), 1040–1046. https://doi.org/10.1038/nn.3130 — 人類實驗顯示瞳孔相關的覺醒追蹤雜訊過程中可評估的不穩定性，並預測新資料會多大程度地影響信念。

### Surveys and textbooks

- Aston-Jones, G. & Cohen, J. D. (2005). An integrative theory of locus coeruleus-norepinephrine function: adaptive gain and optimal performance. *Annual Review of Neuroscience*. https://doi.org/10.1146/annurev.neuro.28.061604.135709 — 回顧本模型所依賴的正腎上腺素系統，包括其緊張性與相位模式。
- Hasselmo, M. E. (2006). The role of acetylcholine in learning and memory. *Current Opinion in Neurobiology*. https://doi.org/10.1016/j.conb.2006.09.002 — 回顧乙醯膽鹼在學習與記憶中的角色，與本理論中乙醯膽鹼的部分相關。
