import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

from PIL import Image

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "savefig.dpi": 300, "pdf.fonttype": 42,
})
TEAL, NAVY, GREY, RED = "#14B8A6", "#1F3864", "#B9C6D6", "#C8414F"

fig, (a, b) = plt.subplots(1, 2, figsize=(3.5, 1.75), gridspec_kw={"width_ratios": [1.25, 1]})
names = ["Raw", "CLAHE", "CLAHE\n+denoise", "CLAHE\n+threshold"]
cer = [16.6, 7.6, 8.7, 67.5]
bars = a.bar(names, cer, color=[GREY, TEAL, GREY, RED], width=0.62)
for r, v in zip(bars, cer):
    a.text(r.get_x() + r.get_width() / 2, v + 1.5, f"{v:.1f}", ha="center", va="bottom", fontsize=7)
a.set_ylabel("Mean CER (%)"); a.set_ylim(0, 78); a.set_title("(a) OCR preprocessing")
a.tick_params(axis="x", labelsize=6.5)
tiles = ["Whole\nsheet", "2 tiles", "6 tiles"]
rec = [0, 22, 67]
bars = b.bar(tiles, rec, color=[GREY, GREY, TEAL], width=0.58)
for r, v in zip(bars, rec):
    b.text(r.get_x() + r.get_width() / 2, v + 1.5, f"{v}%", ha="center", va="bottom", fontsize=7)
b.set_ylabel("Tag recall (%)"); b.set_ylim(0, 80); b.set_title("(b) P&ID tiling")
b.tick_params(axis="x", labelsize=6.5)
fig.tight_layout(pad=0.4, w_pad=0.8)
fig.savefig("figs/fig_ocr.pdf"); plt.close(fig)

rows = [("Answerable answered", 1.00, 0.60), ("Unanswerable refused", 1.00, 0.75),
        ("Recall@10", 1.00, 0.85), ("nDCG@10", 0.805, 0.65), ("MRR", 0.749, 0.60),
        ("Lane accuracy", 1.00, 0.85)]
fig, ax = plt.subplots(figsize=(3.5, 1.9))
y = list(range(len(rows)))[::-1]
ax.barh(y, [1.0] * len(rows), color="#EEF3F8", height=0.56)
ax.barh(y, [r[1] for r in rows], color=TEAL, height=0.56, label="Measured")
for yi, (_, v, t) in zip(y, rows):
    ax.plot([t, t], [yi - 0.38, yi + 0.38], color=NAVY, lw=1.6)
    ax.text(1.02, yi, f"{v:.2f}", va="center", fontsize=7)
ax.plot([], [], color=NAVY, lw=1.6, label="Asserted threshold")
ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows])
ax.set_xlim(0, 1.1); ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
ax.legend(loc="lower center", bbox_to_anchor=(0.42, -0.42), ncol=2, frameon=False, fontsize=7)
fig.tight_layout(pad=0.3)
fig.savefig("figs/fig_results.pdf", bbox_inches="tight"); plt.close(fig)

im = Image.open(Path(__file__).resolve().parents[1] / "images" / "chat-answer.png")
im.crop((660, 150, 2110, 1860)).save("figs/fig_answer.png", optimize=True)
print("figures written")
