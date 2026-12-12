# -*- coding: utf-8 -*-
"""Builds Online Resource 1 (Tables S1-S6, Figs S1-S2) and Table 1 of the manuscript as Markdown.
Run after analyze10_review2.py and make_figs_en.py: python3 code/build_online_resource.py"""
import pandas as pd, numpy as np
O='output/intermediate/'; S='output/tables/'
EN={'建設業':'Construction','運輸業郵便業':'Transport and postal services','製造業':'Manufacturing','卸売小売業':'Wholesale and retail trade','金融保険業':'Finance and insurance','教育学習支援業':'Education and learning support','情報通信業':'Information and communications','宿泊飲食':'Accommodation and food services','医療福祉':'Medical, health care and welfare^c^','late subtotal':'Subtotal','early subtotal':'Subtotal'}
md=lambda df: df.astype(str).to_markdown(index=False,disable_numparse=True)
# ---- Table 1 (manuscript)
t=pd.read_csv(S+'Table1_v11.csv').set_index('unit')
FYL={'16–18':'2016–18','19–22':'2019–22','23':'2023','24–25':'2024–25'}
cols=[('emp23','Employed, million^a^','{:.2f}')]+[(f'filed {k}','Mental disorders: filed claims // '+FYL[k],'{:.0f}') for k in ['16–18','19–22']]+[(f'appr {k}','Mental disorders: approved claims // '+FYL[k],'{:.0f}') for k in ['16–18','19–22','23','24–25']]+[(f'rate {k}','Approved claims per million per year^b^ // '+FYL[k],'{:.1f}') for k in ['16–18','19–22','23','24–25']]+[(f'ccvd {k}','CCVD: approved claims // '+FYL[k],'{:.0f}') for k in ['16–18','19–22']]
row=lambda u: '| '+EN[u]+' | '+' | '.join(f.format(t.loc[u,c]) for c,_,f in cols)+' |'
hdr='| Industry | '+' | '.join(h for _,h,_ in cols)+' |'; sep='|'+'-'*30+'|'+('-'*7+'|')*len(cols); blank=' |'*len(cols)
L=[hdr,sep,'| **Deferred-coverage industries (limits from April 2024)** |'+blank]+[row(u) for u in ['建設業','運輸業郵便業','late subtotal']]+['| **Early-coverage industries (limits from April 2019 or April 2020)** |'+blank]+[row(u) for u in ['製造業','卸売小売業','金融保険業','教育学習支援業','情報通信業','宿泊飲食','early subtotal']]+['| **Excluded from both groups** |'+blank,row('医療福祉')]
open('manuscript/Table1_v11.md','w').write('\n'.join(L))
# ---- Online Resource 1
out=['# Online Resource 1','','**Article:** Statutory overtime limits and compensated work-related mental disorders in Japan: a difference-in-differences study, 2016–2025','','**Journal:** International Archives of Occupational and Environmental Health','','**Author:** Hironori Uematsu, Uematsu Occupational Physician\'s Office, Mestate LLC, Kyoto, Japan; office@mestate.jp','']
s0=pd.read_csv(S+'TableS1.csv',dtype=str)
sp=lambda c,k: s0[c].str.split(' / ').str[k]
s1=pd.DataFrame({'Fiscal year':s0['FY'],
 'Mental disorders, approved claims // Published total':s0['Published national approvals'],'Mental disorders, approved claims // Sum of industries':s0['Sum of industries (approvals)'],
 'Mental disorders, filed claims // Published total':s0['Published national claims'],'Mental disorders, filed claims // Sum of industries':s0['Sum of industries (claims)'],
 'CCVD, approved claims // Published total':sp('CVD approvals: sum of industries / published',1),'CCVD, approved claims // Sum of industries':sp('CVD approvals: sum of industries / published',0),
 'CCVD, filed claims // Published total':sp('CVD claims: sum of industries / published',1),'CCVD, filed claims // Sum of industries':sp('CVD claims: sum of industries / published',0),
 'Totals agree':s0['Match']})
out+=['**Table S1** Checks of the transcribed counts by industry against the published national totals','',md(s1),'','FY, fiscal year; CCVD, cerebrovascular and cardiovascular diseases. Sums include industries not analysed in the study.','']
e=pd.read_csv(O+'t26_es_bootstrap.csv'); e['v']=e.apply(lambda r:f'{r.IRR:.2f} ({r.lo:.2f}–{r.hi:.2f})',axis=1)
lab={'approvals':'Mental disorders, approved','claims':'Mental disorders, filed','cvd_approvals':'CCVD, approved'}
for x,name in [(1,'primary analysis (six early-coverage industries vs construction and transport; reference, mean of FY2016–2018)'),(2,'secondary analysis (construction and transport vs six early-coverage industries; reference, mean of FY2021–2023)')]:
    q=e[e.exp==x].pivot(index='fy',columns='outcome',values='v')[list(lab)].rename(columns=lab).reset_index().rename(columns={'fy':'Fiscal year'})
    out+=[f'**Table S2{"ab"[x-1]}** Event-study estimates, {name}','',md(q),'']
