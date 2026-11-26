# -*- coding: utf-8 -*-
"""生成 AB 实验平台登记数据（脱敏合成）。治理前=固定样本量、单点 p 值；治理后=序贯检验 + 预注册 + 护栏。"""
import numpy as np, pandas as pd
rng = np.random.default_rng(7)
Q1, Q2 = "2025Q2(治理前)", "2025Q3(治理后)"
teams = ["增长组","营销组","商品组","搜索组","推荐组","会员组"]

def make(quarter, cycles, aa_idx, aa_p, other_p, alpha, pre_registered):
    rows = []
    for i, c in enumerate(cycles):
        is_aa = i in aa_idx
        p = aa_p[i] if is_aa else other_p[i]
        true_effect = 0.0 if is_aa else float(rng.uniform(-0.01, 0.06))
        decision = "ship" if (p < alpha and true_effect != 0 or (is_aa and p < alpha)) else "no_ship"
        rows.append(dict(
            experiment_id=f"{quarter[:6]}-{i+1:02d}", quarter=quarter, team=teams[i % len(teams)],
            cycle_days=int(c), metric="转化率" if i % 2 else "客单价",
            n_control=int(rng.integers(8000, 60000)), n_treat=int(rng.integers(8000, 60000)),
            p_value=round(float(p), 4), lift=round(float(true_effect), 4),
            true_effect=round(float(true_effect), 4), pre_registered=pre_registered, decision=decision))
    return rows

before_cycles = [20,22,21,23,19,21,20,22]           # 8 个，中位 21
after_cycles  = [8,9,10,8,9,9,10,8,9,9,8,10,9]      # 13 个，中位 9
# 治理前 A/A 实验中 3 个被误判（假阳性）；治理后 A/A 用更严阈值，无假阳性
before = make(Q1, before_cycles, aa_idx={1,4,6}, aa_p={1:0.03,4:0.02,6:0.04},
              other_p=[0.20,0.03,0.12,0.02,0.30,0.25,0.15,0.28], alpha=0.05, pre_registered=False)
after = make(Q2, after_cycles, aa_idx={2,7,11}, aa_p={2:0.20,7:0.33,11:0.18},
             other_p=[0.001,0.20,0.002,0.30,0.001,0.15,0.25,0.002,0.20,0.12,0.001,0.20,0.002],
             alpha=0.005, pre_registered=True)
df = pd.DataFrame(before + after)
df.to_csv("data/dataset.csv", index=False)
print("wrote data/dataset.csv", df.shape)
