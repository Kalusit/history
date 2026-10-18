"""绘制 Id-Vg 半对数曲线，输出矢量图 PDF。"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

BASE = Path(__file__).resolve().parent.parent


def plot(csv_path: Path, out_path: Path) -> None:
    df = pd.read_csv(csv_path)
    fig, ax = plt.subplots(figsize=(4, 3), dpi=150)
    ax.semilogy(df["Vg"], df["Id"].abs(), "o-", ms=3)
    ax.set_xlabel("栅压 V_G (V)")
    ax.set_ylabel("漏极电流 I_D (A)")
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path)
    print(f"已保存 {out_path}")


if __name__ == "__main__":
    plot(BASE / "data" / "IdVg_sample.csv", BASE / "figures" / "IdVg.pdf")
