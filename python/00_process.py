# -*- coding: utf-8 -*-
"""處理咖啡 GC 層析資料：分箱(0.1 min)、面積標準化，輸出教學 CSV + Orange .tab。
原始：14 支咖啡(Arabica 8 / Robusta 6) x 66451 滯留時間點(1.7–46 min)。"""
import os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data"); os.makedirs(DATA, exist_ok=True)
# 原始 GC（使用者本機）；找不到就用 repo 內備份
cand = [r"D:\coffee\coffee_gc_0515_2020.csv", os.path.join(DATA, "coffee_gc_raw.csv")]
raw = next((p for p in cand if os.path.exists(p)), None)
if raw is None:
    raise SystemExit("找不到原始 GC CSV（D:\\coffee\\coffee_gc_0515_2020.csv）")

df = pd.read_csv(raw)
sample = df["Unnamed: 0"].astype(str).values
variety = pd.Series(df["c_type"]).map({"A": "Arabica", "R": "Robusta"}).values
rt = np.array([float(c) for c in df.columns[2:]])
X = df.iloc[:, 2:].values.astype(float)                 # 14 x 66451
print("X:", X.shape, " RT:", round(rt.min(), 2), "~", round(rt.max(), 2), " 品種:",
      pd.Series(variety).value_counts().to_dict())

# 面積標準化（每支層析圖總面積=1，消除進樣量差異）
Xn = X / X.sum(axis=1, keepdims=True)

# 分箱：0.1 min
edges = np.arange(1.7, 46.05, 0.1); binc = (edges[:-1] + edges[1:]) / 2
B = np.zeros((Xn.shape[0], len(binc)))
for k in range(len(binc)):
    m = (rt >= edges[k]) & (rt < edges[k + 1])
    if m.sum(): B[:, k] = Xn[:, m].mean(axis=1)
bcols = [f"rt{c:.1f}" for c in binc]
print("分箱:", len(binc), "個特徵 (0.1 min)")

out = pd.DataFrame(B, columns=bcols)
out.insert(0, "variety", variety); out.insert(0, "sample", sample)
out.to_csv(os.path.join(DATA, "coffee_gc.csv"), index=False, encoding="utf-8-sig")
print("[OK] data/coffee_gc.csv", out.shape)

with open(os.path.join(DATA, "coffee_gc_orange.tab"), "w", encoding="utf-8") as f:
    f.write("\t".join(["sample", "variety"] + bcols) + "\n")
    f.write("\t".join(["string", "discrete"] + ["continuous"] * len(bcols)) + "\n")
    f.write("\t".join(["meta", "class"] + [""] * len(bcols)) + "\n")
    for i in range(len(sample)):
        f.write("\t".join([sample[i], variety[i]] + [f"{B[i,k]:.7f}" for k in range(len(binc))]) + "\n")
print("[OK] data/coffee_gc_orange.tab")
