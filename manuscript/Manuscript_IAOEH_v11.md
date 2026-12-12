# Statutory overtime limits and compensated work-related mental disorders in Japan: a difference-in-differences study, 2016–2025

**Hironori Uematsu**¹

¹ Uematsu Occupational Physician's Office, Mestate LLC, Kyoto, Japan

**Corresponding author:** Hironori Uematsu, MD, PhD, MPH; e-mail: office@mestate.jp; ORCID: 0009-0006-9927-7473

**Author contributions** HU conceived and designed the study, collected and verified the data, performed the analyses and wrote the manuscript.

---

## Abstract

**Objective** Japan introduced statutory limits on overtime in April 2019 for large enterprises and April 2020 for smaller enterprises, and deferred their application to construction businesses and motor vehicle drivers until April 2024. We examined whether compensated work-related mental disorders declined in industries after the limits were applied.

**Methods** Using national workers' compensation statistics for fiscal years (FY) 2016–2025, we compared approved claims for mental disorders in six industries covered from 2019/2020 with those in construction and transport, where coverage was largely deferred, between FY2016–2018 and FY2019–2022 (primary analysis). Poisson difference-in-differences models were fitted, with wild cluster bootstrap inference. The limits applied to construction and transport in 2024 were examined in a secondary analysis. Recorded overtime was examined in the same groups and periods.

**Results** We found no clear evidence of a relative decline in approved claims after the 2019/2020 limits (incidence rate ratio 1.19, 95% CI 0.90–1.63) or after the 2024 limits (1.10, 0.93–1.50). The estimated relative change in average recorded overtime was −2.0% (95% CI −27.8 to 36.8) after 2019/2020 and −8.8% (−19.2 to 3.4) after 2024. Before the limits, 17% of approved claims were classified under working-time events, and 37% involved an average of at least 80 h of overtime per month.

**Conclusions** In this industry-level analysis, compensated mental disorders showed no clear relative decline after statutory overtime limits were applied. Because the estimates were imprecise and industry averages may obscure changes among workers with very long hours, the findings do not establish whether the limits improved workers' mental health.

**Keywords** Working hours · Overtime regulation · Workers' compensation · Mental disorders · Natural experiment · Japan

---

## Introduction

Long working hours are an established occupational hazard. The WHO/ILO Joint Estimates attributed about 745,000 deaths from ischaemic heart disease and stroke in 2016 to working 55 h or more per week (Pega et al. 2021). Evidence on the mental health consequences of long working hours is less consistent. A WHO/ILO systematic review judged the evidence that long working hours cause depression to be inadequate (Rugulies et al. 2021), whereas a meta-analysis of cohort studies found a modest association with depressive symptoms that was stronger in Asian countries (Virtanen et al. 2018).

Many countries limit working time by law. The European Union restricts average weekly working time to 48 h (European Parliament and Council 2003), and the Republic of Korea lowered its statutory limit from 68 to 52 h per week between 2018 and 2021 (Carcillo et al. 2024). Whether such limits prevent work-related mental disorders is difficult to study, because nationwide reforms often leave few suitable comparison groups.

Japan's phased implementation of overtime limits provides an opportunity to compare industries with different implementation schedules. The country had no binding limit on overtime until the Work Style Reform Act of 2018 (MHLW 2018). The Act limits overtime to 45 h per month and 360 h per year. Under a special agreement, overtime may reach 720 h per year, but overtime and holiday work combined must be less than 100 h in any month and must not exceed 80 h per month on average over any 2–6 months. Violations are punishable. The limits applied to large enterprises from April 2019 and to small and medium-sized enterprises from April 2020. Their application to construction businesses, motor vehicle drivers and physicians was deferred until April 2024 (MHLW 2024). For five years, therefore, most industries were subject to statutory overtime limits while coverage in construction and transport was largely deferred.

Previous evaluations of the limits examined working hours and self-reported well-being. Burdin et al. (2024) reported that paid overtime fell by about one quarter in firms affected by the 2019 limits, although some male workers replaced it with unpaid overtime. Using an individual-level panel that excluded the occupations with deferred coverage, Kawaguchi and Ogawa (2026) observed that weekly hours fell by about 8 h among workers who had previously worked long hours, and that self-reported fatigue and depressive symptoms decreased. Jiang and Sasaki (2026) found fewer months with overtime above 45 or 80 h among workers likely to work long hours. An earlier reform that raised the overtime wage premium shortened hours and improved mental health (Kohara and Noda 2023), and the 2014 act to prevent overwork-related disorders, which set no limit on hours, was followed by a decrease in compensated cerebrovascular and cardiovascular diseases (Lin et al. 2020). None of these studies examined mental disorders that were clinically diagnosed and recognised as work-related, and neither did the government's own evaluation of the limits (MHLW 2025a).

In Japan, work-related mental disorders are monitored through workers' compensation. The Ministry of Health, Labour and Welfare (MHLW) publishes annual counts of filed and approved claims by industry (MHLW 2026a). Approved claims have increased every year since FY2018 (Takahashi 2019; MHLW 2026a), and detailed analyses of compensated cases have described the overtime and other adverse events that preceded them (Yamauchi et al. 2018; Nishimura et al. 2022). These statistics also reflect the criteria by which claims are recognised, which were revised in 2020 and 2023 (MHLW 2020, 2023a), and workers' propensity to file claims.

This study aimed to examine whether approved claims for work-related mental disorders declined in industries after statutory overtime limits were applied, relative to industries where coverage was deferred. To aid interpretation, we also examined recorded overtime hours in the same industry groups.

## Methods

