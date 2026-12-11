# -*- coding: utf-8 -*-
"""Analyses added after peer review (December 2026).
(1) Experiment 1 with the post-cap window ending in FY2022, before the September 2023 revision of the recognition
    criteria (primary in the revised manuscript); FY2023 included and FY2020-21 excluded as sensitivity analyses.
(2) First stage: did recorded overtime fall in newly capped industries? Linear DiD on the log of an index of monthly
    scheduled overtime hours (Monthly Labour Survey), same groups and windows as the compensation analyses.
(3) Minimum detectable effect and an upper bound on the effect implied by the share of hours-related approvals.
Inference: wild cluster bootstrap by industry (Webb weights, 9999 draws, test inversion), as in analyze7_inference.py."""
import os, pandas as pd, numpy as np, statsmodels.api as sm, statsmodels.formula.api as smf
from scipy import stats
src=open('code/analyze7_inference.py').read(); exec(src[:src.index('fmt=lambda')])   # helper functions + data
O='output/intermediate/'; S='output/tables/'
fmt=lambda e,l,h: f'{e:.2f} ({l:.2f} to {h:.2f})'
fp=lambda p: '<0.001' if p<0.001 else f'{p:.3f}' if p<0.01 else f'{p:.2f}'
W8=rng.choice(WEBB,size=(B,8))   # same weights as analyze7_inference.py (seed 20261108)
def exp1(y,fys):
    df=dd[dd.fy.isin(fys)].copy(); df['post']=(df.fy>=2019).astype(int); df['tr']=1-df.late
    return df.dropna(subset=[y]).reset_index(drop=True)
def exp2(y,fys=range(2021,2026)):
    df=dd[dd.fy.isin(fys)].copy(); df['post']=(df.fy>=2024).astype(int); df['tr']=df.late
    return df.dropna(subset=[y]).reset_index(drop=True)
def poisson_all(df,y,label,spec,rows,store):
    r=fit_glm(df,y); b=r.params['tr:post']; se=r.bse['tr:post']; inds=sorted(df.industry.unique()); G=len(inds)
    rc=fit_glm(df,y,'cluster'); sec=rc.bse['tr:post']; tc=stats.t.ppf(.975,G-1)
    X,cols=design(df,'tr'); Wm=W8[:,:G]
    pw=wild_p(df,y,0.0,X,cols,Wm); lo,hi,_,_=invert(lambda b0: wild_p(df,y,b0,X,cols,Wm),b,max(se,sec)*1.5)
    e,l,h,pcol=collapsed(df,y)
    rows.append([spec,label,fmt(np.exp(b),*np.exp(r.conf_int().loc['tr:post'])),fmt(np.exp(b),np.exp(lo),np.exp(hi)),fp(pw),
                 fmt(np.exp(b),np.exp(b-tc*sec),np.exp(b+tc*sec)),fmt(e,l,h)])
    store[(spec,label)]=dict(b=b,lo=lo,hi=hi,pw=pw)
    print(spec,label,rows[-1][2:],flush=True)
rows=[]; store={}
F1=list(range(2016,2023))
for y,lab in [('approvals','MD approvals'),('claims','MD claims'),('cvd_approvals','CVD approvals'),('cvd_claims','CVD claims')]:
    poisson_all(exp1(y,F1),y,lab,'Exp 1, FY2016-18 vs FY2019-22 (primary)',rows,store)
poisson_all(exp1('approvals',range(2016,2024)),'approvals','MD approvals','Exp 1, FY2016-18 vs FY2019-23 (incl. FY2023)',rows,store)
poisson_all(exp1('approvals',[2016,2017,2018,2019,2022]),'approvals','MD approvals','Exp 1, FY2016-22 excluding FY2020-21 (COVID-19)',rows,store)
poisson_all(exp1('approvals',[2016,2017,2018,2020,2021,2022]),'approvals','MD approvals','Exp 1, FY2016-22 excluding FY2019 (transition)',rows,store)
for y,lab in [('approvals','MD approvals'),('claims','MD claims'),('cvd_approvals','CVD approvals'),('cvd_claims','CVD claims')]:
    poisson_all(exp2(y),y,lab,'Exp 2, FY2021-23 vs FY2024-25 (secondary)',rows,store)
T=pd.DataFrame(rows,columns=['Specification','Outcome','IRR (95% CI), HC1','95% CI, wild cluster bootstrap','p, wild bootstrap','95% CI, clustered SE t(7)','Collapsed two-period IRR (95% CI)'])
T.to_csv(S+'TableR1_revised_main.csv',index=False)

