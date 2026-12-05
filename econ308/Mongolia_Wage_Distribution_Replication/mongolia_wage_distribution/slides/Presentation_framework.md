# Can job search explain the distribution of Mongolian wages?

Dulguun Batmunkh · Undergraduate Labour Economics · 5 December 2026

Twenty main slides, with an allocated speaking time of 18 minutes 25 seconds. Sixteen technical slides are for discussion. The PowerPoint contains editable charts and speaker notes for all 36 slides. The equations use monthly rates, and monetary labels on the slides use million nominal MNT unless stated otherwise.

## 1. Can job search explain the distribution of Mongolian wages?

**Purpose.** Introduce the economic question and population.

**On screen.** Dulguun Batmunkh
Undergraduate Labour Economics

**Mathematics and interpretation.** The variable of interest is the distribution of pay conditional on holding an eligible job.

**Speaker script.** “Imagine interviewing a random worker and asking how much their main job pays. What would we predict from the fact that workers can leave for better jobs? I compare a prediction from identical employers with one that lets employers differ in productivity, using wage interviews held out of the estimation.”

**Transition.** “I will start with a pattern any one-market model has to confront.”

**Professor’s question.** Why study a distribution when an average is available?

**Answer.** Two models can have the same average and give different earnings to the lowest and highest paid. Our baseline nearly hits the held-out median and still misses P99 by more than 2 million MNT.

**Visual design.** Left-align the title on a dark background. Put the student and course underneath.

**Sources.** National Statistics Office of Mongolia, Labour Force Survey 2025. https://nada.nso.mn/mn/index.php/catalog/126 · Mongolia Wage Search Study, pp. 1–3.

**Allocated speaking time.** 25 seconds.

## 2. A mean above the median needs explaining

**Purpose.** Motivate a sign restriction using a different, documented wage source.

**On screen.** 2024 Q2 gross payroll earnings among social-insurance contributors

**Mean monthly pay.** 2.465 million MNT

**Median monthly pay.** 2.027 million MNT

**Mathematics and interpretation.** The published mean minus the median is 2.4649 − 2.0270 = 0.4379 million MNT.

**Speaker script.** “Half the payroll population earned about 2.03 million MNT or less, yet mean pay was roughly 438,000 MNT higher. In fact the mean exceeded the median in all four payroll quarters. A model can generate many different wages and still struggle with this simple comparison. These are administrative earnings and I keep them separate from the later household survey.”

**Transition.** “What, precisely, do I ask the wage model to predict?”

**Professor’s question.** Does this gap prove that mining causes wage inequality?

**Answer.** No. The aggregate gap is compatible with different industries, workers, hours, bonuses and institutions. It tests a particular one-market shape and motivates exploring alternatives.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** NSO, Average Wage, 2024 Q2, figures 2, 4 and 6. https://downloads.1212.mn/deQ5V_3DthgR_pX0DN-r-5JdIWHqoh-ge9SU5l80.pdf · Mongolia Wage Search Study, p. 11.

**Allocated speaking time.** 45 seconds.

## 3. The prediction concerns workers already in jobs

**Purpose.** Define the outcome, benchmark and genuine evaluation.

**On screen.** Estimate on 2025 Q1–Q3 and predict the entire Q4 wage distribution

**Economic comparison.** One market with identical firms, then mining and other activities with dispersed productivity.

**Forecast comparison.** Compare both against a lognormal fit and the earlier empirical distribution carried forward.

**Mathematics and interpretation.** A prediction is a CDF G(w) or its inverse Q(s). Every fitted parameter and the mining employment share use training observations.

**Speaker script.** “My dependent object is the cross-section of pay among a defined group of employees. I first ask whether employer heterogeneity improves the economic model. Then I ask whether a statistician could forecast these wages more accurately with a simple distribution. Those are different standards of success. Productivity heterogeneity in search models already exists in the literature.”

**Transition.** “The starting point is a labour market with identical workers and firms.”

**Professor’s question.** What is original here?

**Answer.** The Mongolia application, the combination of employer tenure and wages, the sector specification and the held-out tests. The general heterogeneous-employer equilibrium predates this project.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Burdett and Mortensen (1998), International Economic Review 39, 257–273. https://doi.org/10.2307/2527292 · Bontemps, Robin and van den Berg (2000), International Economic Review 41, 305–358. https://doi.org/10.1111/1468-2354.00066 · Mongolia Wage Search Study, pp. 2–4.

**Allocated speaking time.** 45 seconds.

## 4. The original wage-posting economy

**Purpose.** Explain the primitives that create a wage ladder.

**On screen.** Continuous time, a continuum of identical workers and firms

**Workers.** Earn z while unemployed or w while employed. Contacts arrive at rates λ₀ and λ₁ respectively.

**Employers.** Produce p per worker and commit to one wage. A job is destroyed at rate δ.

**Mathematics and interpretation.** With a constant hazard h, P(no event in t months) = exp(−ht). An unemployed contact yields a hire in the active equilibrium. An employed contact yields a move only if the offer is better.

**Speaker script.** “Workers meet firms at random and can keep searching after they find a job. Firms commit to a posted wage. A high wage costs more today but makes departures less likely. Job destruction ends the match regardless of its wage. Everything runs in months. This is the posting part of our lecture, so vacancy free entry and a bargaining coefficient do not determine these wages.”

**Transition.** “To see which contacts become moves, put yourself in a worker’s position.”

**Professor’s question.** Why can identical firms pay different wages?

**Answer.** A low wage gives a larger margin on fewer workers. A high wage gives a smaller margin on a larger workforce. Equilibrium equates those profits over the homogeneous support.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Damdinsuren (2021), Introduction to Labour Economics with Search Frictions, slides 14–24. · Burdett and Mortensen (1998), International Economic Review 39, 257–273. https://doi.org/10.2307/2527292

**Allocated speaking time.** 45 seconds.

## 5. A worker accepts an offer when its value is higher

**Purpose.** Translate forward-looking choice into Bellman equations.

**On screen.** U is the value of unemployment and W(w) is the value of employment

**Unemployed.** rU = z + λ₀ ∫[W(x) − U]₊ dF(x)

**Employed.** rW(w) = w + δ[U − W(w)]  
             + λ₁ ∫[W(x) − W(w)]₊ dF(x)

**Mathematics and interpretation.** Over dt, flow contributes z dt or w dt. A Poisson event contributes its rate times dt times its value change. Discount by 1−r dt, subtract the current value, divide by dt and let dt tend to zero. W′(w)=1/[r+δ+λ₁(1−F(w))]>0.

**Speaker script.** “The current job provides income today and the option of accepting a better one later. The brackets mean a worker may reject an offer. For two workers facing the same future, the one earning more can copy the other’s choices and collect extra income in the meantime. So W increases with the wage. An unemployed worker accepts at or above R, where W(R) equals U. An employee moves upward.”

**Transition.** “With the acceptance rule in hand, we can count who occupies each job.”

**Professor’s question.** Is the reservation wage just the value of unemployment times the discount rate?