### Study design and data sources

This was a quasi-experimental study using publicly available aggregate statistics for FY2016–2025 (April 2016 to March 2026). The study is reported according to the STROBE statement (von Elm et al. 2007).

The number of claims filed and the number of claims approved for mental disorders and for cerebrovascular and cardiovascular diseases (CCVD), by industry, were transcribed from the annual reports of the MHLW (MHLW 2026a). National approved claims for mental disorders by precipitating event and by average monthly overtime were taken from the same reports. Each report lists the current and the previous fiscal year, and overlapping years were cross-checked. Approved claims were also checked against a ministry compilation (MHLW 2021a), and the industry counts summed to the published national totals in every year (Online Resource 1, Table S1). Counts refer to the fiscal year in which a claim was filed or decided, not to the year of onset, and are those of the main tables of the reports, which do not include the few claims assessed under the provision for workers with multiple employers introduced in 2020.

The study period began in FY2016 because filed claims and CCVD claims by industry were transcribed from that year. Approved claims for mental disorders by industry were available from FY2011 and were used in a sensitivity analysis.

The denominators were the numbers of employed persons by industry from the Labour Force Survey (Statistics Bureau of Japan 2026). These are calendar-year averages; the average for each calendar year was used for the fiscal year beginning in April of that year. Recorded overtime was the monthly number of non-scheduled hours worked per employee in establishments with five or more employees, by industry and fiscal year, from the Monthly Labour Survey (MHLW 2026b). Non-scheduled hours include early starts, overtime and work on days off, and are not identical to overtime as defined in the Labour Standards Act. Because the published levels are affected by a revision of the benchmark in 2024, we constructed an index for each industry by chaining the year-on-year changes published by the MHLW, which remove the effect of that revision. Discontinuities caused by the partial rotation of the sample in January of each year are not removed.

### Industry groups

We classified industries according to the predominant timing of regulatory coverage. The deferred-coverage group comprised construction and transport and postal services. The early-coverage group comprised the six industries that were subject to the limits from April 2019/2020 and for which counts and denominators were available throughout the period: manufacturing; wholesale and retail trade; finance and insurance; education and learning support; information and communications; and accommodation and food services. The medical, health care and welfare sector was excluded from both groups, because physicians were covered only from 2024 while its other workers were covered from 2019/2020; it is shown in Fig. 1 for reference.

These groups did not correspond exactly to individual coverage. In construction, the deferral applied to the whole business, including head and branch offices (MHLW 2023b). For driving, it applied to the occupation of driver in any industry (MHLW 2024). Consequently, office and warehouse workers in transport were covered from 2019/2020, and drivers employed in the early-coverage industries were not covered until 2024. The direction and magnitude of any resulting bias are uncertain. The estimated association therefore relates the predominant legal status of an industry to its rate of compensated disorders.

Fiscal years were classified according to the statutory implementation dates (1 April 2019, 2020 and 2024). Actual coverage was phased in, not only by enterprise size but also because labour–management agreements concluded before an implementation date remained valid for up to one year (MHLW 2019).

### Primary analysis: the limits of April 2019/2020

The early-coverage industries were the exposed group and the deferred-coverage industries were the comparison group. The pre-implementation period was FY2016–2018 and the post-implementation period was FY2019–2022. The post-implementation period ended in FY2022 because the recognition criteria for mental disorders were revised in September 2023, when harassment by customers was added as a precipitating event (MHLW 2023a). This revision coincided with a marked increase in approved claims and could have affected the two groups differently. This choice was made during the revision of an earlier version of the analysis, in which FY2023 had been included; the results with FY2023 are reported as a sensitivity analysis.

### Secondary analysis: the limits of April 2024

The deferred-coverage industries were the exposed group and the early-coverage industries were the comparison group. The pre-implementation period was FY2021–2023 and the post-implementation period was FY2024–2025. This analysis has a weaker design than the primary analysis, because the comparison group was already covered. Such a comparison is valid only if the effect of the earlier limits on the comparison group was no longer changing over time (Goodman-Bacon 2021; Roth et al. 2023). The pre-implementation period also includes FY2023, when the recognition criteria were revised. For these reasons, the results of the secondary analysis are regarded as descriptive.

### Outcomes

The primary outcome was the number of approved claims for mental disorders, that is, claims that the Labour Standards Inspection Office recognised as work-related. Secondary outcomes were the number of claims filed for mental disorders, whether or not they were later approved, which reflects workers' awareness and propensity to claim as well as the occurrence of illness, and approved and filed claims for CCVD. We examined CCVD claims as a secondary comparison outcome because long working hours are an important consideration in their recognition (MHLW 2021b), and industry-average working hours have been associated with compensated CCVD rates in Taiwan (Lin et al. 2018). Changes in the recognition criteria for CCVD in 2021 and delays between onset and the compensation decision limit their usefulness as an indicator of changes in exposure.

Recorded overtime was examined as a supplementary, industry-average assessment of exposure.

### Statistical analysis

For each outcome, we fitted a Poisson regression model to the annual counts by industry. The model included indicator variables for industries and for fiscal years, the logarithm of the number of employed persons as an offset, and one term indicating the exposed group in the post-implementation period. Exponentiating the coefficient of this term gives an incidence rate ratio (IRR): the change in the rate from the pre-implementation to the post-implementation period in the exposed group, divided by the corresponding change in the comparison group. An IRR below 1 indicates that the rate declined in the exposed group relative to the comparison group. For recorded overtime, a linear model with the same indicator variables was fitted by ordinary least squares to the logarithm of the index, with industries weighted equally; the coefficient β is reported as a percentage change, 100[exp(β) − 1].

