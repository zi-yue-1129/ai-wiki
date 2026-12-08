---
status: complete
last_reviewed: 2026-10-28
---

# 以神經控制的手臂進行伸手與抓取（Hochberg 等人，2012）

解碼器把植入電極記錄到的運動皮質活動，轉為機械手臂的動作；兩位長期四肢癱瘓的受試者以此伸手並抓取物體。

## 概覽

脊髓損傷、腦幹中風，以及漸凍症（amyotrophic lateral sclerosis，ALS）等運動神經元疾病，可能使人無法移動四肢，而大腦的大部分仍然完好。運動皮質是大腦皮質中負責規劃並發出運動指令的區域，即使神經通往肌肉的路徑已被切斷，它仍可能持續產生這些指令。**腦機介面**（brain-computer interface，BCI）嘗試直接讀取這些指令，改由它們驅動裝置。[腦機介面概覽](../index.md)說明了記錄方式與這個領域的歷史。

本頁介紹一項里程碑式的研究。Hochberg 等人顯示，長期四肢癱瘓者能以自己運動皮質的訊號，控制一支多關節的機械手臂，並用它伸手與抓取物體。這項研究屬於可行性驗證：它檢驗的是此方法在人身上究竟能否運作，而不是它是否已能日常使用。

## 關鍵概念

- **四肢癱瘓**（tetraplegia）：四肢、通常包括軀幹都無法活動的麻痺，最常見於頸段脊髓損傷之後。
- **運動皮質**（motor cortex）：大腦皮質中規劃並發出自主運動指令的區域。參見[神經科學基礎](../../neuroscience/index.md)。
- **微電極陣列**（microelectrode array）：植入的小型晶片，上面有許多電極，用來記錄鄰近神經元的活動。
- **脈衝活動**（spiking activity）：神經元發出的短暫電脈衝，即動作電位。在短時間窗口中計算脈衝數，就能得到電腦可用的訊號。
- **解碼器**（decoder）：把記錄到的神經活動對應到控制訊號（例如手臂速度或位置）的數學映射。
- **閉環**（closed loop）：使用者能看到解碼後動作的結果，並據此調整下一次的嘗試。

## 問題

一位癱瘓多年的人，能否用自己運動皮質的訊號，控制一支能伸手與抓取物體的機械手臂？

這個問題包含三個部分。第一，多關節的機械手臂在三維空間中運動，解碼器必須同時控制數個自由度，而不只是控制單一指標。第二，記錄來自有限數量的神經元，訊號既有雜訊又不完整，解碼器必須盡量從中取得資訊。第三，手臂必須控制得夠好，才能完成人真正想做的事，例如把飲料送到嘴邊。

## 核心想法

Hochberg 等人在兩位長期四肢癱瘓的受試者身上，記錄運動皮質神經元的訊號。解碼器把這些訊號轉為機械手臂的指令。受試者接著用這支手臂在寬廣的三維空間中運動，其中一位還用它從瓶中喝水。簡單來說，原本驅動本人四肢的神經活動，被改道去驅動外部裝置。

論文摘要指出，機械手臂的伸手與抓取比健康人的動作慢，也比較不精準。論文主張的是：少量的神經取樣就足以支撐複雜裝置的有用控制。這是關於可行性與控制類型的主張，而不是關於速度的主張。

## 方程式或演算法

論文的確切解碼器寫在方法部分，本頁沒有重現。這類解碼器的一般做法，是從神經活動迴歸到動作。作為示意，線性解碼器可用每個時間窗口內的脈衝數，預測手臂的速度：

$$\mathbf{v}_t = W\,\mathbf{x}_t + \mathbf{b}$$

其中 $\mathbf{x}_t$ 是時間窗口 $t$ 內所有記錄神經元的脈衝數向量，$\mathbf{v}_t$ 是指令的手臂速度，而 $W$ 與 $\mathbf{b}$ 是由記錄資料擬合出的參數。流程如下：

1. 在受試者嘗試動作時，記錄運動皮質神經元的脈衝活動。
2. 在短時間窗口中計算脈衝數，為每個窗口建立特徵向量 $\mathbf{x}_t$。
3. 擬合解碼器參數，使解碼出的速度與受試者想做的動作相符。
4. 把解碼器用在機械手臂上，讓受試者看到每次動作的結果，並持續調整嘗試。

