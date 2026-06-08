# GC 氣相層析 × 咖啡品種 — PCA / PLS-DA 教學包

用 **14 支咖啡的氣相層析（GC）層析圖**（Arabica 8 / Robusta 6，自帶真實品種標籤），
教兩個化學計量學核心方法：**PCA**（非監督探索）與 **PLS-DA**（監督鑑別 Arabica / Robusta）。
Python + Orange + 互動教學頁，全程繁體中文。

**▶ 線上課程頁：** <https://tai-shengyeh.github.io/coffee-gc-analysis/teaching.html>

## 📚 教學系列 — 咖啡真偽鑑別（同一主題、不同分析）

| 課程 | 技術 | 方法 | 課程頁 |
|------|------|------|--------|
| FTIR 中紅外 | MIR-DRIFT | PCA + PLS-DA | [↗](https://tai-shengyeh.github.io/ftir-food-analysis/teaching.html) |
| Benchtop NMR | 60 MHz NMR | PCA + PLS + PLS-DA | [↗](https://tai-shengyeh.github.io/benchtop-nmr-coffee/teaching.html) |
| 咖啡化學成分 | 12 種成分 | PCA + GMM 集群 | [↗](https://tai-shengyeh.github.io/coffee_pgmm_R_code/coffee_pgmm.html) |
| **GC 氣相層析（本課）** | **GC 層析** | **PCA + PLS-DA** | [↗](https://tai-shengyeh.github.io/coffee-gc-analysis/teaching.html) |

🏠 課程總入口：<https://tai-shengyeh.github.io/>

## 交付物

| 交付物 | 路徑 |
|------|------|
| 教學網頁 | `index.html` → `teaching.html` |
| Python 分析 | `python/00_process.py`、`01_explore.py`、`02_pca.py`、`03_plsda.py` |
| 科學圖表 | `python/figures/`（平均層析圖、差異區段、PCA 陡坡/分數/負荷、PLS-DA 分數/混淆/係數，共 8 張）|
| Orange | `data/coffee_gc_orange.tab` + [`orange/ORANGE_GUIDE.md`](orange/ORANGE_GUIDE.md) |
| 教學資料表 | `data/coffee_gc.csv`（14 × 443 分箱 + variety）|

## 資料

- **14 支咖啡**（c14–c27），氣相層析（GC）層析圖，滯留時間 **1.7–46 分鐘、66451 點**；標籤 **Arabica 8 / Robusta 6**（`c_type` = A / R）。
- 來源：使用者提供之咖啡 GC 資料（`coffee_gc_0515_2020.csv`，2020）。原始高解析檔留在本機，repo 內提供 **分箱後**（0.1 分鐘、443 點）教學資料表。
- 前處理：面積標準化 + 0.1 分鐘分箱（`00_process.py`）。

## 重現分析

```bash
pip install pandas numpy scikit-learn matplotlib
python python/00_process.py    # 讀原始 GC、面積歸一、分箱(443) -> CSV / Orange（需原始檔）
python python/01_explore.py    # Arabica vs Robusta 平均層析圖 + 差異區段
python python/02_pca.py        # 標準化 + PCA -> 陡坡 / 分數 / 負荷
python python/03_plsda.py      # PLS-DA 品種分類（留一交叉驗證）
```
> 沒有原始檔也可以：`01–03` 直接讀已附的 `data/coffee_gc.csv`，重現 PCA / PLS-DA 與所有圖。

## 關鍵結果

- **PCA**（443 分箱標準化）：**PC1 58.5%**、PC2 9.1%，前 2 PC ≈ 67.5%。PCA 不看標籤就讓 Arabica / Robusta 沿 PC1 大致分開。
- **PLS-DA**（Arabica vs Robusta、**留一交叉驗證 LOO**）：**準確率 92.9%、AUC 0.98**（Arabica 8/8 對、Robusta 5/6 對）。
- **資料素養（重點）**：樣本僅 **14**、特徵 **443**（n ≪ p），極易過度配適；務必用 **LOO** 驗證，且小樣本結論僅供概念示範——要當真需數十至上百支獨立樣本與保留測試集。

## 製作

科學圖以 Python（scikit-learn + matplotlib）產生。屬「光譜 × 食品分析（化學計量學）」教學系列，
配色：teal `#0E7C7B` + coral `#E36414`。
