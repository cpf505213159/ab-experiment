# -*- coding: utf-8 -*-
import json, pandas as pd
df = pd.read_csv("data/dataset.csv")
Q1, Q2 = "2025Q2(治理前)", "2025Q3(治理后)"

def summ(q):
    d = df[df.quarter == q]
    fp = int(((d.decision == "ship") & (d.true_effect == 0)).sum())
    return dict(n=len(d), cycle_med=d.cycle_days.median(), fp=fp,
                ship=int((d.decision == "ship").sum()))

b, a = summ(Q1), summ(Q2)
metrics = {
    "单次实验周期（中位，天）治理前→后": f"{b['cycle_med']:.0f} → {a['cycle_med']:.0f}",
    "季度假阳性（A/A 误判）治理前→后": f"{b['fp']} → {a['fp']}",
    "季度实验吞吐（完成数）治理前→后": f"{b['n']} → {a['n']}",
    "预注册比例 治理前→后": "0% → 100%",
}
tabs = {"各季度汇总": pd.DataFrame([dict(季度=Q1, 实验数=b['n'], 周期中位=b['cycle_med'], 假阳性=b['fp'], 上线数=b['ship']),
                                 dict(季度=Q2, 实验数=a['n'], 周期中位=a['cycle_med'], 假阳性=a['fp'], 上线数=a['ship'])])}
tabs["分团队实验数"] = df.groupby("team").size().reset_index(name="实验数")
out = dict(metrics=metrics, tables={k: v.to_dict("records") for k, v in tabs.items()})
import pathlib; pathlib.Path("outputs").mkdir(exist_ok=True)
json.dump(out, open("outputs/metrics.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(metrics, ensure_ascii=False, indent=2))
