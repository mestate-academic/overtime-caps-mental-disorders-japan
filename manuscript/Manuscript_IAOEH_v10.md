# Statutory overtime caps and compensated work-related mental disorders in Japan: a difference-in-differences analysis of national workers' compensation data, fiscal years 2016–2025

**Hironori Uematsu**¹

¹ Uematsu Occupational Physician's Office, Mestate LLC, Kyoto, Japan

**Corresponding author:** Hironori Uematsu, MD, PhD, MPH; e-mail: office@mestate.jp; ORCID: 0009-0006-9927-7473

**Author contributions** HU conceived and designed the study, collected and verified the data, performed the analyses and wrote the manuscript.

---

## Abstract

**Purpose** Japan introduced statutory caps on overtime in most industries in April 2019/2020 and postponed them for construction and motor-vehicle driving until April 2024. We examined whether compensated work-related mental disorders declined in newly capped industries.

**Methods** We used national workers' compensation statistics for fiscal years (FY) 2016–2025. In the primary analysis, approved claims for mental disorders in six industries capped in 2019/2020 were compared with those in construction and transport, which were not yet capped, before (FY2016–2018) and after (FY2019–2022) the cap, using Poisson difference-in-differences models with wild cluster bootstrap inference. The cap introduced in construction and transport in 2024 was examined in a secondary analysis. Recorded overtime hours were analysed in the same way.

**Results** National approvals rose from 498 to 1082 over the decade. Approvals did not decline in the newly capped industries relative to construction and transport (incidence rate ratio 1.19, 95% CI 0.91–1.63), and recorded overtime did not change differently between the two groups (−2.0%, 95% CI −21.3 to 22.0). After 2024, recorded overtime in construction and transport fell by 8.8% (95% CI −19.0 to 3.3) relative to the other industries, but approvals did not decline (1.10, 0.93–1.50). Working-hour events accounted for 17% of approvals before the caps.

**Conclusion** Compensated mental disorders did not decline in industries newly subject to overtime caps. Because recorded overtime differed little between the industry groups and most compensated cases followed events other than long hours, industry-level compensation statistics cannot show whether the caps protect workers' mental health.

**Keywords** Working hours · Overtime regulation · Workers' compensation · Mental disorders · Natural experiment · Japan

---

## Introduction

Long working hours are an established occupational hazard. The WHO/ILO Joint Estimates attributed about 745,000 deaths from ischaemic heart disease and stroke in 2016 to working 55 h or more per week (Pega et al. 2021). The evidence for mental health is less consistent. A WHO/ILO systematic review judged the evidence that long working hours cause depression to be inadequate (Rugulies et al. 2021), whereas a meta-analysis of cohort studies found a modest association with depressive symptoms that was stronger in Asian countries (Virtanen et al. 2018).

Many countries limit working time by law. The European Union restricts average weekly working time to 48 h (European Parliament and Council 2003), and the Republic of Korea lowered its statutory limit from 68 to 52 h per week between 2018 and 2021 (Carcillo et al. 2023). Whether such limits prevent work-related mental disorders is difficult to study, because a limit usually applies to all workers at the same time and leaves no group for comparison.

Japan provides an opportunity for comparison. The country had no binding limit on overtime until the Work Style Reform Act of 2018 (MHLW 2018). The Act limits overtime to 45 h per month and 360 h per year, or to 720 h per year and less than 100 h in any month under a special agreement, and violations are punishable. The limits applied to large enterprises from April 2019 and to small and medium-sized enterprises from April 2020. Construction businesses, motor-vehicle driving and physicians were given a five-year postponement, and limits were applied to them in April 2024 (MHLW 2024). For five years, therefore, most industries were capped while construction and transport largely were not.

