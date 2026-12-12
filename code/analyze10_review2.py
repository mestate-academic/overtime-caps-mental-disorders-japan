# -*- coding: utf-8 -*-
"""Analyses added after the second pre-submission review (December 2026, manuscript v11).
- Confidence intervals by test inversion with a search range that is widened until both ends are rejected (the v10
  grid for recorded overtime stopped inside the acceptance region), then bisection.
- Sensitivity: longer pre-cap periods (FY2012/2013-2018), each control industry alone, employees as denominator,
  secondary analysis without FY2023, recorded overtime weighted by pre-cap employment.
- Event studies with wild cluster bootstrap confidence intervals; long pre-period event study from FY2011.
- Table 1 aggregates for the primary analysis periods.
Wild cluster bootstrap by industry, Webb weights, 9999 draws, seed 20261108 (as analyze7_inference.py)."""
import os, pandas as pd, numpy as np, statsmodels.api as sm, statsmodels.formula.api as smf
src=open('code/analyze7_inference.py').read(); exec(src[:src.index('fmt=lambda')])
O='output/intermediate/'; S='output/tables/'
W8=rng.choice(WEBB,size=(B,8))
e=pd.read_csv('data/employees_by_industry.csv').melt('year',var_name='industry',value_name='empl'); e['empl']*=1e4
dd=dd.merge(e,left_on=['fy','industry'],right_on=['year','industry'],how='left')
LATE=['建設業','運輸業郵便業']

def invert2(pfun,bhat,hw,alpha=.05):
    """95% confidence set by test inversion: widen until both ends reject, scan, bisect each boundary."""
    for _ in range(12):
        if pfun(bhat-hw)<=alpha and pfun(bhat+hw)<=alpha: break
        hw*=1.6
    else: raise ArithmeticError('confidence set not bracketed')
    grid=np.linspace(bhat-hw,bhat+hw,161); acc=np.array([pfun(g)>alpha for g in grid])
    idx=np.flatnonzero(acc[1:]!=acc[:-1]); edges=[]
    for k in idx:
        a,b=grid[k],grid[k+1]
        for _ in range(18):
            m=(a+b)/2
            if (pfun(m)>alpha)==acc[k]: a=m
            else: b=m
        edges.append((a+b)/2)
    return min(edges),max(edges),len(edges)

def score_p(y,X,jD,off,g,b0,Wm):
    """Wild cluster score bootstrap p-value for H0: coefficient of column jD equals b0 (Poisson, Kline-Santos)."""
    Xg=np.delete(X,jD,axis=1)
    r=sm.GLM(y,Xg,family=sm.families.Poisson(),offset=off+b0*X[:,jD]).fit()
    mu=r.mu; res=y-mu; H=(X*mu[:,None]).T@X; jo=[k for k in range(X.shape[1]) if k!=jD]
    proj=H[jD,jo]@np.linalg.pinv(H[np.ix_(jo,jo)]); G=g.max()+1; s=np.zeros(G)
    for k in range(G):
        Sg=X[g==k].T@res[g==k]; s[k]=Sg[jD]-proj@Sg[jo]
    T=s.sum()/np.sqrt((s**2).sum()); Ts=(Wm*s).sum(1)/np.sqrt(((Wm*s)**2).sum(1))
    return np.mean(np.abs(Ts)>=abs(T)-1e-12)

def pois(df,y,off='emp'):
    df=df.dropna(subset=[y]).reset_index(drop=True)
    X=pd.get_dummies(df[['industry','fy']].astype(str),drop_first=True).astype(float); X.insert(0,'const',1.0); X['D']=(df.tr*df.post).values.astype(float)
    Xv=X.values; jD=Xv.shape[1]-1; yv=df[y].values.astype(float); o=np.log(df[off].values); g=pd.factorize(df.industry)[0]
    m=sm.GLM(yv,Xv,family=sm.families.Poisson(),offset=o).fit(cov_type='HC1'); b=m.params[jD]; se=m.bse[jD]
    Wm=W8[:,:g.max()+1]; pf=lambda b0: score_p(yv,Xv,jD,o,g,b0,Wm)
    lo,hi,n=invert2(pf,b,6*se)
    return dict(irr=np.exp(b),lo=np.exp(lo),hi=np.exp(hi),p=pf(0.0),hc_lo=np.exp(b-1.96*se),hc_hi=np.exp(b+1.96*se),nedge=n)