**Answer.** In this posting model a job paying R also brings outside offers. W(R)=U, while rU=R+λ₁I when all offers are acceptable. R=rU is a different special case.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Damdinsuren (2021), Introduction to Labour Economics with Search Frictions, slides 14–24. · Mongolia Wage Search Study, pp. 3, 10.

**Allocated speaking time.** 60 seconds.

## 6. Higher-paying firms retain a larger workforce

**Purpose.** Distinguish offer ranks, employee ranks and aggregate unemployment.

**On screen.** F measures offered wages and G measures wages among current employees

**Employment flows.** δ(1−u) = λ₀u  
u* = δ / (δ+λ₀)

**Ranks and firm size.** t = F(w),  s = G(w),  k = λ₁/δ  
s = t / [1+k(1−t)]  
ℓ(t) ∝ (1+k)/[1+k(1−t)]²

**Mathematics and interpretation.** For pay at or below w, inflow is uλ₀F(w). Outflow is (1−u)G(w)[δ+λ₁(1−F(w))]. Divide by (1−u)δ, solve for s, then differentiate s(t). Workers per firm equal [(1−u)L/M]ds/dt.

**Speaker script.** “Think of a line drawn at some wage w. A move from one job below that line to another below it changes no count. A job loss or an offer above the line removes someone. This accounting makes a high-paying firm larger even when all firms are contacted equally often. At our extended estimate the median offer lies at only the 39th employee percentile.”

**Transition.** “Firm size now tells us how much employment a wage increase buys.”

**Professor’s question.** Why does F differ from G if workers sample firms uniformly?

**Answer.** Uniform meetings weight firms equally. A survey of current workers weights firms by employment. For 0<t<1 and k>0 the denominator 1+k(1−t) exceeds one, so G(w)<F(w).

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Damdinsuren (2021), Introduction to Labour Economics with Search Frictions, slides 14–24. · Mongolia Wage Search Study, p. 3, eq. 1.

**Allocated speaking time.** 65 seconds.

## 7. Identical firms can sustain a range of wages

**Purpose.** Derive the observable baseline and both endpoints.

**On screen.** Each firm trades profit per worker against the size of its workforce

**Equal profit.** [p−w(t)]ℓ(t) = (p−R)ℓ(0)

**Employee wage quantile.** Q₀(s) = p − (p−R)/(1+ks)²  
R ≤ w ≤ p − (p−R)/(1+k)²

**Mathematics and interpretation.** Substitute ℓ(t) proportional to A(t)⁻² into equal profit, where A=1+k(1−t). Then w=p−(p−R)[A/(1+k)]². From flow balance A=(1+k)/(1+ks). Substitute and evaluate at s=0,1.

**Speaker script.** “Identical firms can only randomize over wages yielding the same profit. Paying more attracts workers, but the firm must pay its higher wage to every worker. This equality determines a precise earnings curve. It gives a lower support at the reservation wage and an upper support below productivity. We can now ask what shape this curve must have, before estimating any parameters.”

**Transition.** “Look at how quickly the quantile rises as s approaches one.”

**Professor’s question.** What happens if employed workers never receive offers?

**Answer.** With λ₁=0, finite p and δ>0, k=0. Q₀(s)=R at every rank. Worker indifference gives R=z in the collapsed active equilibrium.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Burdett and Mortensen (1998), International Economic Review 39, 257–273. https://doi.org/10.2307/2527292 · Damdinsuren (2021), Introduction to Labour Economics with Search Frictions, slides 14–24. · Mongolia Wage Search Study, pp. 3, 13.

**Allocated speaking time.** 55 seconds.

## 8. The homogeneous model predicts a mean below its median

**Purpose.** Use a sign prediction to locate the baseline limitation.

**On screen.** A shape restriction for one market with finite productivity and wage dispersion

**Curvature.** Q₀″(s) = −6k²(p−R)/(1+ks)⁴ < 0

**Implication.** Mean = ∫₀¹ Q₀(s) ds < Q₀(½) = median

**Mathematics and interpretation.** Differentiate Q₀ twice. For S uniform, E[S]=1/2. Strict Jensen applies when k>0 and p>R. Direct integration gives mean p−(p−R)/(1+k).

**Speaker script.** “The quantile curve rises quickly at the bottom and flattens near the top. Draw the tangent at the central rank. Concavity places the curve below it, so the curve’s average height lies below its height at the middle. The 2024 payroll ordering went the other way. This rules out a literal single homogeneous market for that earnings measure. Combining different markets can reverse the ordering.”

**Transition.** “I therefore change the part of the model that determines how much a firm values another worker.”

**Professor’s question.** Does the mean–median restriction carry over to a mixture?

**Answer.** No. Means aggregate linearly but medians generally do not. Even if each component obeys the restriction, their employment-weighted mixture need not.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** NSO, Average Wage, 2024 Q2, figures 2, 4 and 6. https://downloads.1212.mn/deQ5V_3DthgR_pX0DN-r-5JdIWHqoh-ge9SU5l80.pdf · Mongolia Wage Search Study, pp. 3, 11.

**Allocated speaking time.** 45 seconds.

## 9. The extension changes employers and markets

**Purpose.** Identify exactly what is new relative to the lecture benchmark.

**On screen.** Workers are identical within each sector and keep the same acceptance rule

**Original.** One market. Every firm produces p per worker.

**Extended.** Two markets. pⱼ(t) = p₀ⱼ − dⱼ log(1−t).  
Separate wage schedules for mining and other activities.

**Mathematics and interpretation.** If firm productivity minus p₀ is exponential with scale d, its CDF is 1−exp[−(p−p₀)/d]. Setting it equal to t gives the stated type quantile. d=0 removes within-sector heterogeneity.

**Speaker script.** “A firm with high output per worker gains more when it fills and retains a job. I model that variation with a shifted exponential distribution. I also allow mining to have a different lower productivity and spread. Within a sector workers still value only pay and meet firms uniformly. Cross-sector mobility is excluded, and the main estimate pools the contact and destruction rates.”

**Transition.** “Now consider the wage a productive employer would choose.”

**Professor’s question.** Why choose an exponential productivity distribution?

**Answer.** It gives a parsimonious scale, a nested constant-productivity case and an independently checkable wage solution. Its thin tail is a testable restriction. The results show it is costly at the top.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Bontemps, Robin and van den Berg (2000), International Economic Review 41, 305–358. https://doi.org/10.1111/1468-2354.00066 · Burdett and Mortensen (1998), International Economic Review 39, 257–273. https://doi.org/10.2307/2527292 · Mongolia Wage Search Study, pp. 4, 9.

**Allocated speaking time.** 50 seconds.

## 10. More productive firms choose higher wage ranks

**Purpose.** Show the mechanism and why the candidate wage is globally optimal.

**On screen.** A firm can deviate to the wage associated with any rank v

**Choice of wage.** Π(v | t) = [p(t)−w(v)]ℓ(v)

**Optimal schedule.** w′(t) = 2k[p(t)−w(t)] / A(t)  
A(t) = 1+k(1−t),    w(0)=R