Previous evaluations of the caps examined working hours and self-reported well-being. Burdin et al. (2024) reported that paid overtime fell by about one quarter in firms affected by the 2019 cap, although some male workers replaced it with unpaid overtime. Using an individual-level panel that excluded the occupations with postponed application, Kawaguchi and Ogawa (2026) found that the weekly hours of workers who had worked long hours fell by about 8 h and that self-reported fatigue and depressive symptoms decreased. Jiang and Sasaki (2026) found fewer months with overtime above 45 or 80 h among workers likely to work long hours. An earlier reform that raised the overtime wage premium shortened hours and improved mental health (Kohara and Noda 2023), and the 2014 act to prevent overwork-related disorders, which set no limit on hours, was followed by a decrease in compensated cerebrovascular and cardiovascular diseases (Lin et al. 2020). None of these studies examined mental disorders that were clinically diagnosed and recognised as work-related, and neither did the government's own evaluation of the caps (MHLW 2025a).

In Japan, work-related mental disorders are monitored through workers' compensation. The Ministry of Health, Labour and Welfare (MHLW) publishes every year the number of claims filed and approved, by industry (MHLW 2026a). Approved claims have increased every year since FY2018 (Takahashi 2019; MHLW 2026a), and detailed analyses of compensated cases have described the overtime and other adverse events that preceded them (Yamauchi et al. 2018; Nishimura et al. 2022). These statistics also reflect the criteria by which claims are recognised, which were revised in 2020 and 2023 (MHLW 2023a), and workers' propensity to file claims.

This study aimed to examine whether approved claims for work-related mental disorders declined in industries that became subject to the statutory overtime caps, relative to industries that were not yet subject to them. To interpret the result, we also examined whether recorded overtime hours changed differently between the same groups of industries.

## Methods

### Study design and data sources

This was a quasi-experimental study using publicly available aggregate statistics for FY2016–2025 (April 2016 to March 2026). The study is reported according to the STROBE statement (von Elm et al. 2007).

The number of claims filed and the number of claims approved for mental disorders and for cerebrovascular and cardiovascular diseases (CCVD), by industry, were transcribed from the annual reports of the MHLW (MHLW 2026a). National approvals for mental disorders by precipitating event were taken from the same reports. Each report lists the current and the previous fiscal year, and overlapping years were cross-checked. Approvals were also checked against a ministry compilation (MHLW 2021a), and the industry counts summed to the published national totals in every year (Online Resource 1, Table S1). Counts refer to the fiscal year in which a claim was filed or decided, not to the year of onset.

The denominators were the annual average numbers of employed persons by industry from the Labour Force Survey (Statistics Bureau of Japan 2026). Recorded overtime was the monthly number of non-scheduled hours worked per employee in establishments with five or more employees, by industry and fiscal year, from the Monthly Labour Survey (MHLW 2026b). Because the published levels are affected by rotations of the sample and by a revision of the benchmark in 2024, we constructed an index for each industry by chaining the year-on-year changes published by the MHLW, which are adjusted for these breaks.

### Industry groups

Two groups of industries were compared. The late-capped group comprised construction and transport and postal services, to which the caps were applied in April 2024. The early-capped group comprised the six industries that were capped in April 2019/2020 and for which counts and denominators were available throughout the period: manufacturing; wholesale and retail trade; finance and insurance; education and learning support; information and communications; and accommodation and food services.

The legal postponement did not coincide exactly with these industry divisions. In construction, the postponement applied to the whole business, including head and branch offices (MHLW 2023b). For driving, it applied to the occupation of driver in any industry (MHLW 2024). Consequently, office and warehouse workers in transport were capped from 2019/2020, and drivers employed in the early-capped industries were not capped until 2024. This misclassification would bias the estimates towards no difference. The quantity estimated is therefore the association between the legal status of an industry and its rate of compensated disorders.

Medical, health care and welfare was not included in either group, because physicians (about 4% of its workers) were capped only from 2024 while its other workers were capped from 2019/2020; it is shown in the figures for reference. Because each cap took effect on 1 April, the first day of a fiscal year, every fiscal year lies entirely before or entirely after each cap.

### Primary analysis: the cap of April 2019/2020

The early-capped industries were the exposed group and the late-capped industries, which were not yet capped, were the control group. The pre-cap period was FY2016–2018 and the post-cap period was FY2019–2022. The post-cap period ended in FY2022 because the recognition criteria for mental disorders were revised in September 2023 to add harassment by customers as a precipitating event (MHLW 2023a). This revision coincided with a marked increase in approvals and could have affected the two groups differently.

### Secondary analysis: the cap of April 2024