def prim(fys,inds=None):
    df=dd[dd.fy.isin(fys)].copy(); df['post']=(df.fy>=2019).astype(int); df['tr']=1-df.late
    return df if inds is None else df[df.industry.isin(inds)]
def sec(fys):
    df=dd[dd.fy.isin(fys)].copy(); df['post']=(df.fy>=2024).astype(int); df['tr']=df.late; return df
f3=lambda r: f"{r['irr']:.2f} ({r['lo']:.2f}–{r['hi']:.2f})"
rows=[]
def add(tab,label,r,note=''): rows.append(dict(table=tab,analysis=label,estimate=f"{r['irr']:.2f}",ci=f"{r['lo']:.2f}–{r['hi']:.2f}",p=f"{r['p']:.2f}",irr=r['irr'],lo=r['lo'],hi=r['hi'],pval=r['p'],nedge=r['nedge'],note=note)); print(tab,label,f3(r),f"p={r['p']:.3f}",'edges',r['nedge'],flush=True)
OUT=[('approvals','Mental disorders, approved claims'),('claims','Mental disorders, filed claims'),('cvd_approvals','CCVD, approved claims'),('cvd_claims','CCVD, filed claims')]
for y,l in OUT: add('T2 primary',l,pois(prim(range(2016,2023)),y))
for y,l in OUT: add('T2 secondary',l,pois(sec(range(2021,2026)),y))
A='approvals'
add('S3','Primary analysis: FY2016–2018 vs FY2019–2022',pois(prim(range(2016,2023)),A))
add('S3','FY2023 added to the post-implementation period',pois(prim(range(2016,2024)),A))
add('S3','FY2020–2021 excluded (COVID-19)',pois(prim([2016,2017,2018,2019,2022]),A))
add('S3','FY2019 excluded (large enterprises only)',pois(prim([2016,2017,2018,2020,2021,2022]),A))
add('S3','Employees as denominator',pois(prim(range(2016,2023)),A,'empl'))
for st in [2015,2014,2013,2012,2011]: add('S3',f'Pre-implementation period extended to FY{st}–2018',pois(prim(range(st,2023)),A))
six=[i for i in dd.industry.unique() if i not in LATE]
for c,n in [('建設業','Construction'),('運輸業郵便業','Transport and postal services')]:
    df=prim(range(2016,2023),six+[c]).reset_index(drop=True)
    m=smf.glm('approvals ~ C(industry)+C(fy)+tr:post',data=df,family=sm.families.Poisson(),offset=np.log(df.emp)).fit()
    rows.append(dict(table='S3',analysis=f'Comparison group: {n} only (point estimate)',estimate=f"{np.exp(m.params['tr:post']):.2f}",ci='–',p='–',irr=np.exp(m.params['tr:post']))); print(rows[-1]['analysis'],rows[-1]['estimate'])
add('S3','Secondary analysis: FY2021–2023 vs FY2024–2025',pois(sec(range(2021,2026)),A))
add('S3','Secondary analysis, FY2023 excluded',pois(sec([2021,2022,2024,2025]),A))

