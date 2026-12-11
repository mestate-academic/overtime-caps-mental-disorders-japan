# -*- coding: utf-8 -*-
"""Monthly Labour Survey (毎月勤労統計調査, MHLW): scheduled overtime hours (所定外労働時間, hours per month,
establishments with 5+ employees, all employment types) and year-on-year change (前年度比, %), by industry, fiscal years 2016-2025.
Source: 毎月勤労統計調査 各年度分結果確報, 第2表 月間実労働時間及び出勤日数 (PDF summaries), e.g.
 FY2016 https://www.mhlw.go.jp/toukei/itiran/roudou/monthly/28/28-2fr/dl/pdf28fr.pdf
 FY2017 .../29/29-2fr/dl/pdf29fr.pdf   FY2018 .../30/30-2fr/dl/pdf30fr.pdf   FY2019 .../r01/01-19fr/dl/pdf19fr.pdf
 FY2020 .../r02/20fr/dl/pdf20fr.pdf     FY2021 .../r03/21fr/dl/pdf21fr.pdf   FY2022 .../r04/22fr/dl/pdf22fr.pdf
 FY2023 .../r05/23fr/dl/pdf23fr.pdf     FY2024 .../r06/24fr/dl/pdf24fr.pdf   FY2025 .../r07/25fr/dl/pdf25fr.pdf
Levels are not comparable across sample rotations and the 2024 benchmark revision; the published year-on-year
changes are computed by MHLW net of these breaks, so analyses use an index chained from the year-on-year changes.
宿泊飲食 = 飲食サービス業等 (宿泊業，飲食サービス業)."""
import pandas as pd
ind=['調査産業計','建設業','製造業','情報通信業','運輸業郵便業','卸売小売業','金融保険業','宿泊飲食','教育学習支援業','医療福祉']
lev={2016:[10.8,13.7,15.8,16.1,23.4,7.5,11.5,5.9,7.9,5.1],2017:[10.9,14.2,16.3,14.8,24.2,7.5,11.2,5.7,9.0,5.2],
2018:[10.7,14.3,16.2,13.7,23.1,7.5,10.9,5.8,9.5,5.2],2019:[10.5,14.7,14.6,15.2,23.1,7.6,11.7,5.7,9.2,5.2],
2020:[9.0,13.2,11.7,14.9,20.7,6.6,11.7,3.7,8.7,4.4],2021:[9.8,13.9,13.9,15.6,22.3,7.1,11.7,3.5,9.2,4.7],
2022:[10.2,13.8,14.2,15.6,22.8,7.3,12.0,5.1,9.9,5.1],2023:[10.0,13.4,13.4,15.5,22.5,7.1,12.2,5.1,10.6,5.0],
2024:[10.0,12.8,13.3,15.8,21.3,7.1,12.7,5.2,11.1,5.0],2025:[9.8,12.6,13.5,15.9,20.8,7.0,12.4,5.2,10.1,4.8]}
yoy={2016:[-0.7,0.2,-0.1,-8.0,-0.8,2.1,-1.7,3.0,2.0,0.0],2017:[0.4,3.8,2.9,-8.1,3.6,-0.1,-3.3,-3.1,13.9,1.7],
2018:[-1.6,-0.1,-0.8,-7.7,-3.7,0.9,-4.1,-0.6,10.3,-1.3],2019:[-2.5,2.3,-9.7,10.8,0.0,1.4,7.4,-1.0,-2.6,-0.8],
2020:[-13.9,-9.9,-19.8,-2.0,-10.5,-13.6,-0.3,-35.6,-5.8,-14.5],2021:[8.2,4.9,18.9,5.0,7.6,7.3,0.3,-6.0,6.3,4.9],
2022:[3.9,-1.1,2.2,0.7,2.2,2.6,3.0,47.4,7.2,8.6],2023:[-2.0,-2.6,-5.9,-1.2,-1.1,-2.1,1.4,0.8,5.0,-1.0],
2024:[-2.5,-5.0,-1.3,1.0,-5.7,-1.6,3.4,-1.4,-0.8,0.0],2025:[-2.1,-1.3,0.9,0.6,-2.5,-0.5,-2.6,-0.8,-8.7,-3.1]}
rows=[]
for k,i in enumerate(ind):
    idx=lev[2016][k]
    for fy in range(2016,2026):
        if fy>2016: idx=idx*(1+yoy[fy][k]/100)
        rows.append(dict(fy=fy,industry=i,overtime_h=lev[fy][k],yoy_pct=yoy[fy][k],overtime_index=round(idx,4)))
pd.DataFrame(rows).to_csv('data/maikin_overtime_by_industry_fy.csv',index=False)