**Mathematics and interpretation.** Differentiate profit in v. At v=t, w′=(p−w)ℓ′/ℓ and ℓ′/ℓ=2k/A. At an arbitrary v, substitute the wage equation for type v into the deviation derivative to get ℓ′(v)[p(t)−p(v)]. This changes sign at t.

**Speaker script.** “The employer asks whether adding workers pays for the wage increase on the existing workforce. At the chosen rank these effects balance. The first-order condition alone would be insufficient. At a lower rank than its own, this firm values the extra employee more than the firm normally there. At a higher rank it values that employee less. This sign change proves that the chosen wage maximizes profit.”

**Transition.** “Having solved for the wage at each firm, we still have to sample employees correctly.”

**Professor’s question.** Is productivity sorting an assumption or an equilibrium result?

**Answer.** We construct an increasing assignment and verify every type’s global deviation incentive. Under positive wage dispersion and increasing types, deviations below and above the assigned rank reduce profit.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Bontemps, Robin and van den Berg (2000), International Economic Review 41, 305–358. https://doi.org/10.1111/1468-2354.00066 · Mongolia Wage Search Study, p. 4, eqs. 2–3.

**Allocated speaking time.** 60 seconds.

## 11. Sector CDFs combine using employment shares

**Purpose.** Explain how two wage schedules become one distribution.

**On screen.** The mining share is fixed using training interviews

**One sector.** Solve wⱼ(t) and set Qⱼ(s)=wⱼ((1+k)s/(1+ks)).

**Across sectors.** G(w) = 0.875743 Gother(w)  
          + 0.124257 Gmining(w)

**Mathematics and interpretation.** Partition the event {pay≤w} by sector and apply total probability. Sector probabilities are shares of employed workers. To obtain an aggregate quantile, invert the resulting mixture CDF.

**Speaker script.** “The national target group contains more nonmining employees. For a particular wage cutoff, I calculate the fraction below that cutoff inside each sector and then average those fractions. Only then do I find the national median or P90. Averaging the two sector percentiles would give a different answer. I use training employment weights so the model cannot learn the Q4 composition in advance.”

**Transition.** “Here is the group for which those employment shares and wages are observed.”

**Professor’s question.** Does the model incorporate worker skill heterogeneity?

**Answer.** Workers share preferences and search technology within a sector. Sector membership and its outside value may differ. No latent within-sector abilities, individual productivity or lifecycle pay process are estimated.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Mongolia Wage Search Study, pp. 2, 4–6. · National Statistics Office of Mongolia, Labour Force Survey 2025. https://nada.nso.mn/mn/index.php/catalog/126

**Allocated speaking time.** 45 seconds.

## 12. The survey records individual monthly pay

**Purpose.** Establish the target population and show Figure 1.

**On screen.** 2,066 weighted Q4 person-interviews in the held-out distribution

**Data.** Age 25–54. Ordinary wage employee. Employer pays social insurance. Monthly main-job cash pay.

Figure 1. Survey-weighted Q4 wage-band shares.

**Mathematics and interpretation.** Divide F02 in thousand MNT by 1,000 to express pay in millions. Each bracket is the sum of eligible weights in (a,b] divided by all eligible Q4 weights.

**Speaker script.** “The original file contains 50,811 interviews. Restricting age, employment status, social insurance, payment form, period and positive pay leaves 8,003. Of those, 5,937 are used for training and 2,066 for the fourth quarter. The tallest observed bracket, above 1.5 and up to 2 million MNT, contains 30.85% of weighted employees. The survey can include bonuses, and its cash measure does not establish a uniform tax convention.”

**Transition.** “The wage amounts give us ranks. Employer start dates give us time.”

**Professor’s question.** Who is missing from this wage distribution?

**Answer.** Among others, self-employed people, unpaid workers, employees outside the age band, workers whose employers do not pay insurance and people paid over another period. The weights estimate the specified subpopulation.

**Visual design.** Use the full-width band chart with a sample definition and right-closed wage intervals.

**Sources.** National Statistics Office of Mongolia, Labour Force Survey 2025. https://nada.nso.mn/mn/index.php/catalog/126 · Mongolia Wage Search Study, p. 2; tables/bracket_shares.csv and sample_flow.csv.

**Allocated speaking time.** 65 seconds.

## 13. Tenure identifies rates under a stationary fixed wage

**Purpose.** Teach the two-stage econometric model.

**On screen.** A duration likelihood estimates mobility. Nine wage deciles per market estimate the wage schedule

**Mobility.** h(s) = δ(1+k)/(1+ks)  
E[elapsed tenure | s] = 1/h(s)

**Wages.** Minimize the sum of squared differences between weighted and theoretical deciles, holding k fixed.

**Mathematics and interpretation.** Constant arrivals to a fixed wage and survival exp(−ha) imply stock density h exp(−ha) for age a. Therefore 1/h is affine in rank. The likelihood integrates over the missing interview day. A fixed-k wage schedule is linear in nonnegative coefficients R,H,D.

**Speaker script.** “I see people partway through their jobs. Long spells are easier to sample, so I cannot treat interview tenure as a completed spell. Under stationarity and a fixed wage, the model predicts the distribution of elapsed age conditional on rank. Its level and slope distinguish job destruction from outside contacts. Using 5,933 valid tenures, I estimate those rates first. Then I choose wage coefficients to minimize nine decile discrepancies in each market.”

**Transition.** “What values do those two estimation stages deliver?”

**Professor’s question.** How can unobserved offers be estimated?

**Answer.** Only through maintained restrictions. At low wages more outside offers beat the current wage. At high wages fewer do. The relationship between wage rank and tenure identifies a rate ratio if other causes of that relationship are absent.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Mongolia Wage Search Study, p. 5, eqs. 5–6. · Van den Berg and Ridder (1998), Econometrica 66, 1183–1221. https://doi.org/10.2307/2999634 · tables/tenure_objectives.csv and wage_estimation_moments.csv

**Allocated speaking time.** 80 seconds.

## 14. Estimated search rates and wage schedules

**Purpose.** Present the main estimates with correct economic status.

**On screen.** Rates per month. Wage and productivity flows in million MNT per worker per month

| Parameter | Original, pooled | Extended, other | Extended, mining |
| --- | --- | --- | --- |
| Destruction δ | 0.01002 | 0.00965 | 0.00965 |
| Offers λ₁ | 0.00406 | 0.00523 | 0.00523 |
| Rate ratio k | 0.405 | 0.542 | 0.542 |
| Lower wage R | 0.548 | 0.929 | 1.359 |
| Minimum output p₀ | 5.248 | 2.073 | 3.128 |
| Productivity scale d | 0.000 | 2.378 | 2.665 |

**Mathematics and interpretation.** λ₁=kδ. Recover p₀ by dividing H by 1−(1+k)⁻² and adding R. Recover d by dividing D by log(1+k)+k/(1+k).