# ---------- recorded overtime (linear, wild cluster restricted bootstrap; optional weights) ----------
m=pd.read_csv('data/maikin_overtime_by_industry_fy.csv'); m=m[m.industry.isin(dd.industry.unique())].copy()
m['late']=m.industry.isin(LATE).astype(int); m['ly']=np.log(m.overtime_index)
wpre=dd[dd.fy.isin([2016,2017,2018])].groupby('industry').emp.mean(); wpre2=dd[dd.fy.isin([2021,2022,2023])].groupby('industry').emp.mean()
def lin(df,w=None):
    df=df.reset_index(drop=True); g=pd.factorize(df.industry)[0]; G=g.max()+1; N=len(df)
    X=pd.get_dummies(df[['industry','fy']].astype(str),drop_first=True).astype(float).values; X=np.column_stack([np.ones(N),X])
    D=df.D.values.astype(float); y=df.ly.values; sw=np.ones(N) if w is None else np.sqrt(df.industry.map(w).values/df.industry.map(w).mean())
    X=X*sw[:,None]; D=D*sw; y=y*sw
    M=np.eye(N)-X@np.linalg.pinv(X.T@X)@X.T; k=X.shape[1]+1; Dt=M@D; d2=Dt@Dt; Wm=W8[:,:G]
    def tst(Y,b0):
        b=(Dt@Y)/d2; E=M@Y-np.outer(Dt,b); Sg=np.vstack([(Dt[g==j,None]*E[g==j]).sum(0) for j in range(G)])
        return (b-b0)/np.sqrt((G/(G-1))*((N-1)/(N-k))*(Sg**2).sum(0)/d2**2)
    bhat=(Dt@y)/d2
    def pf(b0):
        t0=tst(y[:,None],b0)[0]; yr=y-b0*D; u=M@yr; fit=yr-u+b0*D
        return np.mean(np.abs(tst(fit[:,None]+(Wm[:,g].T)*u[:,None],b0))>=abs(t0)-1e-12)
    E=M@y-Dt*bhat; se=np.sqrt(((Dt*E)**2).sum())/d2
    lo,hi,n=invert2(pf,bhat,6*se); return dict(b=bhat,lo=lo,hi=hi,p=pf(0.0),nedge=n)
pc=lambda v: 100*(np.exp(v)-1)
ot=[]
for name,fys,post,tr,w in [('Primary analysis (FY2016–2018 vs FY2019–2022)',range(2016,2023),2019,'six',None),('Primary analysis, FY2023 added',range(2016,2024),2019,'six',None),
    ('Primary analysis, FY2020–2021 excluded',[2016,2017,2018,2019,2022],2019,'six',None),('Primary analysis, weighted by pre-implementation employment',range(2016,2023),2019,'six',wpre),
    ('Secondary analysis (FY2021–2023 vs FY2024–2025)',range(2021,2026),2024,'late',None),('Secondary analysis, weighted by pre-implementation employment',range(2021,2026),2024,'late',wpre2)]:
    df=m[m.fy.isin(fys)].copy(); df['tr']=(1-df.late) if tr=='six' else df.late; df['D']=df.tr*(df.fy>=post)
    r=lin(df,w); ot.append([name,f"{pc(r['b']):.1f}",f"{pc(r['lo']):.1f} to {pc(r['hi']):.1f}",f"{r['p']:.2f}",r['nedge']]); print('overtime',ot[-1],flush=True)
    if w is None and 'excluded' not in name and 'added' not in name:
        ch=df.groupby(['industry','tr']).apply(lambda q: q.ly[q.fy>=post].mean()-q.ly[q.fy<post].mean()).reset_index(name='c').groupby('tr').c.mean()
        print('  geometric change, exposed / comparison:',round(pc(ch[1]),2),round(pc(ch[0]),2))
pd.DataFrame(ot,columns=['Analysis','Change, %','95% CI','p','edges']).to_csv(S+'TableR2_first_stage.csv',index=False)