The late-capped industries were the exposed group and the early-capped industries were the control group. The pre-cap period was FY2021–2023 and the post-cap period was FY2024–2025. This analysis has a weaker design than the primary analysis, because the control group had already been capped. Such a comparison is valid only if the effect of the earlier cap on the control group was no longer changing over time (Goodman-Bacon 2021; Roth et al. 2023). If the effect of the 2019/2020 cap was still increasing in the control group, a benefit of the 2024 cap would be underestimated. The pre-cap period also includes FY2023, when the recognition criteria were revised. For these reasons, the results of the secondary analysis are regarded as descriptive.

### Outcomes

The primary outcome was the number of approved claims for mental disorders, that is, claims that the Labour Standards Inspection Office recognised as work-related. There were three secondary outcomes. The first was the number of claims filed for mental disorders, whether or not they were later approved; this outcome reflects workers' awareness and propensity to claim as well as the occurrence of illness. The second and third were approved and filed claims for CCVD. CCVD was used as a positive control outcome: it is recognised mainly on the basis of overtime during the 1–6 months before onset (MHLW 2021b), and its compensated incidence is related to the average working hours of an industry (Lin et al. 2018). If a cap reduced very long working hours, compensated CCVD would be expected to respond within a short time.

Recorded overtime hours were analysed to examine whether the caps were accompanied by a difference in working hours between the two groups.

### Statistical analysis

For each outcome, we fitted a Poisson regression model to the annual counts by industry. The model included indicator variables for industries and for fiscal years, the logarithm of the number of employed persons as an offset, and one term indicating the exposed group in the post-cap period. The exponential of the coefficient of this term is an incidence rate ratio (IRR). It expresses the change in the rate from the pre-cap to the post-cap period in the exposed group, divided by the corresponding change in the control group. An IRR below 1 indicates that the rate declined in the exposed group relative to the control group. For recorded overtime, the same model was fitted by ordinary least squares to the logarithm of the index, and the coefficient is reported as a percentage change.

The difference-in-differences design assumes that, without the cap, the rates in the two groups would have changed in parallel. To examine this assumption, we estimated the ratio of the rates in the two groups for each fiscal year separately and expressed it relative to its mean in the pre-cap period (event-study analysis). Ratios close to 1 in the pre-cap years support the assumption.

Each analysis included only eight industries, of which two formed the control group (primary analysis) or the exposed group (secondary analysis). With so few groups, conventional standard errors are too small (Bertrand et al. 2004; Cameron et al. 2008). We therefore obtained 95% confidence intervals (CIs) and *p* values with the wild cluster bootstrap, in which industries are the clusters, using six-point weights and 9999 replications (Kline and Santos 2012; Webb 2023). These intervals were used for all main results, although they too may be imperfect when only two clusters are exposed (MacKinnon and Webb 2018).

Four sensitivity analyses were conducted for the primary analysis. First, FY2023 was added to the post-cap period. Second, FY2020 and FY2021 were excluded, because the COVID-19 pandemic affected industries unequally. Third, FY2019 was excluded, because only large enterprises were capped in that year. Fourth, the number of employees, which excludes self-employed and family workers who are not covered by workers' compensation insurance, was used as the denominator. In addition, the primary analysis was repeated with two alternative methods of inference for few clusters: standard errors clustered by industry with critical values from the *t* distribution with seven degrees of freedom, and a model fitted to data aggregated into one pre-cap and one post-cap observation per industry (Bertrand et al. 2004).

To judge what size of effect the design could detect, we calculated the minimum detectable decline with 80% power at a two-sided significance level of 5%, using the standard error implied by the width of the bootstrap CI.

Approvals by precipitating event were grouped into six categories: harassment; change in workload; working hours (overtime of 80 h or more in a month, or continuous work for 2 weeks or more); accidents and injuries; special events; and other events.

Analyses were performed with Python 3 and statsmodels 0.15. The transcribed data and all code are publicly available (see Data availability). A large language model (Claude Fable 5.2, Anthropic) was used to assist in writing the analysis code, in checking the analyses and in drafting and editing the manuscript. The author reviewed and verified all code, results and text and takes full responsibility for the content.

## Results

### Trends in compensated mental disorders