**Speaker script.** “The estimated monthly destruction rate is about one percent. In the sector model employed contacts arrive at a fitted intensity of 0.00523 per month. These rates are inferred rather than counted. The model also requires higher productivity and a higher lower wage in mining. The productivity parameters measure what a worker must be worth in this model to sustain the fitted schedules. No employer output was observed.”

**Transition.** “Let me show how to turn these numbers into a synthetic economy.”

**Professor’s question.** Were the discount rate and unemployed offer rate estimated in this table?

**Answer.** The wage and tenure fits require neither. A separate closed-model illustration assumes 4% effective annual discounting and chooses an admissible unemployed contact rate. It leaves these wage predictions unchanged.

**Visual design.** Use one full-width table. Left-align labels and right-align comparable numbers in each column.

**Sources.** Mongolia Wage Search Study, pp. 6, 10. · tables/parameter_audit.csv

**Allocated speaking time.** 50 seconds.

## 15. From data to an equilibrium wage prediction

**Purpose.** Explain the computational steps as a branching flowchart.

**On screen.** Analytical curves supply the scores. Synthetic workers check the implementation

Q1–Q3 interviews → tenure and wage ranks / nine wage deciles per market → fit equilibrium schedules → compute G and Q and compare with Q4 / draw equilibrium wages and check against G.

**Mathematics and interpretation.** The rate branch supplies k. The decile branch supplies Q̂. The optimizer obtains schedules, the mixture produces G, and U(0,1) employee ranks mapped through Q generate wages.

**Speaker script.** “Start with the same training sample on both branches. For one branch construct ranks and tenure and fit the rates. For the other collect weighted wage deciles. Combine them to solve firm schedules. From there I can evaluate the full CDF directly or simulate by drawing a sector and a uniform employee rank. Finally I compare both against Q4. The observed Q4 wage is never sampled to create a model wage.”

**Transition.** “Now we can put the three distributions on exactly the same axes.”

**Professor’s question.** Why use simulation when an analytical solution exists?

**Answer.** The analytical curves remove simulation noise from the scores. Independently sampling 200,000 wages per model checks the rank conversion and mixture code. The prior dynamic experiment also checks the continuous-time transitions.

**Visual design.** Use a branching left-to-right flowchart with training on the left and Q4 validation plus model simulation on the right.

**Sources.** Mongolia Wage Search Study, pp. 7, 10, 14. · tables/static_simulation_check.csv

**Allocated speaking time.** 50 seconds.

## 16. Observed wages and both model predictions

**Purpose.** Give the central three-distribution comparison, Figure 4.

**On screen.** 2025 Q4 employee shares in 500,000 MNT wage bands

Figure 4. Observed versus original and extended equilibrium wage shares.

**Mathematics and interpretation.** Empirical mass is weighted frequency in (a,b]. Model mass is G(b)−G(a). All series sum to one, including the >5 million overflow.

**Speaker script.** “The dark bars are survey reports, the orange bars are the original equilibrium, and the teal bars are the extension. Compare the band above 2.5 and up to 3 million. The original puts 24.0% there against 13.8% observed. The extension puts 14.2% there. Above 3 million the original has no workers at all. The extension puts workers there, but its ceiling still cuts off the very top.”

**Transition.** “A visual improvement should also appear in a quantitative score.”

**Professor’s question.** Does the histogram hide or fabricate the tail?

**Answer.** The last band contains every observation above 5 million, including the 9.5-million maximum. No within-band wage is imputed. The supplied empirical CDF retains each distinct wage.

**Visual design.** Use a full-width grouped chart with three directly comparable bars per wage band.

**Sources.** National Statistics Office of Mongolia, Labour Force Survey 2025. https://nada.nso.mn/mn/index.php/catalog/126 · tables/bracket_shares.csv; Figures 1–4.

**Allocated speaking time.** 80 seconds.

## 17. The extension improves fit but persistence wins

**Purpose.** Compare primary models, descriptive alternatives and inequality.

**On screen.** The wage distance is an average absolute gap across employee percentiles

| Distribution | W₁ (000 MNT) | KS | Mean (million MNT) | Gini |
| --- | --- | --- | --- | --- |
| Observed Q4 | — | — | 2.132 | 0.234 |
| Original BM | 271 | 0.198 | 1.903 | 0.199 |
| Extended BM | 180 | 0.112 | 1.972 | 0.211 |
| Lognormal | 149 | 0.114 | 1.987 | 0.222 |
| Earlier wages | 103 | 0.049 | 2.067 | 0.248 |

**Mathematics and interpretation.** W₁=∫|Qm−Qe|. Integrated quantile RMSE is the square root of ∫(Qm−Qe)² and emphasizes the tail. The Gini measures area between the Lorenz curve and equality.

**Speaker script.** “The original model’s average percentile gap is 271,000 MNT. The extension reduces it to 180,000 and also brings the Gini closer to the survey value. However, a lognormal distribution scores 149,000, and simply reusing the training distribution scores 103,000. So the extension improves our economic benchmark, while a forecaster with no wage-posting mechanism does better on this criterion.”

**Transition.** “How much of that fit depends on the spread we assign to firm productivity?”

**Professor’s question.** Can a simpler statistical model fit just as well?

**Answer.** Yes on Wasserstein distance. The model rankings depend on the metric: the primary extension has slightly smaller KS than the lognormal. Persistence wins both measures in Q4.

**Visual design.** Use one full-width table. Left-align labels and right-align comparable numbers in each column.

**Sources.** Mongolia Wage Search Study, p. 7. · tables/performance.csv; original_outputs/survey_scores.csv

**Allocated speaking time.** 70 seconds.

## 18. Changing productivity dispersion moves the upper tail

**Purpose.** Show Figure 8 and distinguish sensitivity from fresh estimation.

**On screen.** The two sector scales vary together while reservation wages adjust

Figure 8. Predicted pay at each rank under four productivity scales.

**Mathematics and interpretation.** Hold p₀, z, rates, r and sector shares fixed. Replace each d by c d and solve R−z−(λ₀−λ₁)I(R)=0 in each sector. Rebuild the two sector CDFs and invert the mixture.

**Speaker script.** “Halving both dispersion scales puts P99 near 3.08 million. At the estimated scales it reaches 3.93 million and at one and a half times the scales it reaches 4.79 million. Wider productivity differences also move the lower ranks and the mean. In fact the last case almost exactly matches the observed Gini, yet worsens the overall wage distance. Matching one inequality number cannot determine the correct mechanism.”

**Transition.** “The data also challenge assumptions other than productivity shape.”

**Professor’s question.** Is the zero-scale curve the original fitted baseline?

**Answer.** No. It keeps two sectors, their estimated minimum productivities, common sector-model hazards and outside values. Recovering the pooled baseline also requires identical sectors or collapse to one market and appropriate pooled parameters.

**Visual design.** Use a full-width percentile plot. Emphasize the fitted scale in teal.

**Sources.** tables/sensitivity_primitives.csv and sensitivity_scores.csv; Figure 8. · Mongolia Wage Search Study, p. 10, eq. 7.

**Allocated speaking time.** 60 seconds.

