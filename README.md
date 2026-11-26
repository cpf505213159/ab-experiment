# AB 实验规范与平台

> 让团队少看几次 p 值，比换算法更有效

## 项目背景
统一实验准入、预注册、序贯检验与护栏指标，把「单点 p 值拍板」换成可复核的决策流程，同时压缩实验周期、提升实验吞吐、压掉季度假阳性。

## 数据集
experiment_registry（脱敏合成）：每个实验登记周期、样本量、p 值、真实效应与治理规则；含 A/A 对照用于估计假阳性率。

## 方法与口径
治理前：固定样本量 + 单点 p<0.05；治理后：预注册 + 序贯检验（Bonferroni/alpha 收紧到 0.005）+ 护栏指标。假阳性以 A/A 实验中被判定 ship 的比例估计。

## 关键结果（脱敏合成样本上复现）
| 指标 | 数值 |
|---|---|
| 单次实验周期（中位，天）治理前→后 | 21 → 9 |
| 季度假阳性（A/A 误判）治理前→后 | 3 → 0 |
| 季度实验吞吐（完成数）治理前→后 | 8 → 13 |
| 预注册比例 治理前→后 | 0% → 100% |

## 目录结构
```
ab-experiment/
├── data/            # dataset.csv, sample.csv
├── src/             # generate_data.py, analysis.py
├── notebooks/       # 01_analysis.ipynb
├── reports/         # analysis-report.md
├── sql/             # 取数示例
└── outputs/         # metrics.json
```
## 复现
```bash
pip install -r requirements.txt
python src/generate_data.py     # 生成 data/dataset.csv（固定随机种子，可复现）
python src/analysis.py          # 计算指标，输出 outputs/metrics.json
# 或打开 notebooks/01_analysis.ipynb 逐步运行
```

## 数据说明
本仓库数据为**脱敏/合成**数据，用于可复现地演示分析方法；量级与真实业务口径可能存在差异，方法本身即为项目交付物的核心。

## 真实公开数据集

本仓库在 `data/real/` 附带**真实公开数据集**（来源、许可与字段说明见 `data/real/SOURCES.md`）。
运行 `python src/real_data_analysis.py` 可基于真实数据复现统计概览，输出到 `outputs/real_metrics.json` 与 `reports/real-data-notes.md`。

> 说明：`data/`、`outputs/metrics.json` 中的主结果是脱敏/仿真案例，用于稳定演示方法论；`data/real/` 使用公开真实数据集验证同一套方法在真实数据上可运行。