The number of approved claims for mental disorders in Japan increased from 498 in FY2016 to 1082 in FY2025. The rate of approved claims per million employed persons increased from 7.2 to 12.6 in the early-capped industries and from 11.9 to 24.5 in the late-capped industries (Fig. 1; Table 1). The increase was steepest from FY2023 onwards, particularly in the late-capped industries. The number of approved claims for CCVD did not increase.

### Primary analysis: the cap of April 2019/2020

Approved claims for mental disorders did not decline in the early-capped industries relative to the late-capped industries after the cap (IRR 1.19, 95% CI 0.91–1.63; Table 2). The result for filed claims was similar (IRR 1.15, 95% CI 0.91–1.48). The IRRs for approved and filed claims for CCVD were close to 1, with wide CIs (1.03, 0.40–1.64, and 0.98, 0.73–1.24, respectively).

In the event-study analysis, the ratios in the three pre-cap years were close to 1 (1.04, 0.94 and 1.02), which is consistent with parallel trends before the cap (Fig. 2a; Online Resource 1, Table S2). In the four post-cap years, the ratios were between 1.06 and 1.27; in no year were approved claims lower in the early-capped industries than expected from the pre-cap period.

Recorded overtime did not change differently between the groups. Overtime decreased by 4.6% on average in the early-capped industries and by 3.7% in the late-capped industries between the pre-cap and post-cap periods, and the difference-in-differences estimate was −2.0% (95% CI −21.3 to 22.0; Table 2; Online Resource 1, Fig. S1a).

The lower limit of the CI for approved claims (0.91) indicates that a relative decline of more than 9% is unlikely. The minimum detectable decline, however, was 34% (Online Resource 1, Table S4).

The sensitivity analyses gave similar results (Online Resource 1, Table S3). The IRR was 1.07 (95% CI 0.77–1.50) when FY2023 was included, 1.24 (0.86–1.98) when FY2020–2021 were excluded and 1.16 (0.87–1.61) when FY2019 was excluded. With employees as the denominator, the point estimate was 1.18. With the two alternative methods of inference, the IRR of 1.19 had 95% CIs of 0.90–1.55 and 1.04–1.35.

### Secondary analysis: the cap of April 2024

After April 2024, recorded overtime in the late-capped industries decreased by 8.8% relative to the early-capped industries (95% CI −19.0 to 3.3; Table 2). Part of this relative decrease had begun in FY2022, before the cap (Online Resource 1, Fig. S1b).

Approved claims for mental disorders did not decline in the late-capped industries relative to the early-capped industries (IRR 1.10, 95% CI 0.93–1.50). The IRRs were 0.94 (0.85–1.21) for filed claims and 0.96 (0.59–1.21) for approved claims for CCVD.

In the event-study analysis, approved claims in the late-capped industries increased in FY2023, the year before the cap (ratio 1.32), and remained above the pre-cap mean in FY2024 (1.08) and FY2025 (1.18) (Fig. 2b). The parallel-trends assumption is therefore doubtful for this analysis, and the estimate depended on the pre-cap period: when FY2023 was excluded, the IRR was 1.30 (95% CI 1.07–2.00).

### Precipitating events

In FY2016–2018, before the caps, 245 of 1469 approved claims (17%) followed working-hour events (Table 3). Over the decade, the number of approved claims that followed working-hour events did not increase (86 in FY2016 and 70 in FY2025), and their share fell to 6%. The share of approved claims that followed harassment increased from 21% to 50%. Of the 346 additional approved claims between FY2022 and FY2024, 195 (56%) followed harassment, including 108 that followed harassment by customers, and 28 (8%) followed working-hour events. Because categories of harassment were added in 2020 and 2023, the shares are not fully comparable over time.

## Discussion

### Main findings

This study used 10 years of national workers' compensation statistics to examine whether compensated work-related mental disorders declined in industries that became subject to statutory overtime caps. Approved claims did not decline in the industries capped in 2019/2020 relative to construction and transport, which were not yet capped. Recorded overtime, however, also did not change differently between these groups. When construction and transport were capped in 2024, their recorded overtime decreased by about 9% relative to the other industries, but approved claims did not decline. Before the caps, only 17% of approved claims followed working-hour events.