The difference-in-differences design assumes that, without the limits, the rates in the two groups would have changed in parallel on the multiplicative (ratio) scale. To examine this assumption, we estimated the ratio of the rates in the two groups for each fiscal year and expressed it relative to its geometric mean over the pre-implementation period (event-study analysis).

Each analysis included only eight industries, of which two formed the comparison group (primary analysis) or the exposed group (secondary analysis). With few clusters, conventional methods may underestimate uncertainty (Bertrand et al. 2004; Cameron et al. 2008). We therefore obtained 95% confidence intervals (CIs) and *p* values with the wild cluster bootstrap, with industries as clusters, six-point weights and 9999 replications (Kline and Santos 2012; Webb 2023). CIs were obtained by inverting the bootstrap test over a range of values that was widened until values at both ends were rejected. The same method was used for the yearly ratios of the event-study analysis. Coverage of these intervals is not guaranteed when only two clusters are in one group (MacKinnon and Webb 2018).

Sensitivity analyses were conducted for approved claims in the primary analysis. First, FY2023 was added to the post-implementation period. Second, FY2020 and FY2021 were excluded, because the COVID-19 pandemic affected industries unequally. Third, FY2019 was excluded, because only large enterprises were covered in that year. Fourth, the pre-implementation period was extended back to FY2015, FY2014, FY2013, FY2012 and FY2011. Fifth, the number of employees was used as the denominator; this excludes self-employed and family workers, most of whom are not covered by workers' compensation insurance unless they enrol voluntarily. Sixth, each of the two comparison industries was used alone; because the comparison group then consists of a single industry, only point estimates are reported. For recorded overtime, the model was also fitted with industries weighted by their pre-implementation employment.

As an approximate measure of statistical precision, we calculated the relative decline detectable with 80% power at a two-sided significance level of 5% under a normal approximation, using a standard error derived from the width of the bootstrap CI.

Approved claims by precipitating event were grouped into six categories: harassment; change in workload; working time (overtime of 80 h or more in a month, or continuous work for 2 weeks or more); accidents and injuries; special events; and other events. From a separate table of the same reports, we obtained the number of approved claims for which average overtime during the assessment period was 80 h or more per month.

Analyses were performed with Python 3 and statsmodels 0.15. The transcribed data and all code are publicly available (see Data availability). A large language model (Claude Fable 5.2, Anthropic) was used to assist in writing the analysis code, in checking the analyses and in drafting and editing the manuscript. The author reviewed and verified all code, results and text and takes full responsibility for the content.

## Results

### Trends in compensated mental disorders

The number of approved claims for mental disorders in Japan increased from 498 in FY2016 to 1082 in FY2025. The rate of approved claims per million employed persons increased from 7.2 to 12.6 in the early-coverage industries and from 11.9 to 24.5 in the deferred-coverage industries (Fig. 1). The increase was steepest from FY2023 onwards, particularly in the deferred-coverage industries (Table 1). The number of approved claims for CCVD was 260 in FY2016 and 217 in FY2025.

### Primary analysis: the limits of April 2019/2020

Between FY2016–2018 and FY2019–2022, the annual rate of approved claims for mental disorders changed from 7.1 to 8.5 per million in the early-coverage industries and from 12.3 to 12.4 per million in the deferred-coverage industries (Table 1). We found no clear evidence of a relative decline in the early-coverage industries (IRR 1.19, 95% CI 0.90–1.63; Table 2). The corresponding estimate for filed claims was similar (IRR 1.15, 95% CI 0.90–1.49). The IRRs for approved and filed claims for CCVD were close to 1, with wide CIs (1.03, 0.39–1.64, and 0.98, 0.72–1.25, respectively).

In the event-study analysis, the ratios in the three pre-implementation years were 1.04 (95% CI 0.84–1.28), 0.94 (0.81–1.15) and 1.02 (0.78–1.30) (Fig. 2a; Online Resource 1, Table S2). In the four post-implementation years, the ratios were between 1.06 and 1.27, and all CIs included 1. Over a longer period, however, the ratio had not been constant: relative to FY2016–2018, it was between 1.18 and 1.58 in FY2011–2013 (Online Resource 1, Fig. S2).

The estimated relative change in recorded overtime was −2.0% (95% CI −27.8 to 36.8; Table 2), with substantial uncertainty about both its direction and its magnitude. The geometric mean of the overtime index decreased by 5.7% in the early-coverage industries and by 3.8% in construction and transport (Online Resource 1, Fig. S1a). When industries were weighted by employment, the estimate was −5.8% (95% CI −32.6 to 28.2).

In the sensitivity analyses for approved claims, the IRR was 1.07 (95% CI 0.77–1.50) when FY2023 was included, 1.24 (0.86–1.98) when FY2020–2021 were excluded, 1.16 (0.87–1.62) when FY2019 was excluded and 1.18 (0.91–1.62) with employees as the denominator (Online Resource 1, Table S3). When the pre-implementation period was extended, the IRR decreased from 1.15 (0.88–1.44) with FY2015–2018 to 1.05 (0.78–1.33) with FY2012–2018. The point estimate was 1.35 when construction alone was the comparison group and 1.07 when transport and postal services alone was the comparison group. No analysis gave a point estimate below 1. The lower confidence limit was 0.90 in the primary model and ranged from 0.77 to 0.91 across the sensitivity analyses. The approximate minimum detectable decline was 35% (Online Resource 1, Table S4).

### Secondary analysis: the limits of April 2024