## 19. Two observations challenge the literal model

**Purpose.** State the strongest model and measurement limitations.

**On screen.** Support and employer tenure test different assumptions

**Wage support.** 10.70% of weighted Q4 workers fall outside the predicted wage range for their own sector.

**Stayer pay.** 18.78% of apparent stayers report a change in monthly pay between linked interviews.

**Mathematics and interpretation.** For each worker compare wage to [Rⱼ,w̄ⱼ] in their own sector. Sum weights outside and divide by all Q4 weights. Stayers share reported start month/year, not a verified employer ID.

**Speaker script.** “The aggregate curve hides some impossible wages. Even a wage inside the overall range can fall outside a worker’s own sector. There are 201 such out-of-range interviews in total. The tenure estimator also assumes a fixed wage at the current employer. Changes in pay among apparent stayers could be raises, hours, bonuses or reporting errors. Each would weaken the translation from wage rank and tenure to outside offers.”

**Transition.** “What conclusion survives these failures?”

**Professor’s question.** Does the closed-model unemployment result agree with national unemployment?

**Answer.** The target wage sample contains only employees. The illustrative extended pool gives 40.11%, while the separately reported national Q4 labour-force rate was 5.6%. The definitions differ, and the model cannot claim a national unemployment fit.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** National Statistics Office of Mongolia, Labour Force Survey 2025. https://nada.nso.mn/mn/index.php/catalog/126 · Ministry of Family, Labour and Social Protection, February 2026, p. 11, quoting NSO Q4 2025. https://mlsp.gov.mn/uploads/files/2026%2002%20sariin%20tanilcuulga.pdf · Mongolia Wage Search Study, pp. 6, 8–10. · tables/sector_validation.csv

**Allocated speaking time.** 65 seconds.

## 20. What the Mongolian wage evidence establishes

**Purpose.** Answer the question and state the scope of inference.

**On screen.** Employer heterogeneity improves held-out fit. The upper tail remains too short

**Held-out wage distance.** 271,000 MNT in the original model  
180,000 MNT in the extension  
103,000 MNT from carrying earlier wages forward

**Evidence still needed.** Linked employer IDs, base pay and hours would separate within-job pay growth from wage gains on moving.

**Mathematics and interpretation.** The paired gain is 91,114 MNT with approximate 95% PSU interval 49,000–139,000. Its sign is about predictive loss. It is not a variance share or worker-level treatment effect.

**Speaker script.** “My answer is qualified. Allowing productive employers to post higher wages improves the model’s prediction and explains why a job ladder can coexist with dispersion. It still understates the highest wages, and the observed wage distribution carried forward remains a better forecast for this quarter. I would defend this as a test of a mechanism. Measuring how much inequality it causes requires observing workers and employers together over time.”

**Transition.** “The backup slides contain the proofs, construction of the estimates and additional checks.”

**Professor’s question.** Can you state the result in one defensible sentence?

**Answer.** For the specified insured monthly wage employees, the two-sector model reduced the held-out average percentile gap by about one third relative to a single homogeneous market, while missing substantial upper-tail earnings.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Mongolia Wage Search Study, pp. 7–12. · original_outputs/cluster_intervals.csv

**Allocated speaking time.** 45 seconds.

# Technical appendix and academic defence

## 21. Notation and units

**Purpose.** Make each model object and unit unambiguous.

**On screen.** Technical appendix

**Values and rates.** U, W(w): discounted values (MNT).  
z, w, p: flows (MNT/month).  
r, δ, λ₀, λ₁: intensities per month.

**Distributions and ranks.** F: offers. G: employed workers.  
t=F(w), s=G(w), k=λ₁/δ.  
αⱼ: employment share. ℓ: workers per firm.

**Mathematics and interpretation.** Discounting a flow sums MNT/month over months to give MNT. Hazard times months is dimensionless. An annual effective discount rate converts by r=log(1.04)/12.

**Speaker script.** “I use p for output per worker and w for the monthly wage. Each sector has a lowest productivity p₀ and dispersion d. A(t)=1+k(1−t) shortens the algebra and a=1+k. Symbols F and G are especially important because our data are sampled from G.”

**Transition.** “Next I derive the worker’s value equations from one short interval.”

**Professor’s question.** Is 0.00965 a probability or a rate?

**Answer.** It is a monthly continuous-time intensity. Destruction within one month has probability 1−exp(−0.00965), about 0.960%. The probability of losing the current job also includes accepted outside offers.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Damdinsuren (2021), Introduction to Labour Economics with Search Frictions, slides 14–24. · Mongolia Wage Search Study, pp. 3–5.

## 22. Deriving the worker’s Bellman equations

**Purpose.** Show the dynamic-programming step and the ordering of jobs.

**On screen.** A short time interval separates income today from future opportunities

**Unemployed recursion.** U = zΔ + e⁻ʳΔ{U + λ₀Δ E[(W(X)−U)₊]} + o(Δ)

**Differentiate the employee equation.** [r+δ+λ₁(1−F(w))] W′(w) = 1

**Mathematics and interpretation.** Maximize the expected integral of discounted future flow. On a length-Δ interval the chance of two events is o(Δ). For the employed recursion add δΔ(U−W) and λ₁Δ E[(W(X)−W)₊]. Expand exp(−rΔ), divide by Δ, take the limit. At the moving lower bound x=w the gain is zero, giving the derivative displayed.

**Speaker script.** “A Bellman equation rewrites lifetime value as this instant’s income plus the continuation value after any event. The positive part encodes the right to reject. The derivative is the value of an extra unit of flow pay today, reduced by discounting and the chance of leaving the wage in question.”

**Transition.** “At the reservation wage those two lifetime values are equal.”

**Professor’s question.** What if a worker values amenities or hours separately?

**Answer.** The value ranking of offers may then differ from their monthly wage ranking. The integral over wages alone is inadequate and the simple upward-wage move rule can fail.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Damdinsuren (2021), Introduction to Labour Economics with Search Frictions, slides 14–24. · Mongolia Wage Search Study, pp. 3, 10.

## 23. Reservation wages and model closure

**Purpose.** Explain the outside-option locus, existence and normalization.

**On screen.** Which parameters cannot be recovered from employed wages alone?

**Worker indifference.** W(R)=U  
R−z=(λ₀−λ₁) I  
I=∫[W(x)−U] dF(x)

**Extended illustration.** r=0.003268/month  
0.00523 ≤ λ₀ ≤ 0.02358/month  
Midpoint 0.01441 gives u*=40.11%.

**Mathematics and interpretation.** At R the destruction term vanishes. Subtract Bellmans. Exchange the integrals over offer and current wage to get I=∫(1−t)w′(t)/[r+δ+λ₁(1−t)]dt. Integration by parts replaces w′ by w−R. Nonnegative z and λ₀≥λ₁ give the interval. As w_R=A²/a²≤1, I_R≤0 and the residual increases strictly, so a sign bracket gives one admissible root.

