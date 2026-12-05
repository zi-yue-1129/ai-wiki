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
- **[Dark Experience Replay（DER / DER++）](der.md)**：重播歷史 logits，並可加入真實標籤監督。

## 水庫抽樣：替換與拒絕

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/reservoir-stream-update-still.svg" data-motion-src="../../../../assets/concept-animations/reservoir-stream-update-motion.svg" data-still-src="../../../../assets/concept-animations/reservoir-stream-update-still.svg" width="640" height="360" alt="容量三的緩衝區起初保存 A、B、C。第四筆抽到二，以 D 替換 B；第五筆抽到五，拒絕 E。最終保存 A、D、C。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/reservoir-stream-update-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意算例，非模型實測結果。

固定容量的水庫抽樣不需事先知道資料流的最終長度，即可均勻抽取目前已到達的樣本。[^reservoir] 先填滿前 $K$ 個槽位，之後在第 $t>K$ 筆到達時，獨立均勻抽取整數 $j\in\{1,\dots,t\}$。若 $j\le K$ 則替換第 $j$ 個槽位，否則捨棄新樣本。即使拒絕樣本，也必須累計到達數。令 $K=3$，動畫固定一組可能的抽樣結果：$t=4$ 時 $j=2$，以 D 替換 B；$t=5$ 時 $j=5$，拒絕 E。最終緩衝區為 A、D、C；這些抽樣結果僅供示意，並非重複隨機試驗。

新樣本的接受機率為 $K/t$；對於每個已保留樣本，條件移除機率為 $1/t$。由歸納法可得每個先前樣本的邊際保留機率為

$$
\frac{K}{t-1}\left(1-\frac1t\right)=\frac Kt.
$$

新樣本的保留機率也為 $K/t$。均勻性針對樣本識別，而非類別或任務。整個水庫是大小為 $K$ 的均勻無放回子集；各樣本的保留指示變數通常並不獨立。

## 水庫抽樣：樣本均勻性與類別平衡

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/reservoir-class-mass-still.svg" data-motion-src="../../../../assets/concept-animations/reservoir-class-mass-motion.svg" data-still-src="../../../../assets/concept-animations/reservoir-class-mass-still.svg" width="640" height="360" alt="資料流從 A、A、B 增長至 A、A、B、A、A、A。B 類別的期望數量從一降為二分之一，保留機率從 100% 降至 50%。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/reservoir-class-mass-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意算例，非模型實測結果。

令 $N_c(t)$ 為前 $t$ 筆樣本中屬於類別 $c$ 的數量。當 $t\ge K$ 時，由期望值的線性性可得

$$
\mathbb E[C_c(t)]=K\frac{N_c(t)}t,
\qquad
\Pr(C_c(t)=0)=\frac{\binom{t-N_c(t)}K}{\binom tK},
$$

其中非 $c$ 類別的樣本不足 $K$ 筆時，分子為零。橘色區段代表 B 類別的期望數量，而非分數個實際儲存樣本。資料流起初為 A、A、B，接著新增三筆 A。令 $K=3$，由於 B 僅有一筆，其期望數量等於保留機率 $3/t$，依序為 1、0.75、0.6、0.5。當已到達六筆樣本時，儘管六筆樣本的邊際保留機率相同，緩衝區仍有 50% 機率完全沒有 B。長條寬度在各離散到達狀態間插值，僅為便於觀察。

水庫抽樣在期望上保留資料流的經驗分布，但不能保證類別數量平衡、各任務保留程度相同，或在給定某個實際緩衝區的條件下得到無偏估計。類別平衡儲存與重播重新加權是不同的策略選擇，可能需要類別標籤及另外定義的訓練目標。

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

## 梯度限制：逐任務投影與平均投影

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/gem-task-projection-still.svg" data-motion-src="../../../../assets/concept-animations/gem-task-projection-motion.svg" data-still-src="../../../../assets/concept-animations/gem-task-projection-still.svg" width="640" height="360" alt="輸入梯度 (-2,1) 移動至同時滿足兩個舊任務限制的最近點 (0,1)，兩個終點內積皆非負。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/gem-task-projection-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。