# ---------- first stage: overtime hours ----------
m=pd.read_csv('data/maikin_overtime_by_industry_fy.csv'); m=m[m.industry.isin(dd.industry.unique())].copy()
m['late']=m.industry.isin(['建設業','運輸業郵便業']).astype(int); m['ly']=np.log(m.overtime_index)
def wild_lin(df,b0,Wm):
    """Wild cluster restricted bootstrap for the DiD coefficient in a two-way fixed-effects linear model (vectorised)."""
    g=pd.factorize(df.industry)[0]; G=g.max()+1; N=len(df)
    X=pd.get_dummies(df[['industry','fy']].astype(str),drop_first=True).astype(float).values; X=np.column_stack([np.ones(N),X])
    M=np.eye(N)-X@np.linalg.pinv(X.T@X)@X.T; k=X.shape[1]+1
    D=df.D.values.astype(float); y=df.ly.values; Dt=M@D; dd_=Dt@Dt
    def tstats(Y):            # Y: N x B
        b=(Dt@Y)/dd_; E=M@Y-np.outer(Dt,b)
        S=np.vstack([(Dt[g==j,None]*E[g==j]).sum(0) for j in range(G)])
        V=(G/(G-1))*((N-1)/(N-k))*(S**2).sum(0)/dd_**2
        return (b-b0)/np.sqrt(V)
    t0=tstats(y[:,None])[0]
    yr=y-b0*D; u=M@yr; fit=yr-u+b0*D
    Ys=fit[:,None]+(Wm[:,g].T)*u[:,None]
    return np.mean(np.abs(tstats(Ys))>=abs(t0)-1e-12)
Wl=W8
fs=[]
for name,fys,post,tr in [('Exp 1 (FY2016-18 vs FY2019-22)',range(2016,2023),2019,'six'),('Exp 1 incl. FY2023',range(2016,2024),2019,'six'),
                         ('Exp 1 excl. FY2020-21',[2016,2017,2018,2019,2022],2019,'six'),('Exp 2 (FY2021-23 vs FY2024-25)',range(2021,2026),2024,'late')]:
    df=m[m.fy.isin(fys)].copy().reset_index(drop=True); df['tr']=(1-df.late) if tr=='six' else df.late; df['D']=df.tr*(df.fy>=post)
    g=pd.factorize(df.industry)[0]
    f=smf.ols('ly ~ C(industry)+C(fy)+D',data=df).fit(cov_type='HC1'); b=f.params['D']; se=f.bse['D']
    grid=np.linspace(b-6*se,b+6*se,241); ps=np.array([wild_lin(df,b0,Wl) for b0 in grid]); acc=grid[ps>0.05]
    pw=wild_lin(df,0.0,Wl)
    fs.append([name,f'{100*(np.exp(b)-1):.1f}',f'{100*(np.exp(acc.min())-1):.1f} to {100*(np.exp(acc.max())-1):.1f}',fp(pw)])
    print('first stage',fs[-1],flush=True)
FS=pd.DataFrame(fs,columns=['Contrast','Relative change in scheduled overtime in newly capped industries, %','95% CI, wild cluster bootstrap','p']); FS.to_csv(S+'TableR2_first_stage.csv',index=False)
# event study for overtime (for figure)
es=[]
for name,fys,ref,tr in [('Exp 1',range(2016,2024),[2016,2017,2018],'six'),('Exp 2',range(2020,2026),[2021,2022,2023],'late')]:
    df=m[m.fy.isin(fys)].copy(); df['tr']=(1-df.late) if tr=='six' else df.late
    # relative log gap by year, normalised to mean over reference years
    gap=df.groupby(['fy','tr']).ly.mean().unstack(); rel=gap[1]-gap[0]; rel=rel-rel.loc[ref].mean()
    for y,v in rel.items(): es.append(dict(exp=name,fy=y,rel_pct=100*(np.exp(v)-1)))
pd.DataFrame(es).to_csv(O+'tR_overtime_eventstudy.csv',index=False)
print(pd.DataFrame(es).round(1).to_string())

# ---------- minimum detectable effect and dilution bound ----------
out=[]
for k in [('Exp 1, FY2016-18 vs FY2019-22 (primary)','MD approvals'),('Exp 2, FY2021-23 vs FY2024-25 (secondary)','MD approvals')]:
    s=store[k]; se=(s['hi']-s['lo'])/(2*1.96); mde=np.exp(-(1.96+0.84)*se)
    out.append([k[0],f'{se:.3f}',f'{100*(1-mde):.0f}%',f'{100*(1-np.exp(s["lo"])):.0f}%'])
MD=pd.DataFrame(out,columns=['Contrast','SE (log IRR) implied by bootstrap CI','Minimum detectable decline (80% power, two-sided 5%)','Largest decline compatible with 95% CI'])
MD.to_csv(S+'TableR3_mde.csv',index=False); print(MD.to_string())

# dilution bound: share of approvals classified under working-hours events before the caps (national, FY2016-18)
ev=pd.read_csv(O+'t24_events_2016_2025.csv'); print(ev.head(12).to_string())