**Speaker script.** “Holding the estimated wage distributions fixed leaves several possible values for unemployment income and the unemployed contact rate. I use a midpoint solely to calculate a coherent scenario. For the baseline the same midpoint convention has a different interval and gives 56.75%. Both are conditional closed-pool calculations.”

**Transition.** “We also need a separate equation to connect firm offers to employee earnings.”

**Professor’s question.** Can the condition F at the top wage equals one determine R?

**Answer.** It relates the upper and lower endpoints. Worker indifference is the missing independent equation. The lecture’s simple homogeneous reservation formula additionally uses the limit as r tends to zero.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Mongolia Wage Search Study, pp. 10, 13. · tables/parameter_audit.csv

## 24. Stock and flow balance by wage rank

**Purpose.** Derive firm size and clarify the units of a wage density.

**On screen.** Watch which movements cross a wage cutoff

**Below a cutoff.** uλ₀F(w) = (1−u)G(w)[δ+λ₁(1−F(w))]

**Employment at a firm.** ds/dt = (1+k)/A(t)²  
ℓ(t) = [(1−u)L/M] ds/dt

**Mathematics and interpretation.** Combine uλ₀=(1−u)δ with the first equality to obtain s=t/A. By the quotient rule ds/dt=(A+kt)/A²=(1+k)/A². Divide employee mass (1−u)L ds by firm mass M dt. A density per unit of wage additionally has a factor f(w).

**Speaker script.** “Transitions inside the set of wages below the cutoff add and subtract one person within the same set. Only crossing the cutoff changes its size. Once ranks are related, a small firm rank band contains more workers near the top. This is why paying more raises employment.”

**Transition.** “The next equality balances that employment gain against the firm’s margin.”

**Professor’s question.** Where does the lecture’s wage-density expression need a correction?

**Answer.** Differentiation with respect to wage gives dG/dw=(dG/dF)f(w). The size formula uses the rank derivative dG/dF; omitting f is inappropriate for a density per MNT.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Damdinsuren (2021), Introduction to Labour Economics with Search Frictions, slides 14–24. · Mongolia Wage Search Study, pp. 3, 13.

## 25. Recovering the original offer and earnings CDFs

**Purpose.** Derive both distributions by inversion.

**On screen.** These expressions apply on the equilibrium wage support

**Offer CDF.** F(w) = (1+k)/k × [1−√((p−w)/(p−R))]

**Employee CDF.** G(w) = [√((p−R)/(p−w))−1]/k

**Mathematics and interpretation.** Divide equal profit by bottom profit to obtain (p−w)/(p−R)=(A/a)². Take positive square roots, solve A=1+k−kt for t. Invert Q₀(s) by writing 1+ks=√[(p−R)/(p−w)]. Set CDFs to zero below R and one above p−(p−R)/(1+k)².

**Speaker script.** “Here we can solve for both CDFs with a square root. Their shared endpoints do not make them equal. A bottom firm attracts fewer employees than a top firm, which changes the ranks in between. When p and R are fixed and k increases, the interior employee quantiles rise.”

**Transition.** “For heterogeneous firms the corresponding step is an integral.”

**Professor’s question.** How exactly does the extended model nest this baseline?

**Answer.** Set every dⱼ=0 and give all sectors the same p₀=p, R and rates, or put all mass in one sector. Then the integral solution equals the original equal-profit schedule at every rank.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Mongolia Wage Search Study, pp. 3–4. · Burdett and Mortensen (1998), International Economic Review 39, 257–273. https://doi.org/10.2307/2527292

## 26. Solving the heterogeneous wage schedule

**Purpose.** Explain why unbounded productivity still produces a finite upper wage.

**On screen.** The integrating factor gives a unique schedule for a given R

**Linear equation.** (w/A²)′ = 2kp(t)/A³  
w(t) = A²[R/a² + ∫₀ᵗ 2kp(v)/A(v)³ dv]

**Maximum posted wage.** w̄ = R+(p₀−R)(1−a⁻²)  
       + d[log(a)+k/a]

**Mathematics and interpretation.** Use A′=−k and the product rule. Split the integral into constant p₀ and −d log(1−v). After integration by parts the latter contributes dK. The v log v term tends to zero at the top, leaving log(a)+k/a. The global deviation sign verifies the constructed schedule.

**Speaker script.** “The differential equation balances the marginal cost of a raise with the worker it attracts. The integrating factor turns it into the derivative of a product. The exponential productivity term diverges only logarithmically, so its integral stays finite. The upper support is therefore an empirical restriction, which we can check directly.”

**Transition.** “What do calendar-month employer dates contribute to estimation?”

**Professor’s question.** Is uniqueness global across all possible labour-market models?

**Answer.** No. This solution is unique for the scalar initial-value problem at a fixed R. Under ordered rates and a sign bracket the closure root is unique. We establish the active, atomless equilibrium construction under the maintained primitives.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Bontemps, Robin and van den Berg (2000), International Economic Review 41, 305–358. https://doi.org/10.1111/1468-2354.00066 · Mongolia Wage Search Study, pp. 4, 13.

## 27. Ongoing spells and calendar-month tenure

**Purpose.** Separate sampled spell length, observed elapsed time and future censoring.

**On screen.** Length-biased sampling changes the likelihood

**Backward age.** g(a | w)=S(a | w)/E[T | w]  
For constant h, g(a | w)=h exp(−ha).

**Calendar recording.** D=ceil(a−V),   V uniform on [0,1)  
P(D=0)=1−(1−e⁻ʰ)/h

**Mathematics and interpretation.** A completed duration T with density f enters a stock sample with density t f(t)/E[T]. Conditional on T=t, backward age is uniform on [0,t] under stationary incidence. Integrate (1/t)t f(t)/E[T] over t≥a to get S(a)/E[T]. For m≥1, integrate e⁻ʰ⁽ᵐ⁻¹⁺ᵛ⁾−e⁻ʰ⁽ᵐ⁺ᵛ⁾ over v to get (1−e⁻ʰ)²e⁻ʰ⁽ᵐ⁻¹⁾/h.

**Speaker script.** “A current worker’s job has survived to interview. Its eventual end is unobserved. The survey also records only the start month. I account for both features by writing a likelihood for elapsed calendar months in a stationary stock. If hiring surged recently, the sampled age distribution would have more young spells even with the same exit rates.”

**Transition.** “Now use that probability for each weighted employee and fit the wage deciles.”

**Professor’s question.** Does the likelihood simply treat every recorded tenure as a completed exit?

**Answer.** No. It uses the equilibrium backward-age distribution and integrates over the unknown interview day. Only under exponential fixed-wage survival does backward age share the same distributional form as completed durations.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Mongolia Wage Search Study, p. 5, eqs. 5–6. · survey.py, log_age_mass and tenure_fit.

## 28. The wage estimator is constrained minimum distance

**Purpose.** Demonstrate what is optimized and what pins down the parameters.

**On screen.** One observed quantile is one target

**Design.** Q(s) = R + H Bₕ(s;k) + D Bᴅ(s;k)  
minimize Σ[Q̂(s)−Q(s)]²,   R,H,D ≥ 0

