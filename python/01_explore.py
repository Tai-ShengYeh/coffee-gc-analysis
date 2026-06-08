# -*- coding: utf-8 -*-
"""01 探索：Arabica vs Robusta 的平均 GC 層析圖、以及差異最大的滯留時間區段。"""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FIG = os.path.join(HERE, "figures"); os.makedirs(FIG, exist_ok=True)
df = pd.read_csv(os.path.join(ROOT, "data", "coffee_gc.csv"))
feat = [c for c in df.columns if c.startswith("rt")]
rt = np.array([float(c[2:]) for c in feat])
X = df[feat].values; var = df["variety"].values
AR, RB = "#0E7C7B", "#E36414"

# 平均層析圖：A vs R
plt.figure(figsize=(11, 4.2))
for g, c in [("Arabica", AR), ("Robusta", RB)]:
    sel = var == g
    plt.plot(rt, X[sel].mean(0), color=c, lw=1, label=f"{g} (n={sel.sum()})")
plt.xlabel("Retention time (min)"); plt.ylabel("Norm. intensity")
plt.title("Coffee GC — mean chromatogram, Arabica vs Robusta"); plt.legend()
plt.tight_layout(); plt.savefig(os.path.join(FIG, "gc01_chromatogram.png"), dpi=130); plt.close()

# 差異最大的滯留時間（|平均差|）放大
d = np.abs(X[var == "Arabica"].mean(0) - X[var == "Robusta"].mean(0))
top = rt[np.argmax(d)]
lo, hi = max(1.7, top - 2), min(46, top + 2)
m = (rt >= lo) & (rt <= hi)
plt.figure(figsize=(7.5, 4.4))
for g, c in [("Arabica", AR), ("Robusta", RB)]:
    sel = var == g
    plt.plot(rt[m], X[sel][:, m].mean(0), color=c, lw=1.8, label=g)
plt.axvline(top, color="#999", ls="--", lw=1)
plt.xlabel("Retention time (min)"); plt.ylabel("Norm. intensity")
plt.title(f"Most discriminating region (~{top:.1f} min)"); plt.legend()
plt.tight_layout(); plt.savefig(os.path.join(FIG, "gc02_zoom.png"), dpi=130); plt.close()
print(f"最大差異 RT ≈ {top:.2f} min")
print("[OK] 01 explore -> gc01/gc02")