### Interpretation

The absence of a relative decline in compensated mental disorders should not be read as evidence that the caps had no effect on mental health. Three features of the study explain why.

First, the comparison between industry groups produced little contrast in recorded working hours. After 2019, overtime decreased in construction and transport to a similar extent as in the capped industries. These industries were preparing for their own cap, and the reform was accompanied by a general movement to shorten working hours. In addition, the comparison was diluted by workers whose legal status differed from that of their industry. Individual-level studies have shown that the 2019 cap shortened the hours of workers who had worked long hours (Kawaguchi and Ogawa 2026; Jiang and Sasaki 2026). Industry averages combine such workers with the majority, whose hours never approached the cap. Our results are thus compatible with those studies: where the hours of two groups do not diverge, a divergence in hours-related illness cannot be expected.

Second, most compensated mental disorders followed events other than long working hours. If the caps had prevented every approved claim that followed a working-hour event, total approvals would have declined by about 17% at most. This is only half of the minimum decline that the design could detect (34%). The figure of 17% is approximate, because long working hours may contribute to cases classified under other events, such as a change in workload. Nevertheless, an effect of plausible size was too small to be detected. What the data do rule out is a large effect: a relative decline of more than 9% after the 2019/2020 cap is not compatible with the estimates.

Third, the caps were incompletely observed, and recorded hours may not represent actual hours. In FY2024, labour standards inspectors found illegal overtime in 42.4% of 26,512 workplaces suspected of long working hours, and working time was not adequately recorded in 15.1% (MHLW 2025b). Working hours reported by households have long exceeded those reported by employers, which is usually attributed to unpaid overtime (Morioka 2016), and some workers replaced paid with unpaid overtime after the cap (Burdin et al. 2024). The decrease in actual hours may therefore have been smaller than the decrease in recorded hours. The positive control outcome did not resolve this question. Compensated CCVD did not decline, but its counts were small and the CIs included substantial declines.

Other explanations should be considered. Regulation may make workers more aware of their right to compensation. Filed claims tended to increase in the newly capped industries after 2019/2020, and approved claims in construction and transport increased in FY2023, when the coming cap received wide media attention. The revision of the recognition criteria in September 2023 was followed by an increase in approvals in all industries; the primary analysis ended before this revision, but the secondary analysis did not. Finally, claims are counted in the year of the decision. Approved claims in the first years after a cap include disorders that began before it, which would weaken an early effect. The primary analysis covered four post-cap years, which reduces but does not remove this concern.

### Comparison with previous studies

Previous studies of the 2019 cap found reductions in paid overtime (Burdin et al. 2024), in long working hours (Jiang and Sasaki 2026) and in self-reported fatigue and depressive symptoms (Kawaguchi and Ogawa 2026). Our study adds an outcome that these studies did not examine, namely mental disorders that were diagnosed and recognised as work-related, and includes the industries whose caps were postponed. The findings differ from those of Lin et al. (2020), who reported a decrease in compensated CCVD after the 2014 act; that study compared the whole country before and after the act, whereas we compared industries with each other.

The predominance of harassment among recent compensated cases contrasts with FY2010–2014, when long working hours were the most frequent event among men (Yamauchi et al. 2018), and agrees with evidence that workplace bullying is associated with depression (Verkuil et al. 2015). Among compensated suicide cases, those who had experienced interpersonal conflict had worked less overtime than the others (Nishimura et al. 2022), which also suggests that a substantial part of compensated mental disorders arises independently of long working hours. Employers in Japan have been obliged to prevent harassment by supervisors since 2020/2022, which reduced self-reported harassment (Motegi 2021), and to prevent harassment by customers since October 2026 (MHLW 2025d), after the study period.

### Strengths and limitations

The study has several strengths. It used complete national statistics over 10 years. The primary analysis had a control group that was not yet capped and ended before a major revision of the recognition criteria. Recorded working hours were analysed with the same design as the outcome, and the method of inference was appropriate for a small number of industries.