**Other activities at s=0.5.** 0.92890 + 0.66315(0.65750)  
+ 1.86577(0.21846) = 1.77251  
Observed training median = 1.80000

**Mathematics and interpretation.** Build one matrix row (1,Bₕ,Bᴅ) per decile. The two basis columns run from zero to one. Normalized weights construct each empirical quantile. The distance weights are the identity. Matrix rank is three in each extended sector and two in the homogeneous model; numerical uniqueness at fixed k does not eliminate functional-form dependence.

**Speaker script.** “The optimizer accepts an error at the median to reduce the total squared discrepancies across all nine targets. These are estimated distributional moments, not nine independent workers. I first estimate k from time information, since the wage distribution alone can support multiple productivity schedules.”

**Transition.** “Sampling from the model supplies a separate numerical check.”

**Professor’s question.** Could you just run OLS on wages and a mining dummy?

**Answer.** That regression estimates a mean difference. It does not enforce profit maximization, infer contact rates, or yield the equilibrium wage ladder. Linear least squares enters only after structural restrictions define the decile design matrix.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Mongolia Wage Search Study, p. 5. · tables/wage_estimation_moments.csv; estimate.py.

## 29. Two independent numerical checks

**Purpose.** Explain how to distinguish simulation error from empirical misfit.

**On screen.** Analytical formulas, stationary draws and transition simulation

**Known parameters.** 100,000 synthetic spells at δ=0.015, k=1.1  
Estimated δ=0.01509 and k=1.1077.

**Direct wage draws.** 200,000 per model, seed 5302025  
Maximum grid CDF error: 0.00185 original and 0.00198 extended.

**Mathematics and interpretation.** Uniform employee ranks mapped through Q produce stationary wages. In the transition check potential events are Poisson at Ω=max(λ₀,δ+λ₁), then selected with probabilities equal to each hazard divided by Ω. This reproduces the specified continuous-time intensities.

**Speaker script.** “The independent integral agreed with the closed form to a scaled discrepancy around seven times ten to the minus eleven. The earlier dynamic check started 120,000 workers unemployed, ran for 1,200 months and ended with mean employed pay 1.977 million against 1.972 analytically. This validates implementation of the model’s rules. It cannot establish those rules describe actual employers.”

**Transition.** “The next slide shows the observations used to test those rules.”

**Professor’s question.** How do I know Q4 was not used to generate synthetic wages?

**Answer.** The simulation takes training parameters, sector shares and fresh pseudorandom numbers. Q4 enters the scoring and plotting routines only. The shared-uniform comparison of the two models has its own seed and explicit synthetic IDs.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Mongolia Wage Search Study, pp. 7, 10, 14. · tables/static_simulation_check.csv; original_outputs/simulation_check.csv.

## 30. Constructing the employee sample

**Purpose.** Document the population, years, weights and exclusions.

**On screen.** Successive restrictions applied to the 2025 interviews

| Cumulative restriction | All interviews | Q1–Q3 | Q4 |
| --- | --- | --- | --- |
| All person-interviews | 50,811 | 38,087 | 12,724 |
| Age 25–54 | 19,290 | 14,475 | 4,815 |
| Ordinary paid employee | 8,796 | 6,549 | 2,247 |
| Employer pays social insurance | 8,033 | 5,962 | 2,071 |
| Cash last payment | 8,028 | 5,960 | 2,068 |
| Payment covers a month | 8,005 | 5,939 | 2,066 |
| Positive wage and weight | 8,003 | 5,937 | 2,066 |

**Mathematics and interpretation.** Filter year code 25 and ages 25–54, E04=3, E19=1, F01=1, F03=5, positive F02 and weight_cal_y. E27 years/months give 12(2025−start year)+interview month−start month. Four training start dates are invalid for tenure only.

**Speaker script.** “I kept the original pay reports, including observations above fitted support. Applying annual weights within a quarter estimates a wage distribution as a ratio of weighted counts. Repeated interviews appear on different dates, so resampling carries all waves of a PSU together. An earlier NSO questionnaire documents thousand-MNT recording, and the public F02 metadata match the supplied file’s nonmissing count, mean and range.”

**Transition.** “Here are the original and extended comparisons viewed separately.”

**Professor’s question.** Why not deduplicate every person across quarters?

**Answer.** The observations are person-interviews at different reference dates. Deleting repeats would change the target and rotation composition. The uncertainty calculation clusters waves; a separate Q4 evaluation restricts to previously unseen PSUs.

**Visual design.** Use one full-width table. Left-align labels and right-align comparable numbers in each column.

**Sources.** National Statistics Office of Mongolia, Labour Force Survey 2025. https://nada.nso.mn/mn/index.php/catalog/126 · Mongolia Wage Search Study, pp. 2, 6. · tables/sample_flow.csv

## 31. Comparing each wage model with the survey

**Purpose.** Make the two model-to-observation comparisons easy to inspect.

**On screen.** Figures 2 and 3 use identical bins, normalizations and vertical scales

Figures 2 and 3. Side-by-side observed versus fitted wage-band shares on the same axes.

**Mathematics and interpretation.** In each panel observed πb=Σω1{a<w≤b}/Σω and model πb=G(b)−G(a). The open upper band preserves all tail mass. Switching boundary conventions moves real wage atoms.

**Speaker script.** “On the left the baseline places nearly half of employees between 2 and 3 million and nobody above 3 million. On the right the extension spreads more mass into higher bands. It still puts too many people above 1 and up to 1.5 million, and too few above 1.5 and up to 2 million. These mismatches are easy to miss in a table of medians.”

**Transition.** “A cumulative plot removes dependence on the chosen band widths.”

**Professor’s question.** How much do bracket conventions matter with rounded wages?

**Answer.** With upper endpoints inclusive the original and extended TV distances are 25.38 and 15.30 percentage points. With lower endpoints inclusive they are 25.53 and 13.53. Both the levels and individual bracket discrepancies respond to wage heaping.

**Visual design.** Use aligned charts in two columns, with identical axes.

**Sources.** tables/bracket_shares.csv and bracket_boundary_sensitivity.csv; Figures 2 and 3.

## 32. The cumulative earnings distributions

**Purpose.** Explain where the wage CDFs differ and why ties matter.

**On screen.** Figure 5. Cumulative share of employed workers at each wage cutoff

Figure 5. Weighted empirical step CDF and stationary employee wage CDFs.

**Mathematics and interpretation.** The empirical CDF jumps by the weighted mass at each recorded wage. KS is the supremum of the absolute vertical difference. Evaluate both sides of an empirical jump for a continuous model.

**Speaker script.** “The observed CDF steps up sharply at common round wages. At 2 million exactly it jumps by 14.38 percentage points. Any smooth CDF passing through that jump is at least 7.19 points away on one side. This limits how well a continuous model can score before we even discuss economics. The upper part also shows real earnings continuing beyond the model ceilings.”

**Transition.** “Turn the axes around to see the discrepancy in units of pay.”

**Professor’s question.** Why not smooth the survey curve for a cleaner picture?