The estimated relative change in recorded overtime in the deferred-coverage industries after April 2024 was −8.8% (95% CI −19.2 to 3.4; Table 2), and −6.9% (−24.1 to 10.0) when industries were weighted by employment. The relative decline was already apparent in FY2022 (Online Resource 1, Fig. S1b).

We found no clear evidence of a relative decline in approved claims for mental disorders in the deferred-coverage industries (IRR 1.10, 95% CI 0.93–1.50). The IRRs were 0.94 (0.85–1.21) for filed claims and 0.96 (0.59–1.23) for approved claims for CCVD.

In the event-study analysis, the ratio for approved claims increased in FY2023, the year before implementation (1.32, 95% CI 1.19–1.69), and was 1.08 (0.84–1.55) in FY2024 and 1.18 (0.92–1.73) in FY2025 (Fig. 2b). The parallel-trends assumption is therefore doubtful for this analysis, and the estimate depended on the pre-implementation period: when FY2023 was excluded, the IRR was 1.30 (95% CI 1.06–2.00).

### Precipitating events and overtime in approved claims

In FY2016–2018, before the limits, 245 of 1469 approved claims (17%) were classified under the two working-time events (Table 3). In a separate tabulation of the same claims, 542 (37%) involved an average of 80 h or more of overtime per month during the assessment period.

Over the decade, the number of approved claims classified under working-time events did not increase (86 in FY2016 and 70 in FY2025), while the number classified under harassment increased from 103 to 538. Harassment-related categories accounted for 195 of the 346 additional approved claims between FY2022 and FY2024. Of these, 108 were recorded under the category of harassment by customers, which was introduced in September 2023. Because categories were added or redefined in 2020 and 2023, the counts are not comparable over time.

## Discussion

### Main findings

In this analysis of 10 years of national workers' compensation statistics, we found no clear evidence that approved claims for work-related mental disorders declined in industries after statutory overtime limits were applied, relative to industries where coverage was deferred. The estimates were imprecise: the data were compatible with a modest relative decline as well as with a relative increase. Estimates of the accompanying changes in average recorded overtime were also imprecise.

### Interpretation

These findings do not establish whether the limits affected workers' mental health. Three considerations limit their interpretation.

First, the study had limited precision. With eight industries, the primary analysis could reliably detect only a relative decline of roughly one third, and the range of compatible effects depended on the study period. The lower confidence limit was 0.90 in the primary model but as low as 0.77 when FY2023 was included.

Second, the industry averages provide limited information about changes in very long working hours. The estimated relative change in average recorded overtime was small after the 2019/2020 limits, but its CI was wide, and average non-scheduled hours do not describe the upper end of the distribution, where the limits bind. Individual-level studies have reported that the 2019 limits reduced the probability of very long overtime among workers likely to work long hours, even where average effects were small (Jiang and Sasaki 2026; Kawaguchi and Ogawa 2026). A reduction in the number of workers with very long hours, and any associated reduction in illness, may therefore not be visible in comparisons of industry averages. In addition, some workers in each industry group had a legal status different from that of their industry.

Third, the share of compensated mental disorders that could be prevented by limits on overtime is unknown. Before the limits, 17% of approved claims were classified under two specific working-time events. This proportion does not represent the fraction of claims attributable to long working hours: in a separate tabulation, 37% of approved claims involved an average of at least 80 h of overtime per month, and long working hours may contribute to claims classified under other events. Neither proportion can be interpreted as a preventable fraction, and both refer to all industries in Japan, not to the industries studied.

Compliance and measurement should also be considered. In FY2024, labour standards inspectors found illegal overtime in 42.4% of 26,512 workplaces suspected of long working hours, and working time was not adequately recorded in 15.1% (MHLW 2025b). Working hours reported by households have long exceeded those reported by employers, which is usually attributed to unpaid overtime (Morioka 2016), and some workers replaced paid with unpaid overtime after the limits (Burdin et al. 2024). Changes in recorded hours may therefore differ from changes in actual hours.

Finally, compensation statistics reflect recognition and claiming as well as illness. The revision of the recognition criteria in September 2023 was followed by an increase in national approved claims, with considerable variation across industries; the primary analysis ended before this revision, but the secondary analysis did not. Claims are counted in the year of the decision, so approved claims in the first years after implementation include disorders that began earlier. Compensated CCVD showed no clear change, but the counts were small, the CIs were wide and the recognition criteria changed in 2021.

### Comparison with previous studies

Previous studies of the 2019 limits found reductions in paid overtime (Burdin et al. 2024), in very long overtime (Jiang and Sasaki 2026) and in self-reported fatigue and depressive symptoms (Kawaguchi and Ogawa 2026). Our study examined an outcome that these studies did not, namely mental disorders that were diagnosed and recognised as work-related, and included the industries with deferred coverage. Lin et al. (2020) used data from Japanese industry groups to examine changes following the 2014 act and the potential mediating role of working hours for compensated CCVD; our study instead used differences in the timing of statutory limits across industry groups.

In compensated cases from FY2010–2014, long working hours were the most frequent event among men (Yamauchi et al. 2018), whereas harassment-related categories have accounted for much of the recent increase in approved claims. This is in line with evidence that workplace bullying is associated with depression (Verkuil et al. 2015), although changes in classification and recognition practices preclude attributing the increase to changes in exposure alone. Among compensated suicide cases, overtime patterns differed according to the accompanying adverse events (Nishimura et al. 2022), which suggests that different combinations of working hours and psychosocial exposures contribute to compensated cases. Japan introduced mandatory measures to prevent workplace harassment for large enterprises in 2020 and extended them to smaller enterprises in 2022; an evaluation of the initial implementation reported a reduction in self-reported harassment (Motegi 2021). Measures against harassment by customers became mandatory in October 2026 (MHLW 2025d), after the study period.

