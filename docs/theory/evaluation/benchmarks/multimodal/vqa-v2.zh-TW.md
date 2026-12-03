---
related:
  - engineering/evaluation
  - reference/datasets
tags:
  - evaluation
  - benchmarks
  - multimodal
---

# VQA v2

VQA v2 是視覺問答基準的平衡版本。視覺問答針對一張影像提出開放式問題，並期待簡短的答案（Antol et al., 2015）。VQA v2 是在發現模型只靠問題文字就能取得高分之後建立的（Goyal et al., 2016）。

## 任務與資料

給定一張影像與一個問題，例如「公車是什麼顏色？」，系統要回傳答案。在 VQA v2 中，每個問題都與兩張答案不同的影像配對，這去除了「直接回答該問題最常見的答案」這種捷徑（Goyal et al., 2016）。

## 協定與指標

每個問題有十個人類答案。官方 VQA 評估逐一留出一個答案，對其餘九個答案計算相符數除以三、上限為一，再平均十個子集合的分數，因此當標註者意見分歧時會給予部分分數（Antol et al., 2015；[官方評估說明](https://visualqa.org/evaluation.html)）。比對前會先做正規化，因此必須說明正規化規則。

### 動態示意：十個留一子集合

<div role="region" tabindex="0" aria-label="可用鍵盤聚焦並水平捲動的教學圖" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/vqa-consensus-leave-one-out-still.svg" data-motion-src="../../../../assets/concept-animations/vqa-consensus-leave-one-out-motion.svg" data-still-src="../../../../assets/concept-animations/vqa-consensus-leave-one-out-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="十個答案中三個與 A 相符，留出相符答案時得三分之二，留出其他答案時得一，平均為 0.9。">
</div>

動畫依序留出一個人類答案。固定預測 A，十個答案中三個相符、七個不相符；留出相符答案後剩兩個相符，得 $2/3$；留出不相符答案後剩三個相符，得 1。長條累積各子集合得分除以十。最終精確分數為 $(3\times 2/3+7\times1)/10=0.9$，而非 1。一般而言，若十個正規化答案中有 $m$ 個相符，則對 $m$ 個留出相符答案的情形計算 $\min(1,(m-1)/3)$，對 $10-m$ 個留出不相符答案的情形計算 $\min(1,m/3)$，再取平均（省略空群組）。答案為人工示意，非模型實測。 網站可用播放／暫停按鈕（Enter／Space）；窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/vqa-consensus-leave-one-out-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/vqa-consensus-leave-one-out-motion.svg). *原創教學圖, CC BY-SA 4.0.*

## 它能說明什麼

平衡資料降低了依賴語言先驗的模型分數，也使影像理解成為取得好表現的必要條件（Goyal et al., 2016）。它是檢驗模型是否真的使用影像的標準測試。

## 限制

- **短答案。** 回答只有一個或幾個詞，因此基準不測試解釋或多步驟推理。
- **標註者一致性。** 人類答案分歧時，分數反映的是共識規則與模型同樣多。
- **飽和。** 近期的多模態系統分數已很高，因此差異需要區間。

## 相關

- [MMMU](mmmu.md) 測試影像上的大學程度推理，而非簡短的事實答案。
- [ImageNet](../vision/imagenet.md) 是通常最先用來評估視覺編碼器的分類基準。
- [多模態家族概述](index.md) 比較此領域的基準。

## 參考文獻

### 開創性論文

- Goyal, Y. et al. (2016). *Making the V in VQA Matter: Elevating the Role of Image Understanding in Visual Question Answering*. arXiv. https://arxiv.org/abs/1612.00837 — 介紹平衡資料集，以及語言先驗使分數膨脹的證據。
- Antol, S. et al. (2015). *VQA: Visual Question Answering*. arXiv. https://arxiv.org/abs/1505.00468 — 定義開放式任務、資料集與以共識為基礎的準確率。

### 文章與文件

- Yue, X. et al. (2023). *MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning Benchmark for Expert AGI*. arXiv. https://arxiv.org/abs/2311.16502 — 承接 VQA 測試推理能力的較困難多模態基準。
- He, K. et al. (2015). *Deep Residual Learning for Image Recognition*. arXiv. https://arxiv.org/abs/1512.03385 — 殘差網路，是視覺問答中常見的影像編碼器。

### 補充來源

- Recht, B. et al. (2019). *Do ImageNet Classifiers Generalize to ImageNet?* arXiv. https://arxiv.org/abs/1902.10811 — 顯示重新蒐集的測試集能揭露對原始蒐集方式的適配程度。
