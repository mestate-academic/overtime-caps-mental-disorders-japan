# -*- coding: utf-8 -*-
"""Builds Online Resource 1 (supplementary tables S1-S5, Fig. S1) for the revised manuscript as Markdown.
Run after analyze6_eventstudy_pooled.py and analyze9_revision.py: python3 code/build_online_resource.py"""
import pandas as pd
O='output/intermediate/'; S='output/tables/'
EN={'製造業':'Manufacturing','建設業':'Construction','運輸業郵便業':'Transport and postal services','卸売小売業':'Wholesale and retail trade','金融保険業':'Finance and insurance','教育学習支援業':'Education and learning support','情報通信業':'Information and communications','宿泊飲食':'Accommodation and food services'}
def md(df): return df.to_markdown(index=False)
out=['# Online Resource 1','',
'**Article:** Statutory overtime caps and compensated work-related mental disorders in Japan: a difference-in-differences analysis of national workers\' compensation data, fiscal years 2016–2025','',
'**Journal:** International Archives of Occupational and Environmental Health','',
'**Author:** Hironori Uematsu, Uematsu Occupational Physician\'s Office, Mestate LLC, Kyoto, Japan; office@mestate.jp','']
s1=pd.read_csv(S+'TableS1.csv').drop(columns=['Sum of 47 prefectures (approvals)'])
s1.columns=['FY','Mental disorders, approved: published national total','Mental disorders, approved: sum of industries','Mental disorders, filed: sum of industries','Mental disorders, filed: published national total','CCVD, filed: sum of industries / published','CCVD, approved: sum of industries / published','Match']
out+=['**Table S1** Checks of the transcribed counts by industry against the published national totals','',md(s1),'','FY, fiscal year; CCVD, cerebrovascular and cardiovascular diseases. Sums include industries not analysed in the study.','']
e=pd.read_csv(O+'t25_es_pooled.csv'); e['v']=e.apply(lambda r:f'{r.IRR:.2f} ({r.lo:.2f}–{r.hi:.2f})',axis=1)
lab={'approvals':'Mental disorders, approved','claims':'Mental disorders, filed','cvd_approvals':'CCVD, approved','cvd_claims':'CCVD, filed'}
for x,name in [(1,'primary analysis (six early-capped industries vs construction and transport; reference, mean of FY2016–2018)'),(2,'secondary analysis (construction and transport vs six early-capped industries; reference, mean of FY2021–2023)')]:
    t=e[e.exp==x].pivot(index='fy',columns='outcome',values='v'); t=t[[c for c in lab if c in t.columns]].rename(columns=lab).reset_index().rename(columns={'fy':'FY'})
    out+=[f'**Table S2{"ab"[x-1]}** Event-study estimates, {name}','',md(t),'']
out+=['Values are ratios of the rates in the two groups relative to the mean ratio in the reference period, with 95% confidence intervals from heteroskedasticity-robust standard errors, which do not allow for the small number of industries. In Table S2a, FY2023 was not part of the primary analysis.','']
r=pd.read_csv(S+'TableR1_revised_main.csv'); r=r[r.Outcome=='MD approvals'].drop(columns=['Outcome','p, wild bootstrap'])
r['Specification']=r.Specification.replace({'Exp 1, FY2016-18 vs FY2019-22 (primary)':'Primary analysis: FY2016–2018 vs FY2019–2022','Exp 1, FY2016-18 vs FY2019-23 (incl. FY2023)':'Sensitivity 1: FY2023 added to the post-cap period','Exp 1, FY2016-22 excluding FY2020-21 (COVID-19)':'Sensitivity 2: FY2020–2021 excluded (COVID-19)','Exp 1, FY2016-22 excluding FY2019 (transition)':'Sensitivity 3: FY2019 excluded (large enterprises only)','Exp 2, FY2021-23 vs FY2024-25 (secondary)':'Secondary analysis: FY2021–2023 vs FY2024–2025'})
r.columns=['Analysis','IRR (95% CI), robust standard errors','IRR (95% CI), wild cluster bootstrap','IRR (95% CI), clustered standard errors, t(7)','IRR (95% CI), aggregated to two periods']
r[r.columns[1:]]=r[r.columns[1:]].replace(' to ','–',regex=True)
emp=pd.DataFrame([['Sensitivity 4: employees as denominator (primary analysis)','1.18 (1.03–1.35)','–','–','–']],columns=r.columns)
r=pd.concat([r.iloc[:4],emp,r.iloc[4:]])
out+=['**Table S3** Approved claims for mental disorders: sensitivity analyses and alternative methods of inference','',md(r),'','IRR, incidence rate ratio; CI, confidence interval; FY, fiscal year. The wild cluster bootstrap (industries as clusters, 9999 replications) was the main method of inference. Robust standard errors do not allow for correlation within industries.','']
m=pd.read_csv(S+'TableR3_mde.csv'); m['Contrast']=['Primary analysis','Secondary analysis']; m.columns=['Analysis','Standard error of log IRR implied by the bootstrap CI','Minimum detectable relative decline (80% power, two-sided 5%)','Largest relative decline within the 95% CI']
out+=['**Table S4** Minimum detectable decline in approved claims for mental disorders','',md(m),'','For comparison, 245 of 1469 approved claims (17%) in FY2016–2018 followed working-hour events.','']
k=pd.read_csv('data/maikin_overtime_by_industry_fy.csv'); k=k[k.industry.isin(EN)]; k['industry']=k.industry.map(EN)
t=k.pivot(index='industry',columns='fy',values='overtime_h').loc[list(EN.values())].reset_index().rename(columns={'industry':'Industry'})
out+=['**Table S5** Recorded overtime (monthly non-scheduled hours worked per employee, establishments with five or more employees), by industry and fiscal year','',md(t),'','Source: Monthly Labour Survey, final results for each fiscal year. Published levels are affected by sample rotations and a benchmark revision in 2024; the analysis used an index chained from the published year-on-year changes (data file maikin_overtime_by_industry_fy.csv in the repository).','']
f=pd.read_csv(S+'TableR2_first_stage.csv'); f.columns=['Contrast','Change, %','95% CI (wild cluster bootstrap)','p']
f['Contrast']=['Primary analysis (FY2016–2018 vs FY2019–2022)','Primary analysis with FY2023 added','Primary analysis without FY2020–2021','Secondary analysis (FY2021–2023 vs FY2024–2025)']
out+=['**Table S6** Difference-in-differences estimates for recorded overtime hours in the newly capped industries relative to the control industries','',md(f),'',
'![Fig. S1](../output/figures/FigureS3_first_stage_overtime.png)','',
'**Fig. S1** Recorded overtime hours in the newly capped industries relative to the control industries, by fiscal year: **a** primary analysis (six early-capped industries vs construction and transport), relative to the mean of FY2016–2018; **b** secondary analysis (construction and transport vs six early-capped industries), relative to the mean of FY2021–2023. Shaded areas indicate fiscal years after each cap. Source: Monthly Labour Survey','']
open('manuscript/OnlineResource1_IAOEH.md','w').write('\n'.join(out))