### Strengths and limitations

The study has several strengths. It used complete national statistics over 10 years. The primary analysis had a comparison group with deferred coverage and ended before a major revision of the recognition criteria. Recorded overtime was examined in the same industry groups and periods. We used wild cluster bootstrap inference to address the limited number of industries, although uncertainty remains substantial with only two industries in one comparison group.

The study also has limitations. First, it was an ecological study of eight industries, and the estimates were imprecise. Second, exposure was defined by the predominant legal status of an industry; individual coverage and actual working hours were not measured, and coverage was phased in. Third, the ratio of rates between the groups had not been constant before FY2016, and the estimate became smaller, although it remained above 1, when earlier years were included; the parallel-trends assumption cannot be verified. The end of the primary post-implementation period was chosen after an earlier analysis. Fourth, the secondary analysis used a comparison group that was already covered and had only two post-implementation years. Fifth, workers' compensation statistics include only disorders that were claimed and recognised, and the recognition criteria for mental disorders (2020, 2023) and CCVD (2021) changed during the period (MHLW 2020, 2021b, 2023a). Earlier revisions of criteria were followed by large increases in recognised cases (Lin et al. 2017), and effects that differed between industries would bias the estimates. Sixth, recorded overtime was an industry average of non-scheduled hours and not a measure of overtime above the statutory limits. Seventh, approved claims by precipitating event and by overtime were available only for the whole country. Eighth, the denominators were not standardised for age or sex.

### Implications

The annual compensation statistics are widely reported in Japan and are sometimes mentioned in the debate on working-time regulation. In October 2025, the government instructed the MHLW to consider relaxing the regulation (MHLW 2025c), and a revision of the guidance for labour inspection of overtime, announced in August 2026, took effect in September 2026 (MHLW 2026c). The present results show that comparisons of these statistics between industries are too imprecise to determine whether the limits protect mental health; they provide no evidence that the limits are unnecessary. Future evaluations should examine the working hours of individual workers, particularly at the upper end of the distribution and including unrecorded overtime, alongside clinically assessed mental health outcomes.

## Conclusions

In this industry-level analysis of Japanese workers' compensation statistics, we found no clear evidence of a relative decline in approved claims for work-related mental disorders following the introduction of statutory overtime limits in 2019/2020. Estimates of changes in recorded overtime were imprecise, and industry averages may have obscured changes among workers with particularly long working hours. Changes in recognition criteria and the limited number of industries further complicate interpretation. These findings do not establish whether overtime regulation improved workers' mental health.

---

## Declarations

**Funding** No funding was received for conducting this study.

**Competing interests** The author is the representative of Mestate LLC, which provides contracted occupational physician services to companies, and works as a physician at Nara Central Hospital. The author has no other competing interests to declare.

**Ethics approval** This study used only publicly available aggregate statistics that contain no information on individuals. Such research is outside the scope of the Ethical Guidelines for Medical and Biological Research Involving Human Subjects in Japan (MEXT et al. 2021), and ethical approval was not required.

**Consent to participate / Consent to publish** Not applicable.

**Data availability** All data are publicly available from the Ministry of Health, Labour and Welfare and the Statistics Bureau of Japan. The transcribed datasets and the analysis code are available at https://github.com/mestate-academic/overtime-caps-mental-disorders-japan.

---

## References

Bertrand M, Duflo E, Mullainathan S (2004) How much should we trust differences-in-differences estimates? Q J Econ 119:249–275. https://doi.org/10.1162/003355304772839588

Burdin G, Kambayashi R, Kato T (2024) The impact of overtime limits on firms and workers: evidence from Japan's Work Style Reform. IZA Discussion Paper No. 17583. Institute of Labor Economics, Bonn

Cameron AC, Gelbach JB, Miller DL (2008) Bootstrap-based improvements for inference with clustered errors. Rev Econ Stat 90:414–427. https://doi.org/10.1162/rest.90.3.414

Carcillo S, Hijzen A, Thewissen S (2024) The limitations of overtime limits to reduce long working hours: evidence from the 2018 to 2021 working time reform in Korea. Br J Ind Relat 62:98–126. https://doi.org/10.1111/bjir.12743

European Parliament and Council (2003) Directive 2003/88/EC of 4 November 2003 concerning certain aspects of the organisation of working time. Off J Eur Union L299:9–19

Goodman-Bacon A (2021) Difference-in-differences with variation in treatment timing. J Econom 225:254–277. https://doi.org/10.1016/j.jeconom.2021.03.014

Jiang M, Sasaki S (2026) Do overtime regulations reduce overtime work in Japan? J Jpn Int Econ 81:101436. https://doi.org/10.1016/j.jjie.2026.101436

Kawaguchi D, Ogawa K (2026) Can capping overtime improve worker welfare? Evidence from Japan's 2019 labor reform. RIETI Discussion Paper 26-E-034. Research Institute of Economy, Trade and Industry, Tokyo

Kline P, Santos A (2012) A score based approach to wild bootstrap inference. J Econom Methods 1:23–41. https://doi.org/10.1515/2156-6674.1006

Kohara M, Noda T (2023) The causal effects of working time on mental health: the effectiveness of the law reform raising the overtime wage penalty. Pac Econ Rev 28:638–664. https://doi.org/10.1111/1468-0106.12441