第 4 步使系統成為閉環：受試者對手臂的觀察，本身就是控制的一部分。

### 視覺直覺：從脈衝計數到末端速度

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學圖" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/bci-binned-velocity-still.svg" data-motion-src="../../../assets/concept-animations/bci-binned-velocity-motion.svg" data-still-src="../../../assets/concept-animations/bci-binned-velocity-still.svg" alt="三個已完成的時間分箱包含脈衝計數 (3, 1)、(1, 3) 與 (2, 2)，解碼後的速度使二維末端從 (0, 0) 移至 (0, 3)。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* 此固定線性解碼器的示意算例，以兩個脈衝計數之差的一半作為水平速度、總和的四分之一作為垂直速度。三個已完成的時間分箱計數依序為 (3, 1)、(1, 3) 與 (2, 2)，得到速度 (1, 1)、(−1, 1) 與 (0, 1)。假設每次命令持續一個時間單位，初始位置為 (0, 0)，逐次積分速度得到 (1, 1)、(0, 2) 與 (0, 3)。每個醒目標示的分箱提供下一段移動的命令，移動標記代表解碼後的末端位置，並非實體肢體的模擬。計數、係數及位置皆為示意數值，不是受試者實測資料。Hochberg 等人（2012）實際使用卡爾曼濾波器解碼末端速度，並另行解碼手部抓握狀態；此簡化解碼器只隔離計數轉速度及積分步驟，不重現完整閉迴路系統、抓握狀態或濾波器校準。

在 MkDocs 使用播放／暫停控制（Enter 或空白鍵）；將焦點移至圖示區域後可用方向鍵捲動，窄螢幕也可水平滑動。[GitHub 靜態預覽](../../../assets/concept-animations/bci-binned-velocity-still.svg) 不需播放動畫即可查看完整算例。

### 分開解碼伸手與抓握指令

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學圖" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/bci-separate-grasp-state-still.svg" data-motion-src="../../../assets/concept-animations/bci-separate-grasp-state-motion.svg" data-still-src="../../../assets/concept-animations/bci-separate-grasp-state-still.svg" alt="示意夾爪在張開時移向物體，停止位移後閉合；兩條獨立時間軸標示速度與手部狀態指令的轉換。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* Hochberg 等人（2012，Methods，Hand velocity and grasp filters）以卡爾曼濾波器解碼末端速度，並對前 300 毫秒累積的閾值穿越計數使用線性判別分析，另行解碼手部狀態。此示意動畫區分兩種輸出：張開的夾爪移向物體，速度指令歸零，接著抓握指令使夾爪閉合而末端位置不變。原研究平行解碼這兩種輸出；圖中順序只是一項示意任務，並不代表解碼器必須依序執行。原研究也在解碼出抓握時重設卡爾曼先驗，並在 DEKA 機械臂抓握期間暫停三維速度指令。動畫的時序、幾何及位置皆為示意，而非受試者實測資料，亦不是機械臂動力學或分類器模擬。

在 MkDocs 使用播放／暫停控制（Enter 或空白鍵）；減少動態效果偏好會保留靜態圖。將焦點移至圖示區域後可用方向鍵捲動，窄螢幕也可水平滑動。[GitHub 靜態預覽](../../../assets/concept-animations/bci-separate-grasp-state-still.svg) 不需播放動畫即可查看完整算例。

## 結果

依論文摘要，兩位長期四肢癱瘓的受試者能控制機械手臂，在寬廣的三維空間中運動。其中一位的植入已有數年，他用這支手臂從瓶中喝水。機械手臂的伸手與抓取，比健康受試者的動作慢，也比較不精準。

因此，論文的主要結果屬於定性結論：少量運動皮質神經元的取樣，就能讓癱瘓者對複雜裝置取得有用的多維控制。除上述定性敘述外，本頁不給出數字，因為撰寫本版時尚未讀取論文中的數據。

## 限制