# ---------- event studies with wild cluster bootstrap CIs ----------
def event(df,y,years,ref,trcol):
    df=df[df.fy.isin(years)].dropna(subset=[y]).reset_index(drop=True); g=pd.factorize(df.industry)[0]; Wm=W8[:,:g.max()+1]
    base=pd.get_dummies(df[['industry','fy']].astype(str),drop_first=True).astype(float); base.insert(0,'const',1.0)
    E={t:((df.fy==t)&(df[trcol]==1)).astype(float).values for t in years}; yv=df[y].values.astype(float); o=np.log(df.emp.values); res=[]
    for t in years:
        r0=[p for p in ref if p!=t][-1]                      # reference-period constraint: pre-period coefficients sum to zero
        cols=[E[p]-E[r0] for p in ref if p not in (r0,t)]+[E[q] for q in years if q not in ref and q!=t]
        D=E[t]-E[r0] if t in ref else E[t]
        X=np.column_stack([base.values]+cols+[D]); jD=X.shape[1]-1
        mm=sm.GLM(yv,X,family=sm.families.Poisson(),offset=o).fit(cov_type='HC1'); b=mm.params[jD]; se=mm.bse[jD]
        pf=lambda b0: score_p(yv,X,jD,o,g,b0,Wm)
        try: lo,hi,n=invert2(pf,b,6*se)
        except ArithmeticError: lo,hi,n=np.nan,np.nan,0
        res.append(dict(fy=t,IRR=np.exp(b),lo=np.exp(lo),hi=np.exp(hi),outcome=y,nedge=n)); print('event',y,t,round(np.exp(b),2),round(np.exp(lo),2),round(np.exp(hi),2),n,flush=True)
    return res
d1=dd.copy(); d1['tr']=1-d1.late; d2=dd.copy(); d2['tr']=d2.late; ev=[]
for y in ['approvals','claims','cvd_approvals']:
    ev+=[dict(r,exp=1) for r in event(d1,y,list(range(2016,2024)),[2016,2017,2018],'tr')]
    ev+=[dict(r,exp=2) for r in event(d2,y,list(range(2020,2026)),[2021,2022,2023],'tr')]
pd.DataFrame(ev).to_csv(O+'t26_es_bootstrap.csv',index=False)
# long pre-period event study (approved claims only; point estimates), relative to mean of FY2016-18
z=d1[(d1.fy>=2011)&(d1.fy<=2022)].copy(); yrs=list(range(2012,2023))
for t in yrs: z[f'e{t}']=((z.fy==t)&(z.tr==1)).astype(int)
mm=smf.glm('approvals ~ C(industry)+C(fy)+'+'+'.join(f'e{t}' for t in yrs),data=z,family=sm.families.Poisson(),offset=np.log(z.emp)).fit()
b={2011:0.0,**{t:mm.params[f'e{t}'] for t in yrs}}; rf=np.mean([b[2016],b[2017],b[2018]])
lp=pd.DataFrame({'fy':list(b),'ratio':[np.exp(v-rf) for v in b.values()]}); lp.to_csv(O+'t27_es_long.csv',index=False); print(lp.round(2).T.to_string())

# ---------- Table 1 aggregates ----------
d=pd.read_csv(O+'t6_industry_rates.csv')
P={'16–18':[2016,2017,2018],'19–22':[2019,2020,2021,2022],'23':[2023],'24–25':[2024,2025]}
def agg(sub):
    r={'emp23':sub[sub.fy==2023].emp.sum()/1e6}
    for k,fy in P.items():
        q=sub[sub.fy.isin(fy)]
        r['filed '+k]=q.claims.sum(); r['appr '+k]=q.approvals.sum(); r['rate '+k]=q.approvals.sum()/q.emp.sum()*1e6; r['ccvd '+k]=q.cvd_approvals.sum()
    return r
t1=[dict(unit=i,**agg(d[d.industry==i])) for i in d.industry.unique()]+[dict(unit='late subtotal',**agg(d[(d.late==1)])),dict(unit='early subtotal',**agg(d[(d.late==0)&(d.med==0)]))]
pd.DataFrame(t1).to_csv(S+'Table1_v11.csv',index=False); print(pd.DataFrame(t1).round(2).to_string())
T=pd.DataFrame(rows); T.to_csv(S+'TableR1_revised_main.csv',index=False)