Lin RT, Lin CK, Christiani DC et al (2017) The impact of the introduction of new recognition criteria for overwork-related cardiovascular and cerebrovascular diseases: a cross-country comparison. Sci Rep 7:167. https://doi.org/10.1038/s41598-017-00198-5

Lin RT, Chien LC, Kawachi I (2018) Nonlinear associations between working hours and overwork-related cerebrovascular and cardiovascular diseases (CCVD). Sci Rep 8:9694. https://doi.org/10.1038/s41598-018-28141-2

Lin RT, Liang YW, Takahashi M et al (2020) Effect of implementing an overwork-prevention act on working hours and overwork-related disease: a mediation analysis. J Occup Health 62:e12148. https://doi.org/10.1002/1348-9585.12148

MacKinnon JG, Webb MD (2018) The wild bootstrap for few (treated) clusters. Econom J 21:114–135. https://doi.org/10.1111/ectj.12107

MEXT, MHLW, METI (Ministry of Education, Culture, Sports, Science and Technology; Ministry of Health, Labour and Welfare; Ministry of Economy, Trade and Industry) (2021) Ethical guidelines for medical and biological research involving human subjects (partially revised 2023). Tokyo

MHLW (Ministry of Health, Labour and Welfare) (2018) Act on the arrangement of related acts to promote work style reform (Act No. 71 of 2018). MHLW, Tokyo

MHLW (2019) Upper limits on overtime work: an explanatory guide. MHLW, Tokyo (in Japanese)

MHLW (2020) Amendment of the recognition criteria for mental disorders caused by psychological burden. Notification Kihatsu 0529 No. 1, 29 May 2020. MHLW, Tokyo (in Japanese)

MHLW (2021a) Status of workers' compensation for mental disorders. Material 2, 1st meeting of the expert committee on the recognition criteria for mental disorders, 6 December 2021. MHLW, Tokyo (in Japanese)

MHLW (2021b) Recognition criteria for cerebrovascular and ischaemic heart diseases caused by work. Notification Kihatsu 0914 No. 1, 14 September 2021. MHLW, Tokyo (in Japanese)

MHLW (2023a) Recognition criteria for mental disorders caused by psychological burden. Notification Kihatsu 0901 No. 2, 1 September 2023. MHLW, Tokyo (in Japanese)

MHLW (2023b) Questions and answers on the upper limits on overtime work in the construction industry. Labour Standards Bureau, MHLW, Tokyo (in Japanese)

MHLW (2024) Upper limits on overtime work for construction, drivers, physicians and others. https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/gyosyu/topics/01.html. Accessed 12 December 2026 (in Japanese)

MHLW (2025a) Ex-post evaluation of regulation: upper limits on overtime work (Article 36 of the Labour Standards Act). MHLW, Tokyo (in Japanese)

MHLW (2025b) Results of inspections of workplaces suspected of long working hours, fiscal year 2024. MHLW, Tokyo (in Japanese)

MHLW (2025c) Press conference of the Minister of Health, Labour and Welfare, 22 October 2025. MHLW, Tokyo (in Japanese)

MHLW (2025d) Act partially amending the act on comprehensive promotion of labour policies (Act No. 63 of 2025). MHLW, Tokyo (in Japanese)

MHLW (2026a) Status of workers' compensation for karoshi and related disorders, fiscal years 2016–2025 (annual reports). MHLW, Tokyo (in Japanese)

MHLW (2026b) Monthly Labour Survey, final results for fiscal years 2016–2025 (annual reports), Table 2. MHLW, Tokyo (in Japanese)

MHLW (2026c) Revision of the guidance on consultation, support and inspection concerning overtime work (press release, 19 August 2026). MHLW, Tokyo (in Japanese)

Morioka K (2016) Labour–management autonomy and legal regulation in the determination of working hours. Jpn J Labour Stud 58(677):53–63 (in Japanese)

Motegi H (2021) Does harassment prevention law reduce harassment in workplaces? Works Discussion Paper No. 55. Recruit Works Institute, Tokyo. https://doi.org/10.34391/works.55.0_1

Nishimura Y, Yamauchi T, Sasaki T, Yoshikawa T, Takahashi M (2022) Overtime working patterns and adverse events in work-related suicide cases: hierarchical cluster analysis of national compensation data in Japan (fiscal year 2015–2016). Int Arch Occup Environ Health 95:887–895. https://doi.org/10.1007/s00420-021-01760-5

Pega F, Náfrádi B, Momen NC et al (2021) Global, regional, and national burdens of ischemic heart disease and stroke attributable to exposure to long working hours for 194 countries, 2000–2016: a systematic analysis from the WHO/ILO Joint Estimates of the Work-related Burden of Disease and Injury. Environ Int 154:106595. https://doi.org/10.1016/j.envint.2021.106595

Roth J, Sant'Anna PHC, Bilinski A, Poe J (2023) What's trending in difference-in-differences? A synthesis of the recent econometrics literature. J Econom 235:2218–2244. https://doi.org/10.1016/j.jeconom.2023.03.008

Rugulies R, Sørensen K, Di Tecco C et al (2021) The effect of exposure to long working hours on depression: a systematic review and meta-analysis from the WHO/ILO Joint Estimates of the Work-related Burden of Disease and Injury. Environ Int 155:106629. https://doi.org/10.1016/j.envint.2021.106629

Statistics Bureau of Japan (2026) Labour Force Survey, basic tabulation, annual averages 2011–2025. Statistics Bureau of Japan, Tokyo

Takahashi M (2019) Sociomedical problems of overwork-related deaths and disorders in Japan. J Occup Health 61:269–277. https://doi.org/10.1002/1348-9585.12016

