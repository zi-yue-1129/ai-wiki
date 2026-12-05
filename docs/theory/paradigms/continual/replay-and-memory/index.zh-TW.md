---
related:
- theory/paradigms/active/index.md
- theory/paradigms/meta-learning/memory-and-model-based/index.md
tags:
  - continual learning
  - experience replay
  - episodic memory
---

# 重播與記憶式持續學習

重播方法保留先前任務的部分資訊，並混入新任務的訓練資料。保存的資訊可以是少量真實舊樣本、能產生偽樣本的生成模型，或由過去梯度推導的限制條件。重播是減少遺忘的重要方法，但需要記憶體或生成器。

## 概觀

典型重播學習器維護記憶緩衝區，保存先前任務的樣本，並混合目前資料與緩衝區中的資料進行訓練。重要設計包括樣本選擇、保存數量，以及將保存樣本用作訓練資料或限制條件。

## 主要方法

- **代表樣本重播**：每個類別保存一定數量的真實樣本，搭配蒸餾損失，例如 iCaRL。
- **梯度限制**：保存樣本，並檢查更新是否增加這些樣本的損失，例如梯度情節記憶。
- **微量情節記憶**：每個任務僅保存少量樣本，使用簡單經驗重播，常能達到與更複雜方法相當的效果。
- **生成式重播**：訓練生成模型產生先前任務的偽樣本，不必儲存真實資料。

## 生成式重播：使用上一階段的快照

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/dgr-snapshot-flow-still.svg" data-motion-src="../../../../assets/concept-animations/dgr-snapshot-flow-motion.svg" data-still-src="../../../../assets/concept-animations/dgr-snapshot-flow-still.svg" width="640" height="360" alt="上一階段的生成器提供重播輸入給舊求解器及目前生成器，舊求解器提供對應目標；真實輸入訓練目前生成器，真實標註配對訓練目前求解器。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/dgr-snapshot-flow-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；示意流程與人工數值，非模型實測結果。


深度生成式重播將舊任務類似輸入的生成與其目標預測分開處理。[^dgr] 在任務 $t$ 的訓練期間，保留上一階段生成器 $G_{t-1}$ 與求解器 $S_{t-1}$ 的固定快照。藍色標記代表 $x'\sim G_{t-1}$ 流向舊求解器及目前生成器；橘色標記代表對應目標 $y'=S_{t-1}(x')$ 流向目前求解器。綠色標記將真實輸入 $x$ 傳給生成器，並將真實標註配對 $(x,y)$ 傳給求解器。

令新任務權重為 $r_t$，求解器的目標函數為

$$
r_t\,\mathbb E_{(x,y)\sim D_t}\ell(S_t(x),y)
+(1-r_t)\,\mathbb E_{x'\sim G_{t-1}}\ell(S_t(x'),S_{t-1}(x')).
$$

目前生成器學習混合輸入分布，求解器則使用真實及重播的輸入與目標配對學習。箭頭表示訓練資料相依性，不代表直接複製參數或規定最佳化器更新的先後順序。重播目標必須對應生成的輸入，而不是目前求解器自己的預測。用生成器取代原始樣本儲存不代表能保證隱私或完整覆蓋舊資料。

## 生成式重播：遞迴任務加權

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/dgr-task-mixture-still.svg" data-motion-src="../../../../assets/concept-animations/dgr-task-mixture-motion.svg" data-still-src="../../../../assets/concept-animations/dgr-task-mixture-still.svg" width="640" height="360" alt="四個任務 A 至 D：新任務權重固定為二分之一時，首個任務權重依序為 100、50、25、12.5%；權重為任務數倒數時則為 100、50、33.3、25%。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/dgr-task-mixture-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；示意流程與人工數值，非模型實測結果。


即使生成器能完美重現上一階段的**混合分布**，也不代表所有舊任務權重相同。假設任務 A 至 D 的識別互斥，每階段新增一個任務，且理想化生成器能精確重現上一階段的訓練分布。令 $w_{i,t}$ 為階段 $t$ 後任務 $i$ 的混合權重：

$$
w_{i,t}=(1-r_t)w_{i,t-1}\quad(i<t),
\qquad w_{t,t}=r_t,\qquad w_{1,1}=1.
$$

上列於 $t\ge2$ 使用 $r_t=1/2$：新增區段占長條的一半，其餘區段按比例縮小。首個任務的權重依序為 1、0.5、0.25、0.125。下列使用 $r_t=1/t$，可經數學歸納法得到所有任務權重皆為 $1/t$。每個新欄位呈現前一欄位分布重新分配的過程，再顯示最終百分比。中間長條寬度為視覺化插值，並非訓練軌跡。

這些是在理想重現及指定混合策略下的人工算例精確權重，而非樣本數、求解器準確率或生成器品質的實測值，也不是通用的最佳重播排程。生成器誤差及有限抽樣可能進一步扭曲混合分布；任務等權無法保證各任務的知識保留程度相同。

## 相關概念

重播類似[主動學習](../../active/index.md)的取樣策略，樣本保留的選擇十分重要。情節記憶也出現在[記憶式元學習](../../meta-learning/memory-and-model-based/index.md)中。相同的資料保存概念亦與[監督式學習](../../supervised/index.md)的泛化討論相關。

## 應用

新增商品類別時維持辨識系統的能力、為新說話者更新語音模型並保留舊說話者的辨識能力，以及保留先前使用者資訊的個人助理。

## 開放問題

保存真實資料涉及隱私與儲存問題，而生成器遺忘時，生成式重播也可能發生分布漂移。最佳記憶選擇規則仍有爭論，小型記憶可能無法涵蓋舊任務的多樣性。

## References

### 開創性論文

- Rebuffi, Kolesnikov, Sperl & Lampert (2017), "iCaRL: incremental classifier and representation learning", CVPR, [arXiv:1611.07725](https://arxiv.org/abs/1611.07725) — 結合代表樣本重播與蒸餾的類別增量學習。
- Lopez-Paz & Ranzato (2017), "Gradient episodic memory for continual learning", NeurIPS, [arXiv:1706.08840](https://arxiv.org/abs/1706.08840) — 以保存樣本限制更新，避免增加舊任務損失。
- Chaudhry et al. (2019), "On tiny episodic memories in continual learning", ICLR, [arXiv:1902.10486](https://arxiv.org/abs/1902.10486) — 說明使用極小情節記憶與簡單重播的基準方法。
- Shin, Lee, Kim & Kim (2017), "Continual learning with deep generative replay", NeurIPS, [arXiv:1705.08690](https://arxiv.org/abs/1705.08690) — 用生成模型產生舊任務的偽樣本，而非保存資料。

### 綜述與教科書

- De Lange et al. (2021), "A continual learning survey: defying forgetting in classification tasks", IEEE TPAMI, [arXiv:1909.08383](https://arxiv.org/abs/1909.08383) — 在共同協定下比較包含重播的持續學習方法。

### 講座與影片

本頁尚無其他項目。

### 文章與文件

本頁尚無其他項目。

## Further reading

- Robins (1995), "Catastrophic forgetting, rehearsal and pseudorehearsal", *Connection Science* 7. https://doi.org/10.1080/09540099550039318 — 提出以網路生成的項目取代保存資料的偽重播。

[^dgr]: Shin, H., Lee, J. K., Kim, J. & Kim, J. (2017). Continual Learning with Deep Generative Replay. NeurIPS. https://arxiv.org/abs/1705.08690 — 第 3.1 節定義上一階段的雙模型與混合訓練目標。
