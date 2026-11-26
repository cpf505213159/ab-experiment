# -*- coding: utf-8 -*-
import json, pathlib, sys
try:
    import json, pathlib, math, pandas as pd
    ROOT=pathlib.Path(__file__).resolve().parents[1]; m={}
    d=pd.read_csv(ROOT/"data/real/cookie_cats.csv")
    def ztest(p1,n1,p2,n2):
        p=(p1*n1+p2*n2)/(n1+n2); se=math.sqrt(p*(1-p)*(1/n1+1/n2))
        return 0.0 if se==0 else 2*(1-0.5*(1+math.erf(abs(p1-p2)/se/math.sqrt(2))))
    m["n"]=int(len(d)); m["groups"]={k:int(v) for k,v in d.version.value_counts().items()}
    for col in ["retention_1","retention_7"]:
        g=d.groupby("version")[col].apply(lambda s: (s.astype(str)=="True").mean())
        n=d.groupby("version").size()
        m[col]={k:round(float(g[k]),4) for k in g.index}
        m[col+"_pvalue"]=round(ztest(g["gate_30"],n["gate_30"],g["gate_40"],n["gate_40"]),4)
    m["mean_gamerounds"]={k:round(float(v),2) for k,v in d.groupby("version").sum_gamerounds.mean().items()}
    print(json.dumps(m,ensure_ascii=False,indent=2))
    _root=pathlib.Path(__file__).resolve().parents[1]
    (_root/'outputs').mkdir(exist_ok=True)
    (_root/'reports').mkdir(exist_ok=True)
    (_root/'outputs/real_metrics.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
    NOTES='''# 真实公开数据集分析概览\n\n本仓库附带真实公开数据集（见 data/real/SOURCES.md），运行 `python src/real_data_analysis.py` 复现以下真实数据统计：\n\n```json\n'+json.dumps(m,ensure_ascii=False,indent=2)+'\n```\n\n> data/ 与 outputs/metrics.json 的主结果为脱敏/仿真案例，用于稳定演示方法；本文件使用公开真实数据集验证方法可运行。'''
    (_root/'reports/real-data-notes.md').write_text(NOTES,encoding='utf-8')
    print(json.dumps(m,ensure_ascii=False,indent=2))
except Exception as e:
    print('REAL_ANALYSIS_ERROR', type(e).__name__, e); sys.exit(1)