Verkuil B, Atasayi S, Molendijk ML (2015) Workplace bullying and mental health: a meta-analysis on cross-sectional and longitudinal data. PLoS One 10:e0135225. https://doi.org/10.1371/journal.pone.0135225

Virtanen M, Jokela M, Madsen IEH et al (2018) Long working hours and depressive symptoms: systematic review and meta-analysis of published studies and unpublished individual participant data. Scand J Work Environ Health 44:239–250. https://doi.org/10.5271/sjweh.3712

von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet 370:1453–1457. https://doi.org/10.1016/S0140-6736(07)61602-X

Webb MD (2023) Reworking wild bootstrap-based inference for clustered errors. Can J Econ 56:839–858. https://doi.org/10.1111/caje.12661

Yamauchi T, Sasaki T, Yoshikawa T et al (2018) Differences in work-related adverse events by sex and industry in cases involving compensation for mental disorders and suicide in Japan from 2010 to 2014. J Occup Environ Med 60:e178–e182. https://doi.org/10.1097/JOM.0000000000001283

---

## Tables

**Table 1** Employment and workers' compensation claims in the industries studied, by period

| Industry | Employed, million^a^ | Mental disorders: filed claims // 2016–18 | Mental disorders: filed claims // 2019–22 | Mental disorders: approved claims // 2016–18 | Mental disorders: approved claims // 2019–22 | Mental disorders: approved claims // 2023 | Mental disorders: approved claims // 2024–25 | Approved claims per million per year^b^ // 2016–18 | Approved claims per million per year^b^ // 2019–22 | Approved claims per million per year^b^ // 2023 | Approved claims per million per year^b^ // 2024–25 | CCVD: approved claims // 2016–18 | CCVD: approved claims // 2019–22 |
|------------------------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| **Deferred-coverage industries (limits from April 2024)** | | | | | | | | | | | | | |
| Construction | 4.83 | 351 | 462 | 150 | 174 | 82 | 179 | 10.0 | 8.9 | 17.0 | 18.7 | 49 | 91 |
| Transport and postal services | 3.49 | 515 | 805 | 158 | 243 | 101 | 214 | 15.5 | 17.4 | 28.9 | 31.0 | 290 | 241 |
| Subtotal | 8.32 | 866 | 1267 | 308 | 417 | 183 | 393 | 12.3 | 12.4 | 22.0 | 23.9 | 339 | 332 |
| **Early-coverage industries (limits from April 2019/2020)** | | | | | | | | | | | | | |
| Manufacturing | 10.55 | 889 | 1422 | 260 | 400 | 121 | 319 | 8.2 | 9.5 | 11.5 | 15.3 | 93 | 76 |
| Wholesale and retail trade | 10.41 | 708 | 1248 | 190 | 313 | 103 | 236 | 5.9 | 7.4 | 9.9 | 11.4 | 88 | 118 |
| Finance and insurance | 1.55 | 177 | 282 | 29 | 48 | 12 | 33 | 5.9 | 7.3 | 7.7 | 10.6 | 2 | 3 |
| Education and learning support | 3.44 | 152 | 324 | 31 | 66 | 22 | 48 | 3.3 | 4.8 | 6.4 | 6.8 | 8 | 12 |
| Information and communications | 2.78 | 286 | 461 | 84 | 117 | 25 | 71 | 13.1 | 11.7 | 9.0 | 12.0 | 19 | 17 |
| Accommodation and food services | 3.98 | 246 | 415 | 93 | 168 | 49 | 139 | 7.8 | 10.7 | 12.3 | 16.9 | 80 | 62 |
| Subtotal | 32.71 | 2458 | 4152 | 687 | 1112 | 332 | 846 | 7.1 | 8.5 | 10.1 | 12.8 | 290 | 288 |
| **Excluded from both groups** | | | | | | | | | | | | | |
| Medical, health care and welfare^c^ | 9.10 | 935 | 2115 | 232 | 532 | 219 | 562 | 9.4 | 15.1 | 24.1 | 30.1 | 18 | 33 |

CCVD, cerebrovascular and cardiovascular diseases. Periods are fiscal years (April to March): 2016–18 and 2019–22 are the pre-implementation and post-implementation periods of the primary analysis; the recognition criteria for mental disorders were revised in fiscal year 2023; 2024–25 follows the limits of April 2024. ^a^ Employed persons, annual average in 2023 (Labour Force Survey). ^b^ Approved claims for mental disorders per million employed persons per year. ^c^ Physicians were covered from April 2024 and other workers from April 2019/2020.

**Table 2** Difference-in-differences estimates for compensated disorders and recorded overtime

| Outcome | Estimate | 95% CI^a^ | *p*^a^ |
|---|---|---|---|
| **Primary analysis (limits of April 2019/2020): early-coverage industries vs deferred-coverage industries; FY2016–2018 vs FY2019–2022** | | | |
| Mental disorders, approved claims (IRR) | 1.19 | 0.90–1.63 | 0.13 |
| Mental disorders, filed claims (IRR) | 1.15 | 0.90–1.49 | 0.11 |
| CCVD, approved claims (IRR) | 1.03 | 0.39–1.64 | 0.93 |
| CCVD, filed claims (IRR) | 0.98 | 0.72–1.25 | 0.90 |
| Recorded overtime hours (change, %) | −2.0 | −27.8 to 36.8 | 0.75 |
| **Secondary analysis (limits of April 2024): deferred-coverage industries vs early-coverage industries; FY2021–2023 vs FY2024–2025** | | | |
| Mental disorders, approved claims (IRR) | 1.10 | 0.93–1.50 | 0.16 |
| Mental disorders, filed claims (IRR) | 0.94 | 0.85–1.21 | 0.17 |
| CCVD, approved claims (IRR) | 0.96 | 0.59–1.23 | 0.76 |
| CCVD, filed claims (IRR) | 0.98 | 0.85–1.10 | 0.61 |
| Recorded overtime hours (change, %) | −8.8 | −19.2 to 3.4 | 0.09 |