梯度情節記憶（Gradient Episodic Memory，GEM）使用舊任務記憶樣本損失的梯度 $g_k$，限制目前梯度 $g$。[^gem-projection] 對普通 SGD 更新 $\theta'=\theta-\eta z$，舊任務 $k$ 的一階損失變化為 $-\eta g_k^\top z$。因此 GEM 的局部投影問題為

$$
\min_z \tfrac12\|z-g\|_2^2,\qquad g_k^\top z\geq 0\quad\text{for every old task }k.
$$

二維算例令 $g=(-2,1)$、$g_A=(1,0)$、$g_B=(0,1)$，並寫 $z=(u,v)$。綠色區域是 $u\geq0,\ v\geq0$ 的交集。橘色虛線箭頭為原始梯度，藍色箭頭移動至最近的可行點 $g^*=(0,1)$，兩個內積為 0 與 1。動畫以插值展示投影位移，並非二次規劃求解器的迭代；右側始終顯示終點數值，而非中間值。

這是未加入正向遷移偏置的基本投影。一階限制只針對記憶樣本損失與普通 SGD 方向；有限步長、高階項、動量或缺乏代表性的記憶均可能使實際損失增加。內積為零只代表線性項抵銷。

### 平均梯度情節記憶（A-GEM）

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/agem-average-projection-still.svg" data-motion-src="../../../../assets/concept-animations/agem-average-projection-motion.svg" data-still-src="../../../../assets/concept-animations/agem-average-projection-still.svg" width="640" height="360" alt="相同梯度投影到平均限制邊界 (-1.5,1.5)，任務 A 內積為 -1.5、任務 B 為 1.5，平均為零。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/agem-average-projection-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。


A-GEM 改用從記憶取樣的批次所得到的單一參考梯度 $g_{\rm ref}$，而非分別計算並限制每個舊任務梯度。[^agem-projection] 若 $g^\top g_{\rm ref}<0$ 且 $g_{\rm ref}\ne0$，最近的可行梯度為

$$
g^*=g-\frac{g^\top g_{\rm ref}}{\|g_{\rm ref}\|^2}g_{\rm ref}.
$$

否則無須投影。人工算例採用等權參考梯度 $g_{\rm ref}=(g_A+g_B)/2=(0.5,0.5)$，可行區域擴大為 $u+v\geq0$。同一輸入梯度投影至 $(-1.5,1.5)$。平均內積為零，但與 $g_A$ 的內積為負：任務 A 記憶損失的一階變化為正值 $1.5\eta$，被任務 B 的負值 $-1.5\eta$ 抵銷。動畫展示這個正交位移及終點內積。

A-GEM 減少分別計算舊任務梯度與求解多限制二次規劃的需求。算例只用來呈現較弱的平均限制，並非實證聲稱 A-GEM 必然遺忘較多。實際抽樣的參考梯度不一定對任務等權。

### GEM：有限步長與曲率

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/gem-finite-step-curvature-still.svg" data-motion-src="../../../../assets/concept-animations/gem-finite-step-curvature-motion.svg" data-still-src="../../../../assets/concept-animations/gem-finite-step-curvature-still.svg" width="640" height="360" alt="切線更新離開初始的圓形損失等高線；步長為 1.5 時精確二次損失增量為 1.125，一階預測仍為零。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/gem-finite-step-curvature-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。

GEM 的局部限制是一階近似。[^gem-projection] 考慮人工舊記憶損失 $L_A(\theta)=\frac12(\theta_1^2+\theta_2^2)$，在 $\theta=(1,0)$ 採用可行梯度 $z=(0,1)$，故 $\nabla L_A^\top z=0$。對普通 SGD，精確損失變化為

$$
L_A((1,-\eta))-L_A((1,0))=\frac{\eta^2}{2}.
$$

左側標記沿切線離開初始等高線；右側橘色標記顯示精確增量，綠色一階預測維持零。當 $\eta=1.5$ 時，精確增量為 1.125。動畫掃描同一錨點的一次更新步長，並非連續訓練步驟。對一般二次可微損失，局部二次項為 $\frac{\eta^2}{2}z^\top H_A z$，其正負不一定為正。此反例針對基本局部限制，而非 GEM 知識保留效果的實測結果。