**Answer.** Smoothing would remove actual mass points, introduce a bandwidth choice and change KS. A step CDF and grouped chart display the observations honestly; latent contractual wage density would require an explicit measurement model.

**Visual design.** Use a full-width CDF plot with percent vertically and wages horizontally.

**Sources.** tables/cdf.csv and empirical_q4_ecdf.csv; Figure 5. · Mongolia Wage Search Study, p. 7.

## 33. The extended model misses the highest wages

**Purpose.** Read discrepancies in money at comparable employee ranks.

**On screen.** Figure 6. Employee wage quantiles, 2025 Q4

Figure 6. Employee wage quantiles P1 through P99.

**Mathematics and interpretation.** A weighted quantile is the first wage for which cumulative weight reaches s. Evaluate Q₀ analytically, and invert the two-sector mixture CDF to get the extended quantile.

**Speaker script.** “The extended model gives 3.033 million at P90 against 3 million observed. At P99 it gives 3.934 million against 5 million, a much larger miss. Meanwhile the original median is almost perfect. A few quantiles can hide opposite errors at other points of the distribution.”

**Transition.** “Those percentile differences translate into wage concentration.”

**Professor’s question.** Is the survey maximum a trustworthy estimate of a population ceiling?

**Answer.** A realized maximum is sampling-dependent, not an estimate of a structural bound by itself. However, if wages are measured exactly and the population is correctly defined, even one observation above the proposed bound contradicts that bound.

**Visual design.** Use a full-width percentile plot with wages vertically.

**Sources.** tables/quantiles.csv and performance.csv; Figure 6.

## 34. Lorenz curves measure concentration in the wage bill

**Purpose.** Distinguish wage inequality from average pay and percentile ratios.

**On screen.** Figure 7. Employees ranked by monthly earnings

Figure 7. Observed and model Lorenz curves, equality line and Ginis.

**Mathematics and interpretation.** At rank v the Lorenz ordinate is ∫₀ᵛQ(s)ds divided by mean wage. Twice the area between the diagonal and Lorenz curve gives the Gini. Use the weighted empirical distribution for the survey and integrated mixture quantiles for the models.

**Speaker script.** “The model Lorenz curves give the share of all wage payments going to the bottom fraction of employees. The observed Gini is 0.234, compared with 0.199 in the original and 0.211 in the extension. The extension moves concentration closer to the data but still understates it. This concerns employee wages, not household income or all Mongolians.”

**Transition.** “The last empirical backup asks if a different source supports the interpretation.”

**Professor’s question.** Can the model overstate P90/P10 yet understate the Gini?

**Answer.** Yes. The survey’s ratio is 2.727 and the extension’s is 2.801, but the Gini integrates all quantiles, including the top end above P90 where fitted pay is low.

**Visual design.** Use a full-width Lorenz diagram with both axes in percent.

**Sources.** tables/lorenz.csv and performance.csv; Figure 7.

## 35. Independent tests constrain the interpretation

**Purpose.** Check support, temporal robustness and overfitting with evidence outside targeted moments.

**On screen.** Administrative payroll, geographic holdouts and linked interviews

**2024 payroll.** Q2 fitted national maximum 4.651 million MNT.  
Official mining mean 5.095 million MNT.

**Unseen Q4 sampling units.** 459 interviews in 92 previously unseen PSUs.  
Wage distance 270,000 original and 179,000 extended.

**Mathematics and interpretation.** Any included subgroup mean is at most a true common support ceiling. The new-PSU test excludes each area seen in raw Q1–Q3. The linked three-month exit proxy is 4.36%, against 3.46% predicted.

**Speaker script.** “The 2024 exercise is an independent grouped fit using seven Q2 cutoffs. Its proposed national maximum is below the official mining average. That is a direct support contradiction for that fitted model. The geographic check in 2025 reaches a different conclusion about the ranking: the extension still beats the baseline. These two checks can coexist. One model is an improvement yet still has falsifiable errors.”

**Transition.** “I will close the backup material with the sources for each part of the argument.”

**Professor’s question.** Was there a second survey year validating the same estimated parameters?

**Answer.** No second household year was used. Payroll is a different year and population and has its own Q2 fit. Transporting the 2025 household parameters to it would conflate measurement and structural changes.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** NSO, Average Wage, 2024 Q2, figures 2, 4 and 6. https://downloads.1212.mn/deQ5V_3DthgR_pX0DN-r-5JdIWHqoh-ge9SU5l80.pdf · Mongolia Wage Search Study, pp. 7–8, 11–12.

## 36. Academic and statistical sources

**Purpose.** Give the literature its correct credit and identify primary evidence.

**On screen.** Theory, estimation and primary Mongolian data

**Theory and empirical search.** Burdett & Mortensen (1998), IER  
Bontemps, Robin & van den Berg (2000), IER  
Van den Berg & Ridder (1998), Econometrica

**Alternatives and official data.** Postel-Vinay & Robin (2002), Econometrica  
Hornstein, Krusell & Violante (2011), AER  
Mongolia NSO, 2025 LFS and 2024 payroll

**Mathematics and interpretation.** The references supply theory, methods and alternative wage-setting mechanisms. Mongolian empirical moments come from the supplied survey or official payroll releases.

**Speaker script.** “The lecture develops homogeneous posted wages. The international literature already develops productivity dispersion and shows how workers’ mobility can discipline wage models. The contribution here is the Mongolian evaluation and the ability to trace each result to explicit observations, parameters and code. The same sources also indicate what richer worker–employer data would allow us to test.”

**Transition.** “Return to the empirical comparison on slide 16 for discussion.”

**Professor’s question.** Which additional dataset would most improve identification?

**Answer.** Monthly linked employer–employee records with employer IDs, moves, base wage, bonuses and hours would let us directly test exit hazards and separate within-job wage growth. Employer output or offer records would independently discipline productivity and contact rates.

**Visual design.** Use two columns. Start with the left equation or fact, then explain the right.

**Sources.** Damdinsuren (2021), Introduction to Labour Economics with Search Frictions, slides 14–24. · Burdett and Mortensen (1998), International Economic Review 39, 257–273. https://doi.org/10.2307/2527292 · Bontemps, Robin and van den Berg (2000), International Economic Review 41, 305–358. https://doi.org/10.1111/1468-2354.00066 · Van den Berg and Ridder (1998), Econometrica 66, 1183–1221. https://doi.org/10.2307/2999634 · Postel-Vinay and Robin (2002), Econometrica 70, 2295–2350. https://doi.org/10.1111/j.1468-0262.2002.00441.x · Hornstein, Krusell and Violante (2011), American Economic Review 101, 2873–2898. https://doi.org/10.1257/aer.101.7.2873 · National Statistics Office of Mongolia, Labour Force Survey 2025. https://nada.nso.mn/mn/index.php/catalog/126 · NSO, Average Wage, 2024 Q2, figures 2, 4 and 6. https://downloads.1212.mn/deQ5V_3DthgR_pX0DN-r-5JdIWHqoh-ge9SU5l80.pdf