IRR, incidence rate ratio; CI, confidence interval; CCVD, cerebrovascular and cardiovascular diseases; FY, fiscal year. The IRR is the change in the rate from the pre-implementation to the post-implementation period in the newly covered group divided by the corresponding change in the comparison group; a value below 1 indicates a relative decline in the newly covered group. IRRs were estimated by Poisson regression with indicator variables for industries and fiscal years and the logarithm of employed persons as offset. The change in recorded overtime was estimated by linear regression of the logarithm of an index of monthly non-scheduled hours worked (Monthly Labour Survey), with the same indicator variables and industries weighted equally. ^a^ Wild cluster bootstrap with industries as clusters (eight clusters, 9999 replications); CIs by test inversion.

**Table 3** Approved claims for mental disorders in Japan by precipitating event, FY2016–2025

| Precipitating event | Number of approved claims, by fiscal year // 2016 | Number of approved claims, by fiscal year // 2017 | Number of approved claims, by fiscal year // 2018 | Number of approved claims, by fiscal year // 2019 | Number of approved claims, by fiscal year // 2020 | Number of approved claims, by fiscal year // 2021 | Number of approved claims, by fiscal year // 2022 | Number of approved claims, by fiscal year // 2023 | Number of approved claims, by fiscal year // 2024 | Number of approved claims, by fiscal year // 2025 | Share of total, % // 2016 | Share of total, % // 2025 |
|------------------------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| Harassment | 103 | 123 | 102 | 121 | 214 | 246 | 286 | 371 | 481 | 538 | 21 | 50 |
|   By supervisors (power harassment)^a^ | – | – | – | – | 99 | 125 | 147 | 157 | 224 | 222 | | |
|   Bullying or violence^b^ | 74 | 88 | 69 | 79 | 71 | 61 | 73 | 59 | 44 | 62 | | |
|   Sexual harassment | 29 | 35 | 33 | 42 | 44 | 60 | 66 | 103 | 105 | 127 | | |
|   By customers^c^ | – | – | – | – | – | – | – | 52 | 108 | 127 | | |
| Change in workload | 63 | 64 | 69 | 68 | 58 | 71 | 78 | 100 | 120 | 113 | 13 | 10 |
| Working time^d^ | 86 | 89 | 70 | 74 | 72 | 67 | 59 | 68 | 87 | 70 | 17 | 6 |
| Accidents and injuries | 95 | 89 | 92 | 83 | 133 | 98 | 131 | 158 | 135 | 153 | 19 | 14 |
| Special events | 67 | 63 | 55 | 63 | 54 | 63 | 61 | 71 | 78 | 74 | 13 | 7 |
| Other | 84 | 78 | 77 | 100 | 77 | 84 | 95 | 115 | 155 | 134 | 17 | 12 |
| Total | 498 | 506 | 465 | 509 | 608 | 629 | 710 | 883 | 1056 | 1082 | 100 | 100 |
| Average overtime ≥80 h per month^e^ | 181 | 184 | 177 | | | | | | | | 36 | |

Fiscal years run from April to March. ^a^ Listed as a separate event in the criteria applied from June 2020; previously included in bullying or violence. ^b^ Until May 2020, "severe harassment, bullying or violence", including by supervisors. ^c^ Listed as a precipitating event from September 2023. ^d^ Overtime of 80 h or more in a month, or continuous work for 2 weeks or more. ^e^ From a separate tabulation of the same approved claims by average monthly overtime during the assessment period, shown for the pre-implementation years; this row overlaps with the event categories above. Categories are not fully comparable before and after the revisions of the recognition criteria in 2020 and 2023.

## Figure captions

**Fig. 1** Workers' compensation claims for mental disorders per million employed persons in Japan, fiscal years 2016–2025: **a** approved claims; **b** filed claims. Shaded areas indicate the periods before any statutory limit (FY2016–2018), after the limits applied to the six early-coverage industries (FY2019–2023; the dotted line marks their extension to small and medium-sized enterprises in April 2020) and after the limits were extended to construction and transport (FY2024–2025). The medical, health care and welfare sector (dashed line) was excluded from both groups

**Fig. 2** Event-study estimates for approved claims for mental disorders (filled circles) and for cerebrovascular and cardiovascular diseases (open squares): **a** primary analysis, six early-coverage industries compared with construction and transport, relative to the mean of FY2016–2018 (the primary analysis used FY2016–2022; FY2023 is shown for reference); **b** secondary analysis, construction and transport compared with the six early-coverage industries, relative to the mean of FY2021–2023. Points are ratios of the rates in the two groups; bars are 95% confidence intervals from the wild cluster bootstrap with industries as clusters

## Electronic supplementary material

**Online Resource 1** Table S1 (checks of transcribed counts against published national totals), Table S2 (event-study estimates), Table S3 (sensitivity analyses for approved claims for mental disorders), Table S4 (approximate minimum detectable decline), Table S5 (recorded overtime hours by industry), Table S6 (difference-in-differences estimates for recorded overtime), Fig. S1 (recorded overtime in the newly covered industries relative to the comparison industries) and Fig. S2 (ratio of rates of approved claims over a longer pre-implementation period).
