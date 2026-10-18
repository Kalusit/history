"""从 Id-Vg 数据提取器件参数（阈值电压、亚阈值摆幅）。

用法：
    python code/extract_params.py data/IdVg_sample.csv
"""

from pathlib import Path

import pandas as pd


def extract_vth(vg, id_, vd=0.05):
    """用最大跨导法提取阈值电压。"""
    gm = id_.diff() / vg.diff()
    idx = gm.idxmax()
    return float(vg.loc[idx])


def extract_ss(vg, id_):
    """亚阈值摆幅 SS (mV/dec)，取最小斜率处。"""
    log_id = id_.abs().clip(lower=1e-15).apply(lambda x: __import__("math").log10(x))
    slope = log_id.diff() / vg.diff()
    ss = 1000.0 / abs(slope).replace([float("inf")], float("nan")).max()
    return float(ss)


def extract_dibl(vth_lin, vth_sat):
    """DIBL = 漏致势垒降低 (mV/V)。"""
    return abs(vth_lin - vth_sat) * 1000.0


def main(path: str = "data/IdVg_sample.csv") -> None:
    csv = Path(path)
    if not csv.exists():
        raise SystemExit(f"找不到数据文件：{csv}")
    df = pd.read_csv(csv)
    vth = extract_vth(df["Vg"], df["Id"])
    ss = extract_ss(df["Vg"], df["Id"])
    print(f"Vth = {vth:.3f} V")
    print(f"SS  = {ss:.1f} mV/dec")


if __name__ == "__main__":
    import sys

    main(sys.argv[1] if len(sys.argv) > 1 else "data/IdVg_sample.csv")