The study also has limitations. First, it was an ecological study of eight industries, and the estimates were imprecise. Second, exposure was defined by the legal status of an industry. Some workers in each group had a different legal status, and actual working hours were not measured. Third, the secondary analysis used a control group that was already capped and had only two post-cap years. Fourth, workers' compensation statistics include only disorders that were claimed and recognised. The recognition criteria for mental disorders were revised in 2020 and 2023 and those for CCVD in 2021 (MHLW 2021b). Earlier revisions of criteria were followed by large increases in recognised cases (Lin et al. 2017), and effects that differed between industries would bias the estimates. Fifth, the numbers of approved claims by precipitating event were available only for the whole country, so the association between the caps and claims that followed working-hour events could not be estimated by industry. Sixth, the denominators were not standardised for age or sex.

### Implications

The annual compensation statistics are widely reported in Japan, and their increase is sometimes mentioned in the debate on working-time regulation. In October 2025, the government instructed the MHLW to consider relaxing the regulation (MHLW 2025c), and in September 2026 the guidance for labour inspection of overtime was revised (MHLW 2026c). The present results show that a comparison of these statistics between industries cannot determine whether the caps protect mental health, and they provide no evidence that the caps are unnecessary. An evaluation of the caps requires data on individual workers that link measured working hours, including unrecorded overtime, with diagnosed mental disorders. In the meantime, the increase in compensated mental disorders has been concentrated in cases that followed harassment by supervisors and customers. Prevention of work-related mental disorders therefore requires measures against psychosocial hazards in addition to the regulation of working time.

## Conclusion

In national workers' compensation statistics for FY2016–2025, approved claims for work-related mental disorders did not decline in industries that became subject to statutory overtime caps. Recorded overtime differed little between the industry groups that were compared, and claims that followed working-hour events were a small and decreasing share of approved claims. Industry-level compensation statistics therefore cannot show whether overtime caps protect workers' mental health, and studies that link the measured working hours of individual workers with diagnosed mental disorders are needed.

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

Carcillo S, Hijzen A, Thewissen S (2023) The limitations of overtime limits to reduce long working hours: evidence from the 2018–2021 working time reform in Korea. IZA Discussion Paper No. 16023. Institute of Labor Economics, Bonn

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

Statistics Bureau of Japan (2026) Labour Force Survey, basic tabulation, annual averages 2016–2025. Statistics Bureau of Japan, Tokyo

Takahashi M (2019) Sociomedical problems of overwork-related deaths and disorders in Japan. J Occup Health 61:269–277. https://doi.org/10.1002/1348-9585.12016

Verkuil B, Atasayi S, Molendijk ML (2015) Workplace bullying and mental health: a meta-analysis on cross-sectional and longitudinal data. PLoS One 10:e0135225. https://doi.org/10.1371/journal.pone.0135225

Virtanen M, Jokela M, Madsen IEH et al (2018) Long working hours and depressive symptoms: systematic review and meta-analysis of published studies and unpublished individual participant data. Scand J Work Environ Health 44:239–250. https://doi.org/10.5271/sjweh.3712

von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet 370:1453–1457. https://doi.org/10.1016/S0140-6736(07)61602-X

Webb MD (2023) Reworking wild bootstrap-based inference for clustered errors. Can J Econ 56:839–858. https://doi.org/10.1111/caje.12661

Yamauchi T, Sasaki T, Yoshikawa T et al (2018) Differences in work-related adverse events by sex and industry in cases involving compensation for mental disorders and suicide in Japan from 2010 to 2014. J Occup Environ Med 60:e178–e182. https://doi.org/10.1097/JOM.0000000000001283

---

## Tables

**Table 1** Employment and workers' compensation claims in the industries studied, by period