out+=['Values are ratios of the rates in the two groups relative to the geometric mean of the ratio in the reference period, with 95% confidence intervals from the wild cluster bootstrap (industries as clusters, 9999 replications, test inversion). In Table S2a, FY2023 was not part of the primary analysis.','']
r=pd.read_csv(S+'TableR1_revised_main.csv',dtype={'estimate':str,'p':str}); r3=r[r.table=='S3'][['analysis','estimate','ci','p']].copy(); r3.columns=['Analysis','IRR','95% CI','p']
out+=['**Table S3** Approved claims for mental disorders: sensitivity analyses','',md(r3),'','IRR, incidence rate ratio; CI, confidence interval; FY, fiscal year. Poisson difference-in-differences models; 95% CIs and p values from the wild cluster bootstrap (industries as clusters, 9999 replications, test inversion). For analyses with a single comparison industry, only point estimates are shown. Approved claims by industry before FY2016 were taken from the ministry compilation (MHLW 2021a).','']
m=[]
for lab_,nm in [('Primary analysis: FY2016–2018 vs FY2019–2022','Primary analysis'),('Secondary analysis: FY2021–2023 vs FY2024–2025','Secondary analysis')]:
    q=r[(r.table=='S3')&(r.analysis==lab_)].iloc[0]; se=(np.log(q.hi)-np.log(q.lo))/(2*1.96)
    m.append([nm,f'{se:.3f}',f'{100*(1-np.exp(-(1.96+0.84)*se)):.0f}%',f'{q.lo:.2f}'])
out+=['**Table S4** Approximate minimum detectable decline in approved claims for mental disorders','',md(pd.DataFrame(m,columns=['Analysis','Standard error of log IRR derived from the bootstrap CI','Relative decline detectable with 80% power (two-sided 5%), normal approximation','Lower 95% confidence limit of the IRR'])),'','The calculation converts the width of the bootstrap confidence interval into a standard error and assumes a normal distribution; with eight clusters it is only an approximate indication of precision.','']
k=pd.read_csv('data/maikin_overtime_by_industry_fy.csv'); k=k[k.industry.isin(list(EN)[:8])]; k['industry']=k.industry.map(EN)
q=k.pivot(index='industry',columns='fy',values='overtime_h').loc[list(EN.values())[:8]].reset_index().rename(columns={'industry':'Industry'})
out+=['**Table S5** Recorded overtime (monthly non-scheduled hours worked per employee, establishments with five or more employees), by industry and fiscal year','',md(q),'','Source: Monthly Labour Survey, final results for each fiscal year. Published levels are affected by a benchmark revision in 2024; the analysis used an index chained from the published year-on-year changes (data file maikin_overtime_by_industry_fy.csv in the repository).','']
f=pd.read_csv(S+'TableR2_first_stage.csv',dtype=str)[['Analysis','Change, %','95% CI','p']]
out+=['**Table S6** Difference-in-differences estimates for recorded overtime in the newly covered industries relative to the comparison industries','',md(f),'','Linear models of the logarithm of the overtime index with indicator variables for industries and fiscal years; 95% CIs and p values from the wild cluster bootstrap (industries as clusters, 9999 replications, test inversion). Unless stated otherwise, industries were weighted equally.','',
'![](../output/figures/FigureS1_recorded_overtime.png)','','**Fig. S1** Recorded overtime in the newly covered industries relative to the comparison industries, by fiscal year: **a** primary analysis, relative to the mean of FY2016–2018; **b** secondary analysis, relative to the mean of FY2021–2023. Values are differences between the group means of the logarithm of the overtime index, expressed in per cent. Shaded areas indicate fiscal years after implementation. Source: Monthly Labour Survey','',
'![](../output/figures/FigureS2_long_preperiod.png)','','**Fig. S2** Ratio of the rates of approved claims for mental disorders in the six early-coverage industries to those in construction and transport, FY2011–2022, relative to the mean of FY2016–2018 (point estimates from a Poisson model with indicator variables for industries and fiscal years). The shaded area indicates fiscal years after the limits of 2019–2020','']
open('manuscript/OnlineResource1_IAOEH.md','w').write('\n'.join(out))