- **只有兩位受試者。** 結果顯示此方法在這些人身上可以運作，但對各式各樣的四肢癱瘓者，所能說明的範圍有限。
- **速度與精準度。** 手臂的運動比自然肢體慢，也比較不準，因此這項裝置尚不能取代日常動作。
- **長期使用。** 本頁所讀的資料並未說明植入陣列能維持多久的可用訊號，也未說明解碼器多久需要重新校正。
- **解碼器的範圍。** 由於本頁未重現論文的解碼器細節，上方的一般做法應視為方法的示意，而非研究中使用的確切方法。

## 主要方法

- [言語神經義肢（Willett 等人，2023）](../speech-neuroprosthesis/index.md)：記錄的是同類的皮質內訊號，但解碼的是嘗試說話的內容，並以語言模型把解碼出的聲音轉為文字。
- 由 ECoG 合成語音（Anumanchipalli、Chartier 與 Chang，2019）：使用放在皮質表面的電極而非穿透式陣列，解碼的是語音聲音，而不是控制肢體。
- 非侵入式 BCI，例如 EEG 與近紅外光譜：不需手術，但訊號較不精準，如 Chaudhary 等人（2016）的綜述所述。

## 連結

- 母頁：[腦機介面與神經解碼](../index.md)
- 同一主題的另一方法：[言語神經義肢](../speech-neuroprosthesis/index.md)
- [神經科學基礎](../../neuroscience/index.md)：運動皮質以及陣列所記錄的脈衝神經元。
- [計算神經科學](../../computational-neuroscience/index.md)：神經編碼，即脈衝的型態攜帶了運動資訊，而解碼器正依賴這點。
- [神經影像與記錄方法](../../neuroimaging-methods/index.md)：比較植入電極與非侵入式記錄，這正是上述各方法之間的取捨。

從大腦的角度看，解碼器只有在運動皮質的活動確實攜帶想做之動作的資訊時才能運作。本研究在那些肢體已無法回應該活動的人身上，檢驗這個想法。

## 應用

- **輔助機器人**：為癱瘓者恢復伸手與抓取，如本研究所示。
- **溝通與控制**：Chaudhary 等人綜述了為 ALS、中風與脊髓損傷患者設計的 BCI。
- **復健**：同一綜述區分了輔助性控制，以及旨在恢復神經功能的復健用途。

## 未解問題

- **規模。** 這些結果能否推廣到更多受試者，包括不同的傷害類型與植入位置？
- **表現。** 解碼控制能多接近自然的速度與精準度？差距中，有多少來自解碼器，多少來自手臂本身？
- **穩定性。** 植入陣列能維持多久的可用訊號？解碼器多久需要重新校正？
- **非侵入式路徑。** 不需手術的記錄方式能否支撐這類多關節控制？

## 參考文獻

### 開創性論文

- Hochberg, L. R., 等人（2012）。Reach and grasp by people with tetraplegia using a neurally controlled robotic arm. *Nature*. https://doi.org/10.1038/nature11076 — 本頁所述的研究：兩位長期四肢癱瘓者以運動皮質訊號，控制機械手臂在三維空間中運動。
- Willett, F. R., 等人（2023）。A high-performance speech neuroprosthesis. *Nature*. https://doi.org/10.1038/s41586-023-06377-x — 語音轉文字的 BCI，以皮質內陣列解碼嘗試說話的內容，並使用遞迴網路與語言模型。
- Anumanchipalli, G. K.、Chartier, J. 與 Chang, E. F.（2019）。Speech synthesis from neural decoding of spoken sentences. *Nature*. https://doi.org/10.1038/s41586-019-1119-1 — 以皮質表面的電極，把皮質活動解碼為發音動作，再轉為可聽見的語音。

### 綜述與教科書

- Nicolas-Alonso, L. F. 與 Gomez-Gil, J.（2012）。Brain Computer Interfaces, a Review. *Sensors*. https://doi.org/10.3390/s120201211 — 逐步綜述 BCI 系統，涵蓋訊號擷取、前處理、特徵萃取、分類與控制介面。
- Chaudhary, U.、Birbaumer, N. 與 Ramos-Murguialday, A.（2016）。Brain–computer interfaces for communication and rehabilitation. *Nature Reviews Neurology*. https://doi.org/10.1038/nrneurol.2016.113 — 綜述用於溝通與復健的 BCI，包含侵入式與非侵入式記錄，以及 ALS、中風與脊髓損傷等患者族群。