| Industry | Employed^a^ | Filed 16–18 | Filed 19–23 | Filed 24–25 | Appr. 16–18 | Appr. 19–23 | Appr. 24–25 | Rate^b^ 16–18 | Rate^b^ 19–23 | Rate^b^ 24–25 | CCVD 16–18 | CCVD 19–23 | CCVD 24–25 |
|------------------------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| **Late-capped industries (capped from April 2024)** | | | | | | | | | | | | | |
| Construction | 4.83 | 351 | 656 | 438 | 150 | 256 | 179 | 10.0 | 10.5 | 18.7 | 49 | 114 | 37 |
| Transport and postal services | 3.49 | 515 | 1116 | 699 | 158 | 344 | 214 | 15.5 | 19.7 | 31.0 | 290 | 316 | 152 |
| Subtotal | 8.32 | 866 | 1772 | 1137 | 308 | 600 | 393 | 12.3 | 14.3 | 23.9 | 339 | 430 | 189 |
| **Early-capped industries (capped from April 2019/2020)** | | | | | | | | | | | | | |
| Manufacturing | 10.55 | 889 | 1921 | 1303 | 260 | 521 | 319 | 8.2 | 9.9 | 15.3 | 93 | 92 | 35 |
| Wholesale and retail trade | 10.41 | 708 | 1739 | 1190 | 190 | 416 | 236 | 5.9 | 7.9 | 11.4 | 88 | 147 | 57 |
| Finance and insurance | 1.55 | 177 | 352 | 182 | 29 | 60 | 33 | 5.9 | 7.3 | 10.6 | 2 | 3 | 1 |
| Education and learning support | 3.44 | 152 | 461 | 290 | 31 | 88 | 48 | 3.3 | 5.1 | 6.8 | 8 | 17 | 8 |
| Information and communications | 2.78 | 286 | 621 | 421 | 84 | 142 | 71 | 13.1 | 11.1 | 12.0 | 19 | 21 | 16 |
| Accommodation and food services | 3.98 | 246 | 596 | 416 | 93 | 217 | 139 | 7.8 | 11.1 | 16.9 | 80 | 87 | 47 |
| Subtotal | 32.71 | 2458 | 5690 | 3802 | 687 | 1444 | 846 | 7.1 | 8.8 | 12.8 | 290 | 367 | 164 |
| **Not included in either group** | | | | | | | | | | | | | |
| Medical, health care and welfare^c^ | 9.10 | 935 | 3002 | 2271 | 232 | 751 | 562 | 9.4 | 17.0 | 30.1 | 18 | 43 | 22 |

FY, fiscal year (April to March). Columns show three periods: 16–18, FY2016–2018 (before any cap); 19–23, FY2019–2023 (after the cap of April 2019/2020); 24–25, FY2024–2025 (after the cap of April 2024). Filed, number of claims filed for mental disorders; Appr., number of claims approved for mental disorders; CCVD, number of claims approved for cerebrovascular and cardiovascular diseases. ^a^ Employed persons in millions, annual average in 2023 (Labour Force Survey). ^b^ Approved claims for mental disorders per million employed persons per year, calculated with the mean number of employed persons in each period. ^c^ Physicians were capped from April 2024 and other workers from April 2019/2020.

**Table 2** Difference-in-differences estimates for compensated disorders and recorded overtime

| Outcome | Estimate | 95% CI^a^ | *p*^a^ |
|---|---|---|---|
| **Primary analysis (cap of April 2019/2020): early-capped industries vs late-capped industries; FY2016–2018 vs FY2019–2022** | | | |
| Mental disorders, approved claims (IRR) | 1.19 | 0.91–1.63 | 0.13 |
| Mental disorders, filed claims (IRR) | 1.15 | 0.91–1.48 | 0.11 |
| CCVD, approved claims (IRR) | 1.03 | 0.40–1.64 | 0.93 |
| CCVD, filed claims (IRR) | 0.98 | 0.73–1.24 | 0.90 |
| Recorded overtime hours (change, %) | −2.0 | −21.3 to 22.0 | 0.75 |
| **Secondary analysis (cap of April 2024): late-capped industries vs early-capped industries; FY2021–2023 vs FY2024–2025** | | | |
| Mental disorders, approved claims (IRR) | 1.10 | 0.93–1.50 | 0.16 |
| Mental disorders, filed claims (IRR) | 0.94 | 0.85–1.21 | 0.17 |
| CCVD, approved claims (IRR) | 0.96 | 0.59–1.21 | 0.76 |
| CCVD, filed claims (IRR) | 0.98 | 0.86–1.10 | 0.61 |
| Recorded overtime hours (change, %) | −8.8 | −19.0 to 3.3 | 0.09 |