### A-GEM：參考梯度抵銷

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/agem-reference-cancellation-still.svg" data-motion-src="../../../../assets/concept-animations/agem-reference-cancellation-motion.svg" data-still-src="../../../../assets/concept-animations/agem-reference-cancellation-still.svg" width="640" height="360" alt="任務 A 的比例從四分之一增加到四分之三，相反方向的梯度 +1 與 -1 在等權時抵銷；投影後的正梯度於此門檻從零切換為 +1。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/agem-reference-cancellation-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。

對 A-GEM 的抽樣參考梯度形式，[^agem-projection] 考慮純量目前梯度 $g=+1$ 與兩組記憶樣本，其固定平均梯度為 $g_A=+1$、$g_B=-1$。若平均聚合的參考批次中 A 組比例為 $p$，則

$$
g_{\rm ref}=p-(1-p)=2p-1,\qquad
g^*=\begin{cases}0&p<1/2\\1&p\geq 1/2.\end{cases}
$$

藍色及橘色區段寬度代表兩組比例，紫色標記追蹤參考梯度，綠色標記在衝突消失時離散切換。靜態預覽呈現 $p=1/2$ 的精確抵銷：不等式 $g_{\rm ref}z\geq0$ 不再限制方向，最近的可行梯度就是原始梯度。不可除以零平方範數。此時 B 組的一階損失變化為 $+\eta$，即使參考梯度為零。若採用兩個相反梯度的逐任務 GEM 限制，則必須令 $z=0$。這是固定純量反例，不表示抵銷經常發生或極小參考梯度必然應視為零。實際批次比例是離散的；連續比例掃描僅示意加權混合的極限，並非訓練軌跡。

## 相關概念

重播類似[主動學習](../../active/index.md)的取樣策略，樣本保留的選擇十分重要。情節記憶也出現在[記憶式元學習](../../meta-learning/memory-and-model-based/index.md)中。相同的資料保存概念亦與[監督式學習](../../supervised/index.md)的泛化討論相關。

## 應用

新增商品類別時維持辨識系統的能力、為新說話者更新語音模型並保留舊說話者的辨識能力，以及保留先前使用者資訊的個人助理。

## 開放問題

保存真實資料涉及隱私與儲存問題，而生成器遺忘時，生成式重播也可能發生分布漂移。最佳記憶選擇規則仍有爭論，小型記憶可能無法涵蓋舊任務的多樣性。

## References

### 開創性論文

- Vitter, J. S. (1985), *Random sampling with a reservoir*, ACM Transactions on Mathematical Software, https://doi.org/10.1145/3147.3165 — 說明單次掃描的水庫抽樣及更快速的跳過式均勻抽樣演算法。

- Rebuffi, Kolesnikov, Sperl & Lampert (2017), "iCaRL: incremental classifier and representation learning", CVPR, [arXiv:1611.07725](https://arxiv.org/abs/1611.07725) — 結合代表樣本重播與蒸餾的類別增量學習。
- Lopez-Paz & Ranzato (2017), "Gradient episodic memory for continual learning", NeurIPS, [arXiv:1706.08840](https://arxiv.org/abs/1706.08840) — 以保存樣本限制更新，避免增加舊任務損失。
- Chaudhry, Ranzato, Rohrbach & Elhoseiny (2019), *Efficient Lifelong Learning with A-GEM*, ICLR, https://arxiv.org/abs/1812.00420 — 使用取樣記憶的參考梯度取代逐任務梯度限制，降低運算需求。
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

[^gem-projection]: Lopez-Paz & Ranzato (2017), Gradient Episodic Memory for Continual Learning. https://arxiv.org/abs/1706.08840 — 第 3 節說明局部梯度限制與歐氏投影。

[^agem-projection]: Chaudhry et al. (2019), Efficient Lifelong Learning with A-GEM. https://arxiv.org/abs/1812.00420 — 第 4 節推導取樣記憶的參考梯度與投影。

[^reservoir]: NIST Dictionary of Algorithms and Data Structures, *reservoir sampling*. https://xlinux.nist.gov/dads/HTML/reservoirSampling.html — 定義均勻整數抽取、槽位替換及均勻子集性質。