IRR, incidence rate ratio; CI, confidence interval; CCVD, cerebrovascular and cardiovascular diseases; FY, fiscal year. The IRR is the change in the rate from the pre-cap to the post-cap period in the newly capped group divided by the corresponding change in the control group; a value below 1 indicates a relative decline in the newly capped group. IRRs were estimated by Poisson regression with indicator variables for industries and fiscal years and the logarithm of employed persons as offset. The change in recorded overtime was estimated by linear regression of the logarithm of an index of monthly non-scheduled hours worked (Monthly Labour Survey), with the same indicator variables. ^a^ Wild cluster bootstrap with industries as clusters (eight clusters, 9999 replications).

**Table 3** Approved claims for mental disorders in Japan by precipitating event, FY2016–2025

| Precipitating event | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2016, % | 2025, % |
|------------------------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| Harassment | 103 | 123 | 102 | 121 | 214 | 246 | 286 | 371 | 481 | 538 | 21 | 50 |
|   By supervisors (power harassment)^a^ | – | – | – | – | 99 | 125 | 147 | 157 | 224 | 222 | | |
|   Bullying or violence^b^ | 74 | 88 | 69 | 79 | 71 | 61 | 73 | 59 | 44 | 62 | | |
|   Sexual harassment | 29 | 35 | 33 | 42 | 44 | 60 | 66 | 103 | 105 | 127 | | |
|   By customers^c^ | – | – | – | – | – | – | – | 52 | 108 | 127 | | |
| Change in workload | 63 | 64 | 69 | 68 | 58 | 71 | 78 | 100 | 120 | 113 | 13 | 10 |
| Working hours^d^ | 86 | 89 | 70 | 74 | 72 | 67 | 59 | 68 | 87 | 70 | 17 | 6 |
| Accidents and injuries | 95 | 89 | 92 | 83 | 133 | 98 | 131 | 158 | 135 | 153 | 19 | 14 |
| Special events | 67 | 63 | 55 | 63 | 54 | 63 | 61 | 71 | 78 | 74 | 13 | 7 |
| Other | 84 | 78 | 77 | 100 | 77 | 84 | 95 | 115 | 155 | 134 | 17 | 12 |
| Total | 498 | 506 | 465 | 509 | 608 | 629 | 710 | 883 | 1056 | 1082 | 100 | 100 |

Columns are fiscal years (April to March); the last two columns show the share of all approved claims in FY2016 and FY2025. ^a^ Listed as a separate event from May 2020; previously included in bullying or violence. ^b^ Until May 2020, "severe harassment, bullying or violence", including by supervisors. ^c^ Listed as a precipitating event from September 2023. ^d^ Overtime of 80 h or more in a month, or continuous work for 2 weeks or more. Categories are not fully comparable before and after the revisions of the recognition criteria in May 2020 and September 2023.

## Figure captions

**Fig. 1** Workers' compensation claims for mental disorders per million employed persons in Japan, fiscal years 2016–2025: **a** approved claims; **b** filed claims. Shaded areas indicate the periods before any cap (FY2016–2018), after the cap in the six early-capped industries (FY2019–2023; the dotted line marks its extension to small and medium-sized enterprises in April 2020) and after the cap in construction and transport (FY2024–2025). Medical, health care and welfare (dashed line) was not included in either group

**Fig. 2** Event-study estimates for approved claims for mental disorders (filled circles) and for cerebrovascular and cardiovascular diseases (open squares): **a** primary analysis, six early-capped industries compared with construction and transport, relative to the mean of FY2016–2018 (the primary analysis used FY2016–2022; FY2023 is shown for reference); **b** secondary analysis, construction and transport compared with the six early-capped industries, relative to the mean of FY2021–2023. Points are ratios of the rates in the two groups; bars are 95% confidence intervals based on robust standard errors, which do not allow for the small number of industries

## Electronic supplementary material

**Online Resource 1** Table S1 (checks of transcribed counts against published national totals), Table S2 (event-study estimates), Table S3 (sensitivity analyses and alternative methods of inference), Table S4 (minimum detectable decline), Table S5 (recorded overtime hours by industry), Table S6 (difference-in-differences estimates for recorded overtime) and Fig. S1 (recorded overtime hours in the newly capped industries relative to the control industries).
