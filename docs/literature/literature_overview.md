<div align="center">

# Literature overview

[![APA 7](https://img.shields.io/badge/APA%207-Citation%20Style-%23352898?style=flat&labelColor=%23138343)](https://doi.org/10.1037/0000165-000)
[![BibTeX file](https://img.shields.io/badge/Bibliography.bib-BibTeX%20File-%23352898?style=flat&labelColor=%23138343)](docs/literature/Bibliography.bib)
[![Source Files](https://img.shields.io/badge/docs/literature-Source%20Files-%23352898?style=flat&labelColor=%23138343)](docs/literature)

</div>

## Table of Contents

- [bibtex-Title: GattermannItschert2022ProactiveCustomerRetention](#bibtex-title-gattermannitschert2022proactivecustomerretention)
- [bibtex-Title: Truong2020SelectiveReviewChangePointDetection](#bibtex-title-truong2020selectivereviewchangepointdetection)
- [bibtex-Title: Abbasimehr2022AnalyticalFrameworkDynamicSegmentation](#bibtex-title-abbasimehr2022analyticalframeworkdynamicsegmentation)
- [bibtex-Title: Wang2024DynamicCustomerSegmentation](#bibtex-title-wang2024dynamiccustomersegmentation)
- [bibtex-Title: Mirkovic2022CustomerChurnPrediction](#bibtex-title-mirkovic2022customerchurnprediction)
- [bibtex-Title: MarinDiaz2022XAIChurnPrediction](#bibtex-title-marindiaz2022xaichurnprediction)
- [bibtex-Title: Civitarese2026XBCDBehavioralChangeDetection](#bibtex-title-civitarese2026xbcdbehavioralchangedetection)
- [bibtex-Title: Adams2007BayesianOnlineChangepointDetection](#bibtex-title-adams2007bayesianonlinechangepointdetection)
- [bibtex-Title: Killick2012OptimalChangepointDetection](#bibtex-title-killick2012optimalchangepointdetection)
- [bibtex-Title: Truong2018RupturesChangePointDetection](#bibtex-title-truong2018ruptureschangepointdetection)
- [bibtex-Title: VanHeesch2012FrameworkDocumentation](#bibtex-title-vanheesch2012frameworkdocumentation)
- [bibtex-Title: IbmCRISPDMGuide](#bibtex-title-ibmcrispdmguide)
- [bibtex-Title: Wickham2014TidyData](#bibtex-title-wickham2014tidydata)
- [bibtex-Title: KapoorNarayanan2023LeakageMLScience](#bibtex-title-kapoornarayanan2023leakagemlscience)
- [bibtex-Title: Kundisch2022TaxonomyDesigners](#bibtex-title-kundisch2022taxonomydesigners)
- [bibtex-Title: Unterkalmsteiner2023TaxonomyQualityAttributes](#bibtex-title-unterkalmsteiner2023taxonomyqualityattributes)
- [bibtex-Title: Nickerson2013TaxonomyDevelopment](#bibtex-title-nickerson2013taxonomydevelopment)
- [bibtex-Title: Rudin2019InterpretableModels](#bibtex-title-rudin2019interpretablemodels)
- [bibtex-Title: Gatt2018NaturalLanguageGeneration](#bibtex-title-gatt2018naturallanguagegeneration)
- [bibtex-Title: Artstein2008InterCoderAgreement](#bibtex-title-artstein2008intercoderagreement)
- [bibtex-Title: Morris2019SimulationStudies](#bibtex-title-morris2019simulationstudies)
- [bibtex-Title: Chavelli2026TSBSEG](#bibtex-title-chavelli2026tsbseg)
- [bibtex-Title: Opitz2024Metrics](#bibtex-title-opitz2024metrics)
- [bibtex-Title: Song2024FineSurE](#bibtex-title-song2024finesure)
- [bibtex-Title: Zhang2014MultiLabel](#bibtex-title-zhang2014multilabel)
- [bibtex-Title: DFG2023GenerativeAIStatement](#bibtex-title-dfg2023generativeaistatement)
- [bibtex-Title: HeckertFilliben2003NistSematechEDA](#bibtex-title-heckertfilliben2003nistsematecheda)
- [bibtex-Title: VanDenBurg2020ChangePointEvaluation](#bibtex-title-vandenburg2020changepointevaluation)
- [bibtex-Title: Wang2020TidyTemporalData](#bibtex-title-wang2020tidytemporaldata)
- [bibtex-Title: Thomson2023FactualAccuracyDataToText](#bibtex-title-thomson2023factualaccuracydatatotext)
- [bibtex-Title: Hyndman2021ForecastingPrinciplesPractice](#bibtex-title-hyndman2021forecastingprinciplespractice)

---

## bibtex-Title: GattermannItschert2022ProactiveCustomerRetention

**Title: `Proactive customer retention management in a non-contractual B2B setting based on churn prediction with random forests`**

**PDF:** `docs/literature/.literature-source-files/001_GattermannItschert2022ProactiveCustomerRetention.pdf`

**Summary:**
- **Topic:** Machine-learning-based prediction of partial customer churn and proactive retention management in a non-contractual B2B wholesale setting.
- **Goal:** Develop and validate a B2B churn prediction model, identify influential predictors, and test in a field experiment whether prediction-based targeting reduces churn and improves revenue development.
- **Method:** Logistic regression, linear support vector machines, and a weighted random forest with balanced class weights were tuned through grid search with 5-fold cross-validation; the best-performing model was selected using out-of-period evaluation and multiple monthly training time slices.
- **Data and unit of analysis:** Customer master data, invoicing transactions, CRM activity logs, and delivery-performance data from a large European convenience wholesaler; approximately 5,000 independent B2B customers were analyzed at customer level. Features used the preceding 12 months, while churn labels covered the subsequent three months.
- **Features or variables:** Recency, order frequency, monthly and quarterly revenue levels and variability, recent revenue development, segment-level revenue and order frequency, customer and company margins, delivery issues, product value not delivered, on-time in-full performance, number and recency of contacts with field representatives and phone agents, number of product segments ordered, returns, relationship length, contract conditions, store type, payment method, region, and assigned warehouse.
- **Detection or classification approach:** Binary prediction of future partial churn. A customer was labeled a churner when, over three months, revenue declined by at least 50% in at least one product segment and total revenue declined by at least 30% relative to the previous three months.
- **Explainability approach:** SHAP was used for global feature importance and local explanation of individual predictions. Summary plots ranked influential variables, while force plots showed which feature values increased or decreased a specific customer's predicted churn probability.
- **Evaluation:** Historical out-of-period testing used AUC, average precision, top-decile lift, precision, recall, true-positive rate, and false-positive rate. A randomized field experiment with 4,920 customers compared ML-based selection with random selection while holding the contacted proportion constant.
- **Key finding:** The random forest outperformed logistic regression and linear SVM, achieving AUC 0.758, average precision 0.331, and top-decile lift 3.625 on the reported test set; the respective random baseline values were 0.500, 0.099, and 1.000.
- **Key finding:** In the field experiment, ML-based targeting reduced the full-group churn rate from 12.93% to 11.55%. Controlling for predicted churn probability, customers in the ML treatment were reported as 15% less likely to churn, and their three-month revenue-change ratio was 4.2 percentage points higher.
- **Conclusion:** Prediction-based retention activities can reduce churn and improve short-term revenue development in a non-contractual B2B wholesale context, even with only a few thousand customers and existing phone-agent and field-representative processes.
- **Relevance classification:** Conceptually relevant.
- **Relevance to my research question:** The paper supports the use of longitudinal ERP-like transaction and CRM data to characterize customer behavior through revenue, order-frequency, product-segment, margin, and relationship variables. Its SHAP analysis is transferable to explain which dimensions drive a customer-level alert, but the study predicts a predefined churn outcome rather than detecting and typing arbitrary behavioral change points.
- **Limitation:** The study is based on a one-time experiment at one wholesale company. The authors also note unresolved issues around repeated retraining after customers have received retention treatments, limited data for uplift modeling, and uncertain generalizability to other B2B relationships.
- **Important distinction:** The paper studies supervised binary partial-churn prediction and intervention targeting. It does not perform Change Point Detection, derive a taxonomy of purchase-behavior change types, or classify multiple kinds of historical behavior change.

---

## bibtex-Title: Truong2020SelectiveReviewChangePointDetection

**Title: `Selective review of offline change point detection methods`**

**PDF:** `docs/literature/.literature-source-files/002_Truong2020SelectiveReviewChangePointDetection.pdf`

**Summary:**
- **Topic:** Selective review of offline methods for detecting multiple change points in univariate and multivariate time series.
- **Goal:** Organize the change point detection literature into a practical framework that helps practitioners select and combine methods for a given retrospective segmentation task.
- **Method:** The review characterizes each detection procedure through three components: a cost function defining segment homogeneity, a search method solving the segmentation problem, and a constraint or penalty controlling the number of detected changes.
- **Detection or classification approach:** The paper formulates offline Change Point Detection as selecting a segmentation that minimizes the sum of segment costs, either for a known number of changes or with an added complexity penalty when the number is unknown.
- **Features or variables:** The reviewed cost functions can detect changes in means, variances and covariance structures, probability distributions, regression coefficients, autoregressive coefficients, Poisson rates, ranks, and kernel mean embeddings; the framework supports multivariate observations in (\mathbb{R}^d).
- **Detection or classification approach:** Exact search methods include dynamic programming for a fixed number of changes and PELT for an unknown number under a linear penalty. Approximate methods include sliding windows, Binary Segmentation, Wild Binary Segmentation, Circular Binary Segmentation, and Bottom-Up Segmentation.
- **Detection or classification approach:** Parametric costs include (c_{L2}), Gaussian mean-and-scale costs, Poisson likelihood, piecewise linear regression, autoregressive models, and Mahalanobis-type metrics; non-parametric alternatives include empirical-distribution, rank-based, and kernel-based costs.
- **Explainability approach:** Not clearly stated in the paper. The methods identify temporal boundaries and homogeneous regimes, but the review does not provide a dedicated feature-contribution or local explanation method for why a particular multivariate change was detected.
- **Evaluation:** The review describes asymptotic consistency and empirical metrics including annotation error, Hausdorff distance, Rand index, precision, recall, and F1-score with a user-defined tolerance around true change points.
- **Key finding:** The choice of cost function determines the type of change that can be detected, while the search method mainly governs the trade-off between computational complexity and segmentation accuracy.
- **Key finding:** PELT provides an exact solution for linearly penalized segmentation and may achieve approximately linear complexity under stated assumptions; sliding-window and Bottom-Up methods are also linear in signal length, while Binary Segmentation has approximately (O(T\log T)) complexity and fixed-(K) dynamic programming has (O(KT^2)) complexity.
- **Conclusion:** A modular combination of cost function, search method, and constraint enables practitioners to design an offline Change Point Detection procedure suited to a specific signal model, type of change, computational budget, and knowledge of the number of changes.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** The paper provides a direct methodological foundation for segmenting multivariate customer-level ERP time series into behaviorally homogeneous periods. Its cost-function framework can be mapped to changes in revenue means, variability, product-category distributions, or multivariate customer profiles, while PELT and sliding-window methods are especially relevant candidate approaches for detecting behavioral transitions.
- **Limitation:** The review excludes Bayesian Change Point Detection methods and focuses on offline retrospective segmentation; it also assumes piecewise-stationary signals and does not address domain-specific change typologies, customer behavior interpretation, or causal explanations.

---

## bibtex-Title: Abbasimehr2022AnalyticalFrameworkDynamicSegmentation

**Title: `An analytical framework based on the recency, frequency, and monetary model and time series clustering techniques for dynamic segmentation`**

**PDF:** `docs/literature/.literature-source-files/003_Abbasimehr2022AnalyticalFrameworkDynamicSegmentation.pdf`

**Summary:**
- **Topic:** Dynamic B2B customer segmentation by representing transaction behavior as RFM time series and clustering customers with similar temporal patterns.
- **Goal:** Overcome the limitations of static customer segmentation by preserving the temporal order of transactions, identifying homogeneous behavioral groups, and interpreting each segment's dominant trends for CRM decision support.
- **Method:** The framework aggregates time-stamped transactions into periodic RFM series, computes pairwise time-series distances, applies hierarchical, spectral, and k-shape clustering, selects the best model using internal cluster-validity indices, and analyzes cluster centroid series.
- **Data and unit of analysis:** Eleven consecutive months of POS transaction data from a bank, comprising 2,156,394 purchases. The customers are grocery and appliance merchants, treated as B2B customers of the bank; transactions were aggregated into weekly bins.
- **Features or variables:** Recency, Frequency, and Monetary value are defined for each time interval. In the empirical study, Recency was removed because every selected customer transacted every day, and Monetary value was used as the behavioral representation because transaction count did not necessarily imply high value.
- **Detection or classification approach:** Customer-level Monetary time series were clustered using hierarchical clustering, normalized spectral clustering, and k-shape. The evaluated distance measures were Dynamic Time Warping, Complexity-Invariant Distance, temporal correlation coefficient, and Shape-Based Distance; solutions with four, five, and six clusters were compared.
- **Explainability approach:** Descriptive interpretation through cluster centroid time series, fitted trend lines, manually assigned segment labels, and analysis of seasonality and trend direction. The study does not provide local feature-contribution explanations for individual customers.
- **Evaluation:** Because no true cluster labels were available, the authors used the silhouette and Caliński–Harabasz internal validity indices to compare clustering-method and distance-measure combinations.
- **Key finding:** For grocery retailers, the best four-cluster solution was hierarchical clustering with Complexity-Invariant Distance, with silhouette 0.39 and Caliński–Harabasz 3641.14. For appliance retailers, spectral clustering with Complexity-Invariant Distance performed best, with silhouette 0.46 and Caliński–Harabasz 5696.5.
- **Key finding:** Both retailer groups were divided into High-Value, Middle-Value, Middle-to-Low-Value, and Low-Value segments. The centroid series revealed temporal patterns including growth, decline, relative stability, and recurring seasonality.
- **Conclusion:** Modeling customer transactions as time series can expose dynamic behavioral patterns that fixed-period aggregation may conceal, while the choice of time-series distance measure—particularly Complexity-Invariant Distance in this case—substantially affects segmentation quality.
- **Relevance classification:** Directly relevant.
- **Relevance to my research question:** The paper directly supports customer-level aggregation of transactional data into weekly behavioral time series and the use of temporal clustering to derive interpretable B2B behavior groups. Its centroid and trend analysis is relevant for defining change vectors and interpretable customer states, although it clusters complete trajectories rather than detecting specific change points or assigning individual detected transitions to a formal change-type taxonomy.
- **Limitation:** The empirical analysis uses only transaction data and lacks contextual variables such as location, store size, and staff count. The observation period is limited to eleven months, which the authors state restricts deeper behavioral analysis.
- **Important distinction:** The paper performs dynamic segmentation of complete customer time series, not Change Point Detection. Its labels describe overall value-based trajectory groups rather than discrete customer-level behavior changes such as revenue decline, assortment narrowing, or margin deterioration.

---

## bibtex-Title: Wang2024DynamicCustomerSegmentation

**Title: `A dynamic customer segmentation approach by combining LRFMS and multivariate time series clustering`**

**PDF:** `docs/literature/.literature-source-files/004_Wang2024DynamicCustomerSegmentation.pdf`

**Summary:**
- **Topic:** Dynamic segmentation of automotive-parts customers using multivariate customer-level time series and an extended LRFMS value model.
- **Goal:** Improve dynamic customer segmentation by addressing the randomness of the traditional Recency indicator, incorporating customer satisfaction, and clustering several behavioral dimensions jointly rather than relying on univariate time series.
- **Method:** The proposed DCSLM framework converts transactions into Length, modified Recency, Frequency, Monetary, and Satisfaction time series, computes feature weights, constructs fuzzy membership matrices from multivariate and dimension-specific distances, and applies spectral clustering, affinity propagation, and k-medoids.
- **Data and unit of analysis:** Approximately 300,000 transaction records from automotive-parts agents on a Chinese ASP/SaaS manufacturing value-chain platform, covering 2019–2021. Three product datasets were created for different parts categories, with customer behavior aggregated into two-week intervals.
- **Features or variables:** Length between first and last transaction in an interval; average modified Recency based on the last (p) transactions; transaction Frequency; accumulated Monetary value; and Satisfaction derived from product quality, delivery timeliness, and after-sales service ratings with equal weights in the empirical study.
- **Detection or classification approach:** Customers are clustered on complete multivariate LRFMS trajectories. DTW-D captures overall multivariate alignment, while composite measures combine DTW-D with dimension-level CID or SBD; Density Peaks Clustering is used to identify cluster centers before fuzzy membership construction.
- **Explainability approach:** Clusters are interpreted descriptively through representative centroid series, moving-average trend lines, mean Monetary levels, manually assigned segment labels, and associated marketing implications. The method does not provide local feature-attribution explanations for individual customer changes.
- **Evaluation:** Competing solutions with three, four, or five clusters were assessed using the silhouette index; broader comparisons used silhouette, Dunn Index, and Davies–Bouldin Index against an RFM variant and several multivariate clustering and customer-segmentation baselines.
- **Key finding:** The selected configurations achieved silhouette values of 0.7506 for PD1 with spectral clustering and DTW-D+SBD, 0.9313 for PD2 with the paper's reported best DTW-D+CID configuration, and 0.8804 for PD3 with DTW-D+SBD and five clusters.
- **Key finding:** Compared with the RFM-based DCSRM variant, DCSLM increased silhouette by 18.7283%, 14.6780%, and 21.6190% and Dunn Index by 35.66%, 28.56%, and 33.22% across PD1, PD2, and PD3, while also producing lower Davies–Bouldin values.
- **Conclusion:** Combining LRFMS with multivariate time-series clustering provides a more detailed representation of customer value and yields stronger internal clustering results than the traditional RFM-based alternative in the examined automotive-parts datasets.
- **Relevance classification:** Directly relevant.
- **Relevance to my research question:** The study directly demonstrates multivariate, customer-level temporal profiling from transaction data and derives interpretable customer groups from changes in frequency, monetary value, relationship duration, recency, and satisfaction. Its composite-distance and feature-weighting ideas are transferable to ERP-derived change vectors, although the study segments entire trajectories rather than detecting discrete change points or classifying individual change events.
- **Limitation:** The method has quadratic-order components and becomes slower as customer volume grows, potentially limiting timely reflection of recent changes. The analysis also relies mainly on transaction data and lacks variables such as location, reputation, and browsing history.
- **Important distinction:** The paper performs dynamic multivariate customer segmentation and trend interpretation, not Change Point Detection. Its labels—such as important retention, secondary important retention, development, loyal, and general customers—describe overall segment membership rather than a formal taxonomy of detected behavioral changes.

---

## bibtex-Title: Mirkovic2022CustomerChurnPrediction

**Title: `Customer Churn Prediction in B2B Non-Contractual Business Settings Using Invoice Data`**

**PDF:** `docs/literature/.literature-source-files/005_Mirkovic2022CustomerChurnPrediction.pdf`

**Summary:**
- **Topic:** Binary customer churn prediction in a non-contractual B2B setting using only invoice-level transaction data.
- **Goal:** Assess whether invoice data alone can support reliable churn prediction, how different historical feature-window lengths and churn definitions affect performance, and whether multi-slicing outperforms conventional single-slicing.
- **Method:** Logistic Regression with L2 regularization, linear-kernel Support Vector Machines, and Random Forests were trained with nested 10-fold cross-validation and grid-search hyperparameter tuning; models were tested on a more recent out-of-period dataset.
- **Data and unit of analysis:** Invoice data from an Eastern European B2B seller and distributor of agricultural goods and equipment, covering January 2019 to February 2022; 280,502 invoices, 1,962,152 invoice lines, and 3470 customers. Features and churn labels were constructed at customer level using monthly periods.
- **Features or variables:** Cumulative Features and monthly Delta Features derived from invoice date, customer, product, price, and quantity, including recency, invoice frequency, invoiced amounts, inter-purchase times, distinct-product counts, quantities, tenure, per-product statistics, standard deviations, and differences between the latest month and earlier months.
- **Detection or classification approach:** Churn was defined as no purchase during the subsequent one, two, or three months. Multi-slicing generated repeated monthly customer snapshots, while Delta Feature windows of 1, 3, 6, 9, or 12 months explicitly represented changes in purchasing patterns.
- **Explainability approach:** Global permutation-based feature importance was calculated for the best-performing models. The paper provides no local explanation of an individual customer's prediction and identifies explainable machine-learning methods as future work.
- **Evaluation:** A total of 45 multi-slicing models were evaluated using AUC and Top-Decile Lift; classifier differences were tested with one-way ANOVA and Tukey's HSD, while multi-slicing and single-slicing were compared using two-sample t-tests.
- **Key finding:** Random Forest achieved the highest average performance, with average AUC 0.8925 and average Top-Decile Lift 4.4375. Its best result was obtained for the two-month churn definition with a 12-month Delta Feature window: AUC 0.9050 and Top-Decile Lift 4.9090.
- **Key finding:** Multi-slicing outperformed single-slicing across the tested combinations; average Random Forest performance increased from AUC 0.8715 and Top-Decile Lift 3.9461 to AUC 0.8925 and Top-Decile Lift 4.4375. Differences were statistically significant for AUC, (p=0.001), and Top-Decile Lift, (p<0.001).
- **Conclusion:** Robust churn models can be built from invoice data alone, and longer historical periods generally improved the best-performing Random Forest models. Alternative one-, two-, and three-month inactivity definitions may support differentiated retention strategies.
- **Relevance classification:** Conceptually relevant.
- **Relevance to my research question:** The paper demonstrates how ERP-like invoice transactions can be aggregated into temporal customer profiles and how month-to-month difference features can quantify changes in frequency, monetary value, quantities, product diversity, and recency. However, these changes are used as predictors of future inactivity rather than detected, classified, and explained as distinct purchase-behavior change types.
- **Limitation:** The data come from one company, industry, and geographic region; the study does not test whether results generalize to other domains, does not investigate shorter cumulative-history periods, uses only three established classifiers, and does not provide detailed explainable-machine-learning analyses.
- **Important distinction:** The study predicts binary churn defined through future inactivity. It does not perform Change Point Detection, identify structural breaks in customer time series, derive a taxonomy of behavior-change types, or explain customer-specific historical changes.

---

## bibtex-Title: MarinDiaz2022XAIChurnPrediction

**Title: `XAI for Churn Prediction in B2B Models: A Use Case in an Enterprise Software Company`**

**PDF:** `docs/literature/.literature-source-files/006_MarinDiaz2022XAIChurnPrediction.pdf`

**Summary:**
- **Topic:** Explainable binary churn prediction for B2B software partners using CRM Contact Center interactions rather than purchase transactions.
- **Goal:** Develop a model-independent methodological process for predicting partner abandonment and explaining black-box model decisions through global and local Explainable Artificial Intelligence techniques.
- **Method:** A KDD- and CRISP-DM-based workflow combines RFID customer assessment, preprocessing, model comparison, class balancing, XGBoost prediction, k-means segmentation, and successive XAI analyses.
- **Data and unit of analysis:** CRM ticket data for 200,615 B2B software partners over 2018–2020; 198,493 partners remained and 2122 left, corresponding to a reported churn rate of approximately 1.06%. Each record represents an aggregated partner-level Contact Center profile.
- **Features or variables:** The RFID variables are recency—the days since the latest service request; frequency—the number of distinct service requests; importance—the average ticket importance; and duration—the total duration of all tickets. The target identifies a CRM “Cancellation Request.”
- **Detection or classification approach:** Logistic Regression, Random Forest, Support Vector Machine, K-nearest neighbors, Decision Tree Classifier, Gaussian NB, and XGboost were compared through K-fold cross-validation. XGboost was selected because it achieved the highest mean ROC AUC, 70.40, with mean accuracy of 98.75%.
- **Explainability approach:** The selected XGboost model was analyzed using global Partial Dependence Plots, global/local Individual Conditional Expectation, ELI5 permutation feature importance, local LIME explanations, local SHAP values, and the global/local Skater framework. The study also relates individual explanations to five RFID-based k-means partner clusters.
- **Evaluation:** Models were evaluated with ROC AUC and accuracy. Because the unbalanced XGBoost model classified no churn cases well but achieved zero recall for churn, the authors applied `scale_pos_weight` and SMOTE-Tomek balancing; the resulting test evaluation reported ROC AUC 0.70, overall accuracy 0.76, churn recall 0.57, churn precision 0.03, and churn F1-score 0.05.
- **Key finding:** Global ELI5 importance ranked importance first with weight 0.3610, followed by frequency 0.2542, duration 0.1998, and recency 0.1849; however, the authors caution that the importance variable is strongly concentrated around its mean and therefore regard this ranking as potentially misleading.
- **Key finding:** SHAP and Skater instead ranked frequency and recency as the strongest predictors, followed by duration and importance. The interpreted pattern indicates greater abandonment propensity among recently incorporated partners with low interaction frequency, whereas partners with more Contact Center interactions showed lower predicted abandonment propensity.
- **Conclusion:** The authors conclude that their agnostic XAI workflow can explain black-box churn predictions and that its results align with the RFID clustering: partners with lower recency and frequency ratings were concentrated in higher-risk clusters, while more established and interactive partners had lower abandonment propensity.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** The paper provides a transferable combination of global feature-effect analysis, local feature-contribution explanations, and interpretable customer clusters. These techniques are relevant for explaining which dimensions contribute to a detected customer-level change, although the analyzed variables concern Contact Center interactions rather than ERP purchase behavior.
- **Limitation:** The target is extremely imbalanced, and the balanced model obtains only 0.03 precision and 0.05 F1-score for churn despite improving churn recall to 0.57. In addition, the importance feature has little variation, which weakens the reliability of some global feature-importance results.
- **Important distinction:** The paper predicts an explicit cancellation request and explains churn classifications; it does not detect change points, compare before-and-after purchasing profiles, identify temporal purchase-behavior changes, or derive a taxonomy of ERP-based behavior-change types.

---

## bibtex-Title: Civitarese2026XBCDBehavioralChangeDetection

**Title: `X-BCD: Explainable Sensor-Based Behavioral Change Detection in Smart Home Environments`**

**PDF:** `docs/literature/.literature-source-files/007_Civitarese2026XBCDBehavioralChangeDetection.pdf`

**Summary:**
- **Topic:** Explainable, unsupervised detection and characterization of longitudinal behavioral changes from multimodal smart-home sensor data.
- **Goal:** Detect when sustained behavioral changes occur, determine how recurring routines reorganize across consecutive periods, and generate clinician-oriented natural-language explanations of those changes.
- **Method:** X-BCD combines interpretable feature encoding, offline multivariate Change Point Detection, density-based clustering within each segment, cross-segment cluster evolution tracking, template-based intermediate descriptions, and an LLM-based explanation module.
- **Data and unit of analysis:** Longitudinal sensor data from 17 people with Mild Cognitive Impairment living in real homes, observed for approximately 12–30 months; eight belonged to a neurodegenerative cohort and nine to a non-neurodegenerative cohort. The unit of analysis is a subject-specific, daily multivariate feature vector for each behavioral dimension.
- **Features or variables:** Knowledge-driven features cover sleep stages, sleep continuity and duration, sleep schedule, steps and elevation, physical-activity intensity, and cooking behavior. Examples include REM/deep/light sleep duration, wake-ups, time in bed, sleep start/end times, steps, distance, elevation, activity intensities, heart rate, cooktop-use duration, event counts, and time-of-day shares.
- **Detection or classification approach:** PELT with an (l_2) residual cost segments each behavioral time series into internally stable periods; the implementation uses `ruptures`, a minimum segment size of 90 days, and penalty (\beta=60). DBSCAN then identifies routines within each segment, and a thresholded bipartite graph compares clusters between a Reference Period and an Observation Period.
- **Explainability approach:** X-BCD defines six interpretable routine-evolution types: stable, drifting, novel, disappeared, split, and merged. Each change is described through cluster centroids, variance, prevalence, and a drift score combining centroid shift, prevalence change, and variance change; MedGemma 27B converts these grounded representations into explanations of global trend, habit dynamics, and potential implications.
- **Evaluation:** Because no ground-truth change annotations were available, the paper does not report change-detection precision, recall, F1, or detection delay. Evaluation instead uses cohort-level comparisons, distributions of change points and change-type mass, sensitivity analysis for (\beta), similarity threshold (\tau_s), and drift threshold (\tau_d), plus a preliminary expert assessment by neurologists.
- **Key finding:** Most routine mass was assigned to stable and drifting patterns, while novel and disappeared routines were less frequent and splits and merges were relatively rare for fine-grained dimensions. When sleep features were combined into a coarser representation, split and merge events became more frequent, showing that representation granularity materially affects the detected change typology.
- **Key finding:** The cohorts showed different descriptive change patterns: sleep-stage and cooking changes remained detectable for the neurodegenerative group even under stronger change-point penalties, while several changes in the non-neurodegenerative group disappeared earlier. The authors present this as hypothesis-generating evidence, not diagnostic validation.
- **Conclusion:** X-BCD provides structured and interpretable descriptions of how routines persist, drift, emerge, disappear, split, or merge over time. The authors argue that sleep-stage and cooking-related changes appear especially informative in their dataset, while emphasizing that the framework is decision support rather than a diagnostic system.
- **Relevance classification:** Directly relevant.
- **Relevance to my research question:** The framework closely matches the thesis structure: customer-period feature vectors could replace sensor-derived daily vectors; PELT could detect purchase-behavior change points; clustering could identify recurring purchasing profiles; and the six routine-evolution types offer a transferable basis for classifying stable, drifting, emerging, disappearing, splitting, or merging purchasing patterns. Its feature-grounded textual explanations also provide a concrete design for explaining which dimensions changed and how.
- **Limitation:** The evaluation uses only 17 subjects, no annotated ground truth, no state-of-the-art baseline comparison, no formal clinical validation, and only a subset of available behavioral dimensions. Hyperparameter tuning is difficult without labels, the method is retrospective rather than online, and residual LLM hallucinations remain possible.
- **Important distinction:** The paper performs actual multivariate temporal behavior-change detection and explicit change-type classification, unlike churn-prediction studies. However, its application domain is health monitoring with sensor data, not ERP transactions or B2B purchasing.

---

## bibtex-Title: Adams2007BayesianOnlineChangepointDetection

**Title: `Bayesian Online Changepoint Detection`**

**PDF:** `docs/literature/.literature-source-files/008_Adams2007BayesianOnlineChangepointDetection.pdf`

**Summary:**
- **Topic:** Online Bayesian detection of abrupt changes in the generative parameters of sequential data.
- **Goal:** Derive an exact online inference algorithm for estimating the most recent changepoint and predicting the next observation using only data observed up to the current time.
- **Method:** The approach recursively computes the posterior distribution of the current run length (r_t), defined as the time elapsed since the latest changepoint, through a message-passing algorithm that combines predictive probabilities with a prior hazard function.
- **Data and unit of analysis:** The paper evaluates the method on three univariate sequential datasets: 4050 well-log measurements, daily Dow Jones Industrial Average returns from July 1972 to June 1975, and weekly coal-mine disaster occurrences from 1851 to 1962.
- **Features or variables:** The method operates directly on sequential observations rather than engineered behavioral features. The demonstrations model changes in a Gaussian mean, a Gaussian variance, and a Poisson event rate.
- **Detection or classification approach:** At each new observation, probability mass either advances to (r_t=r_{t-1}+1) or resets to (r_t=0), indicating a possible changepoint. The transition probability is governed by a hazard function derived from the prior distribution over intervals between changepoints.
- **Explainability approach:** The posterior run-length distribution provides a probabilistic indication of when a change may have occurred, and the predictive distribution quantifies uncertainty. The paper does not provide feature-level contribution explanations, semantic change types, or natural-language explanations.
- **Evaluation:** The paper presents qualitative case-study demonstrations and plots of predictive means or volatility together with posterior run-length probabilities. It does not report labeled precision, recall, F1, false-alarm rate, detection delay, or comparative benchmark results.
- **Key finding:** In the well-log example, posterior resets to run length zero aligned visually with abrupt shifts in the signal mean, while predictive uncertainty increased immediately after detected changepoints.
- **Key finding:** The framework was applied without changing its core inference mechanism to Gaussian-mean, Gaussian-variance, and Poisson-rate models, illustrating its modularity across different likelihoods and data types.
- **Conclusion:** The authors present a simple, exact, predictive online Bayesian changepoint algorithm whose model-specific component can be replaced through a modular “pluggable” architecture.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** BOCPD is directly transferable to customer-level ERP time series for online detection of shifts in revenue, order frequency, assortment breadth, or other purchase-behavior variables. Its run-length posterior can express uncertainty and support early-warning alerts, but additional methods would be required to classify the detected change and explain which purchase dimensions caused it.
- **Limitation:** Exact per-step time and memory complexity grow linearly with the number of observations seen so far; truncating low-probability run-length hypotheses can reduce average complexity but does not remove the linear worst case. The method also assumes independent segment parameters and conditionally i.i.d. observations within each segment.
- **Important distinction:** The paper addresses online probabilistic changepoint detection and forecasting, not customer churn prediction, behavioral change typology, multivariate feature attribution, or causal explanation.

---

## bibtex-Title: Killick2012OptimalChangepointDetection

**Title: `Optimal detection of changepoints with a linear computational cost`**

**PDF:** `docs/literature/.literature-source-files/009_Killick2012OptimalChangepointDetection.pdf`

**Summary:**
- **Topic:** Efficient exact detection of multiple changepoints in long ordered data sequences by minimizing a penalized segment-cost function.
- **Goal:** Introduce an exact changepoint search method whose computational cost is linear in the number of observations under specified conditions, while retaining the globally optimal segmentation for the chosen objective.
- **Method:** The paper develops **Pruned Exact Linear Time (PELT)**, which extends Optimal Partitioning with a pruning rule that removes candidate changepoints that cannot be optimal in later iterations.
- **Data and unit of analysis:** Univariate ordered sequences are analyzed at the observation level. Evaluation uses simulated Normal data with changes in variance, simulated autoregressive data with changes in order and parameters, hourly North Atlantic wave-height data from January 2005 to September 2012, and a financial application in the supplementary material.
- **Features or variables:** Depending on the experiment, PELT detects changes in variance, mean and variance, or autoregressive structure; segment costs are based on negative log-likelihood, cumulative sum of squares, quasi-likelihood, or Minimum Description Length.
- **Detection or classification approach:** PELT minimizes the sum of segment costs plus a penalty for changepoints. It is compared with **Optimal Partitioning**, **Binary Segmentation**, **Segment Neighbourhood**, and, for autoregressive data, the genetic-algorithm implementation **Auto-PARM**.
- **Explainability approach:** No feature-contribution or local explanation method is provided. Interpretation is limited to the estimated changepoint locations, the resulting temporal segments, and the statistical property modeled within each segment.
- **Evaluation:** Simulation studies vary sequence length and number of changepoints and assess computational time, objective-function value, mean squared error of parameter estimates, correctly detected changepoints, and false detections. A detected changepoint is counted as correct when it lies within 10 time points of the true location.
- **Key finding:** When the expected number of changepoints increases linearly with sequence length and the theorem's assumptions hold, PELT has expected computational cost (O(n)); its worst-case complexity remains (O(n^2)).
- **Key finding:** In simulations, PELT was orders of magnitude faster than alternative exact methods and produced more accurate segmentations than Binary Segmentation, especially as the number and density of changepoints increased.
- **Key finding:** In the wave-height application, PELT detected 17 changepoints compared with 6 from optimal Binary Segmentation and produced a substantially better likelihood-based segmentation of high- and low-volatility periods.
- **Conclusion:** The authors conclude that PELT combines exact optimization with broad applicability and major computational savings over existing exact search procedures; although Binary Segmentation can be faster in practice, PELT offers substantial statistical-accuracy benefits.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** PELT is directly transferable as an efficient offline method for detecting structural changes in customer-level ERP time series. However, the paper does not address B2B purchasing data, multivariate customer profiles, behavioral change typologies, or explanations of which purchase features caused a detected change.
- **Limitation / Important distinction:** Linear computational cost depends particularly on the number of changepoints increasing linearly with data length; when changepoints increase more slowly, PELT may no longer scale linearly. The paper studies generic statistical changepoint detection rather than customer-behavior classification, churn prediction, or explainable purchase-change analysis.

---

## bibtex-Title: Truong2018RupturesChangePointDetection

**Title: `ruptures: change point detection in Python`**

**PDF:** `docs/literature/.literature-source-files/010_Truong2018RupturesChangePointDetection.pdf`

**Summary:**
- **Topic:** A Python library for offline multiple change point detection and segmentation of univariate or multivariate non-stationary signals.
- **Goal:** Provide non-specialists with a fast, documented, consistent, and modular framework for exploring non-stationary signals and combining change point algorithms with different statistical models.
- **Method:** The paper presents the software architecture and functionality of `ruptures`, organizing change point detection around separate search-method and cost-function components that can be freely combined or extended.
- **Data and unit of analysis:** The library accepts any univariate or multivariate signal represented as a NumPy array. The illustrative example uses a simulated two-dimensional piecewise-stationary signal with 500 observations and four changepoints.
- **Features or variables:** Supported cost functions can detect changes in mean, scale, linear relationships between dimensions, autoregressive coefficients, and more general distributions through kernel-based or Mahalanobis-type non-parametric costs.
- **Detection or classification approach:** Implemented search procedures include dynamic programming, detection with an (l_0) constraint, Binary Segmentation, bottom-up segmentation, and window-based segmentation. Detection can use a known number of changepoints, a cost budget, or a linear penalty when the number is unknown.
- **Explainability approach:** No feature-contribution, SHAP, causal, or local explanation method is described. Results can be interpreted through detected breakpoints, segment boundaries, the selected cost function, and visual inspection using the display module.
- **Evaluation:** The library includes quantitative segmentation metrics and visualization functions, but the paper does not report a systematic benchmark, comparative metric table, or empirical validation across real datasets.
- **Key finding:** The modular design separates optimization algorithms from cost functions, allowing users to compare methods, substitute models, and integrate new contributions through a consistent interface.
- **Key finding:** In the illustrative kernel example, an RBF kernel maps a simulated two-dimensional signal into a Hilbert space, and dynamic programming detects mean shifts in that transformed representation corresponding to changes in the original covariance structure.
- **Conclusion:** The authors present `ruptures` as a comprehensive change point detection library whose consistent interface, documentation, modularity, and compatibility with the Python scientific ecosystem facilitate method comparison and extension.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** `ruptures` provides a practical implementation framework for applying several offline change point methods to customer-level univariate or multivariate ERP time series. Its interchangeable cost functions could support detecting different statistical forms of purchase-behavior change, while its window-based and penalized methods enable comparison of alternative detection strategies.
- **Limitation:** The paper does not study B2B customers, ERP transactions, purchase-behavior features, behavioral change typologies, detection delay, false-alarm performance, or feature-level explanations.
- **Important distinction:** This is primarily a software-library paper about generic offline signal segmentation, not an empirical study of customer behavior, a classification of change types, or an explainable analysis of why a customer's purchasing behavior changed.

---

## bibtex-Title: VanHeesch2012FrameworkDocumentation

**Title: `A documentation framework for architecture decisions`**

**PDF:** `docs/literature/.literature-source-files/011_VanHeesch2012FrameworkDocumentation.pdf`

**Summary:**
- **Topic:** Documentation of software architecture decisions, architectural knowledge management, and communication of decision rationale.
- **Goal:** Develop a documentation framework that addresses different stakeholder concerns and supports architecture understanding, reviews, and decision reuse.
- **Method:** Development of a framework based on ISO/IEC/IEEE 42010, comprising four complementary viewpoints: Decision Detail, Decision Relationship, Decision Chronology, and Decision Stakeholder Involvement.
- **Data and unit of analysis:** Industrial case study of the Sandnet software project, comprising 56 documented architecture decisions, two architects, and a documented project duration of 13 months.
- **Evaluation:** Exploratory single-case embedded study using participant observation, focus groups, interviews, analysis of work artifacts, descriptive statistics, and qualitative analysis.
- **Key finding:** Creating the three evaluated decision views, including decision elicitation, required 24 person-hours, corresponding to approximately 0.65% of the total development effort.
- **Key finding:** The Decision Chronology viewpoint supported understanding changes over time, while the Decision Detail and Decision Relationship viewpoints supported understanding decision rationale and dependencies.
- **Conclusion:** Complementary decision views can support stakeholder communication, technical architecture reviews, and the reuse of architecture decisions with reasonable documentation effort.
- **Relevance classification:** Weakly relevant.
- **Relevance to my research question:** The framework provides an indirect conceptual basis for documenting methodological decisions and presenting temporal changes in a structured, stakeholder-oriented manner.
- **Limitation:** The Decision Stakeholder Involvement viewpoint was not empirically evaluated. Further case studies are required to establish external validity.
- **Important distinction:** The paper investigates the documentation and evolution of software architecture decisions rather than automatic customer behavior change detection, purchase behavior classification, or feature-contribution analysis.
- **Citation key note:** The citation key was extracted from the uploaded filename by removing the numerical prefix and file extension, as no separate BibTeX citation key was provided.

---

## bibtex-Title: IbmCRISPDMGuide

**Title: `IBM SPSS Modeler CRISP-DM Guide`**

**PDF:** `docs/literature/.literature-source-files/012_IbmCRISPDMGuide.pdf`

**Summary:**
- **Topic:** CRISP-DM (Cross-Industry Standard Process for Data Mining) as a standardized methodology and process model for conducting data mining projects.
- **Goal:** Provide structured guidance for translating business objectives into data mining tasks, developing analytical models, evaluating results, and communicating findings.
- **Method:** CRISP-DM comprises six phases: Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation, and Deployment. The process is iterative, flexible, and adaptable to project-specific requirements.
- **Business Understanding:** Defines business objectives, technical data mining goals, measurable success criteria, project requirements, assumptions, and constraints.
- **Data Understanding:** Includes data collection, descriptive statistics, exploratory data analysis, hypothesis formulation, and identification of missing values, measurement errors, and coding inconsistencies.
- **Data Preparation:** Includes data selection, cleaning, integration, aggregation, attribute derivation, normalization, and formatting. The guide estimates that data preparation typically accounts for 50–70% of a project's time and effort.
- **Data and unit of analysis:** An illustrative e-retail scenario combines purchase data, product databases, customer databases, and Web logs for approximately 30,000 registered customers. Transactional and event-level records are aggregated into session-level and customer-level representations.
- **Features or variables:** Illustrative customer behavior variables include purchase amounts, quantities ordered, items per purchase, total purchases per customer, session frequency, and customer activity.
- **Modeling approach:** Encourages iterative comparison of multiple models, systematic parameter adjustment, and documentation of modeling assumptions. The e-retail example discusses two-step clustering, Kohonen networks, C5.0 rulesets, and sequence analysis.
- **Evaluation:** Distinguishes technical model assessment from evaluation against business objectives. For supervised models, error rates are suggested; for unsupervised models, interpretability, deployability, and processing time are identified as possible evaluation criteria. Expert assessment is also encouraged.
- **Interpretability and reproducibility:** Emphasizes documenting data transformations, model parameters, analytical decisions, and results, alongside evaluating whether findings are logically meaningful and understandable to business stakeholders.
- **Practical relevance:** Deployment does not necessarily require productive system integration; communicating analytical findings to decision makers can also constitute deployment. Monitoring considerations include seasonal variation, model validity, accuracy thresholds, and changes in data.
- **Relevance classification:** Methodologically relevant at the research-process level.
- **Relevance to my research question:** CRISP-DM provides an overarching methodological framework for transforming ERP order data into customer-level purchase behavior profiles, iteratively comparing detection and classification approaches, documenting feature engineering decisions, and evaluating technical performance alongside business relevance and interpretability.
- **Important distinction:** The document is a methodological guide rather than an empirical scientific study. Its examples are illustrative, and it does not provide specific algorithms or empirical validation for temporal purchase behavior change detection, change typologies, or feature-contribution analysis. The citation key is taken from the filename because no separate key was supplied.

---

## bibtex-Title: Wickham2014TidyData

**Title: `Tidy Data`**

**PDF:** `docs/literature/.literature-source-files/013_Wickham2014TidyData.pdf`

**Summary:**
- **Topic:** Standardized data structuring and data preparation to facilitate statistical analysis, data manipulation, visualization, and modeling.
- **Goal:** Establish a consistent framework for organizing datasets according to their underlying semantics and developing compatible analytical tools.
- **Method:** Defines three fundamental principles of tidy data: each variable forms a column, each observation forms a row, and each type of observational unit forms a separate table. These principles are closely related to Codd’s third normal form.
- **Data preparation:** Identifies five common structural problems in messy datasets and demonstrates how melting, string splitting, and casting can resolve them.
- **Data manipulation:** Defines four fundamental operations: Filter, Transform, Aggregate, and Sort. Group-wise operations and joins enable the construction and integration of analytical datasets across different observational units.
- **Temporal data representation:** Demonstrates how regularly spaced observations stored across multiple columns can be transformed into a tidy structure with explicit temporal variables, facilitating longitudinal analysis.
- **Data and unit of analysis:** An illustrative case study uses individual-level mortality data comprising 539,530 deaths in Mexico in 2008 and 55 variables. Individual records are aggregated by cause of death and hour of day.
- **Detection approach:** Identifies unusual temporal patterns by calculating the mean squared deviation between group-specific hourly distributions and the overall hourly distribution. A robust linear model accounts for the relationship between sample size and deviation.
- **Threshold selection:** The case study excludes groups with 50 or fewer observations and selects unusual temporal patterns using a residual threshold of 1.5, which the author explicitly describes as somewhat arbitrary.
- **Descriptive interpretation:** Figure 4 (p. 20) visualizes unusual temporal profiles alongside the overall reference profile, enabling direct interpretation of deviations without establishing causal relationships.
- **Conclusion:** Consistent data structures and compatible analytical tools simplify the transition between data manipulation, visualization, and modeling while reducing unnecessary data transformations.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** The tidy data framework provides a methodological foundation for aggregating ERP transactions into customer-period observations, representing purchase behavior dimensions as separate variables, integrating master and transaction data, and constructing consistent multivariate customer-level time series. The case study additionally illustrates a transferable distance-based profile comparison approach.
- **Limitation:** The author acknowledges that the variance characteristics of the deviation estimator are unknown. Furthermore, the framework addresses data structuring rather than comprehensive data cleaning, and alternative representations may be more computationally efficient for certain multivariate methods.
- **Important distinction:** The paper demonstrates the identification of unusual temporal profiles relative to an overall reference distribution, rather than detecting structural changes within individual longitudinal time series. It does not investigate B2B purchasing behavior, Change Point Detection, or feature-contribution analysis. The citation key is taken from the filename because no separate key was supplied.

---

## bibtex-Title: KapoorNarayanan2023LeakageMLScience

**Title: `Leakage and the reproducibility crisis in machine-learning-based science`**

**PDF:** `docs/literature/.literature-source-files/014_KapoorNarayanan2023LeakageMLScience.pdf`

**Summary:**
- **Topic:** Data leakage, methodological pitfalls, inflated model performance, and reproducibility issues in machine-learning-based scientific research.
- **Goal:** Systematically investigate reproducibility failures caused by data leakage, develop a taxonomy of leakage types, and propose measures for detecting and preventing leakage.
- **Method:** Cross-disciplinary literature survey, development of a leakage taxonomy, introduction of model info sheets, and an empirical reproducibility study in civil war prediction.
- **Definition of data leakage:** Spurious relationships between independent variables and the target variable arising from data collection, sampling, or preprocessing strategies that lead to inflated estimates of model performance.
- **Leakage taxonomy:** Defines eight types of leakage: no test set, preprocessing on training and test sets, feature selection on training and test sets, duplicates in datasets, illegitimate features, temporal leakage, nonindependence between training and test samples, and sampling bias in the test distribution.
- **Temporal leakage:** When predicting future outcomes, training data must not contain information from periods after the test observations. Using future information during model development can produce misleading performance estimates.
- **Nonindependence of observations:** Dependencies between training and test samples, including repeated observations of the same observational unit, can invalidate performance estimates depending on the scientific claim. The authors discuss block cross-validation as a potential mitigation strategy.
- **Evaluation methodology:** Emphasizes clean train-test separation throughout preprocessing, modeling, and evaluation; legitimate feature selection; representative test distributions; appropriate evaluation metrics; and uncertainty quantification.
- **Key finding:** A survey of 22 publications across 17 scientific fields identified data leakage collectively affecting at least 294 papers.
- **Key finding:** In a reproducibility study of 12 civil war prediction papers, four contained leakage errors. After correction, the reported superiority of complex ML models over logistic regression (LR) largely disappeared. In one comparison, the AUC advantage of AdaBoost over LR decreased from 0.14 to 0.01 (Figure 3, p. 8).
- **Reproducibility approach:** Introduces model info sheets containing 21 questions addressing three fundamental requirements: clean train-test separation, legitimacy of model features, and correspondence between the test distribution and the distribution of scientific interest.
- **Conclusion:** Reliable scientific findings require more than computational reproducibility; they also require methodologically correct data analysis, transparent reporting, appropriate evaluation, and rigorous prevention of data leakage.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides a methodological foundation for leakage-aware evaluation of customer-level ERP time series, particularly chronological separation of reference and observation periods, avoidance of future information in feature construction and threshold calibration for early detection, consideration of dependencies between repeated customer observations, and fair comparison of detection approaches against simpler baselines.
- **Limitation and important distinction:** The literature survey represents a lower bound rather than a systematic estimate of leakage prevalence. Model info sheets cannot guarantee methodological correctness without computational reproducibility and sufficient expertise. The paper primarily investigates predictive modeling rather than retrospective Change Point Detection, purchase behavior change typologies, or feature-contribution analysis. The citation key is taken from the filename because no separate key was supplied.

---

## bibtex-Title: Kundisch2022TaxonomyDesigners

**Title: `An Update for Taxonomy Designers: Methodological Guidance from Information Systems Research`**

**PDF:** `docs/literature/.literature-source-files/015_Kundisch2022TaxonomyDesigners.pdf`

**Summary:**
- **Topic:** Systematic development, evaluation, and documentation of taxonomies in Information Systems (IS) research within the Design Science Research (DSR) paradigm.
- **Goal:** Advance existing methodological guidance for taxonomy development and extend it with structured recommendations for taxonomy evaluation. The research question is: "How should taxonomies be built and evaluated?"
- **Method:** Systematic analysis and coding of 164 taxonomy articles, identification of good practices and methodological gaps, iterative development of methodological recommendations, and evaluation through semi-structured expert interviews.
- **Taxonomy design approach:** Introduces an Extended Taxonomy Design Process (ETDP) comprising 18 numbered steps and 26 Taxonomy Design Recommendations (TDR). The process extends Nickerson et al. (2013) and is organized into six DSR activities: problem identification and motivation, definition of solution objectives, design and development, demonstration, evaluation, and communication (Figure 1, p. 428).
- **Meta-characteristic:** Defines the perspective from which a phenomenon is classified. All taxonomy dimensions and characteristics must relate to this meta-characteristic, which should be aligned with the intended purpose, target user groups, and evaluation goals.
- **Classification approach:** Combines empirical-to-conceptual (inductive) and conceptual-to-empirical (deductive) iterations. The authors recommend conducting at least one iteration of each approach and prioritizing empirical-to-conceptual iterations for descriptive taxonomies.
- **Empirical identification of characteristics:** Recommends considering qualitative techniques such as open coding, axial coding, selective coding, and card sorting, as well as quantitative techniques such as cluster analysis and text mining to identify characteristics and organize them into dimensions.
- **Taxonomy structure and refinement:** Recommends mutually exclusive and collectively exhaustive characteristics within each dimension, with explicit justification for deviations. Taxonomies can be iteratively refined through adding, renaming, swapping, splitting, merging, promoting, demoting, and deleting elements.
- **Evaluation:** Distinguishes objective ending conditions assessing formal validity, subjective ending conditions assessing applicability, and ex post evaluation assessing actual usefulness. Subjective conditions inherited from Nickerson et al. (2013) require taxonomies to be concise, robust, comprehensive, extendible, and explanatory.
- **Evaluation design:** Recommends defining evaluation goals, methods, criteria, and corresponding target values or thresholds. Potential evaluation goals include describing, identifying, classifying, analyzing, and clustering objects. Independent evaluation participants and new objects are encouraged where possible.
- **Key finding:** Of 160 articles developing taxonomies, 77% referenced Nickerson et al. (2013), but only 22% transparently documented the development process and 33% transparently presented the resulting taxonomy. Only 56 of the 164 analyzed articles (34%) evaluated a taxonomy.
- **Key finding:** Among articles evaluating taxonomies, the most frequently used evaluation methods were illustrations involving real-world objects (58%), illustrations involving existing research (15%), and expert interviews (9%). The most common evaluation criteria were usefulness (59%), comprehensiveness (47%), and applicability (39%).
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides a methodological foundation for systematically developing and evaluating a taxonomy of B2B purchase behavior changes by combining literature-derived behavioral dimensions with empirically observed ERP-based changes. Supports rule-based or clustering-based identification of characteristics, justified treatment of overlapping change types, transparent documentation of classification decisions, and evaluation of the taxonomy's usefulness for sales stakeholders.
- **Limitation and important distinction:** The ETDP and TDR were evaluated through expert interviews regarding understandability and expected usefulness, but further evaluation in naturalistic settings is required. The paper does not investigate purchase behavior changes, temporal detection algorithms, or feature-contribution analysis directly; its contribution is domain-independent methodological guidance for taxonomy design. The citation key is taken from the filename because no separate key was supplied.

---

## bibtex-Title: Unterkalmsteiner2023TaxonomyQualityAttributes

**Title: `A compendium and evaluation of taxonomy quality attributes`**

**PDF:** `docs/literature/.literature-source-files/016_Unterkalmsteiner2023TaxonomyQualityAttributes.pdf`

**Summary:**
- **Topic:** Systematic evaluation of taxonomy quality through well-defined quality attributes and measurable evaluation criteria in Software Engineering and Information Systems research.
- **Goal:** Consolidate overlapping definitions of taxonomy quality attributes, establish concrete measurements, and enable researchers and practitioners to evaluate and compare taxonomies for specific application purposes.
- **Method:** Literature review of 324 publications, independent data extraction by two researchers, synthesis of overlapping quality attribute definitions through constant comparison, and comparative evaluation of six taxonomies from three domains: construction, cyber security, and economic activities.
- **Quality attributes:** Defines seven non-overlapping taxonomy quality attributes: comprehensiveness, robustness, conciseness, extensibility, explanatory, mutual exclusiveness, and reliability. Distinguishes internal measurements based on taxonomy structure and documentation from external measurements based on actual taxonomy application.
- **Comprehensiveness:** Describes the ability to classify all known objects within the intended domain. Proposed measurements include design process quality and the count of unclassified objects.
- **Robustness:** Describes the ability to distinguish objects through semantically cohesive characteristics and distinct categories. Proposed measurements include the count of taxonomy constructs, semantic proximity and distance using word embeddings and doc2vec, and the count of misclassified objects.
- **Conciseness:** Describes the ability to classify objects using the minimum necessary number of dimensions, categories, and characteristics. Proposed measurements include a human memory heuristic, the amount and hierarchical depth of constructs, and the count of unused constructs.
- **Extensibility:** Describes the ability to add, modify, or remove dimensions, categories, and characteristics. Proposed measurements include documented extension points and the rate of change of the taxonomy.
- **Explanatory:** Describes the ability to classify an object based on its characteristics or infer its characteristics from its classification. Proposed measurements include classification decision support and orientation efficiency and effectiveness, measured through decision time and correctness.
- **Mutual exclusiveness:** Requires unique classification within each dimension. Proposed measurements include documented classification constraints and the identification of ambiguously classified objects.
- **Reliability:** Describes the consistency of classification decisions. Proposed measurements include inter-rater reliability and intra-rater reliability using metrics such as Cohen's Kappa, Fleiss' Kappa, and Krippendorff's alpha.
- **Evaluation and key finding:** The comparative evaluation uses internal measurements exclusively and demonstrates their usefulness for taxonomy selection. For example, Omniclass achieves higher robustness than Uniclass (0.79 versus 0.63) while maintaining identical conciseness (0.11). The authors generally observe a trade-off between robustness and conciseness, although exceptions exist (Table 5, p. 16).
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides concrete criteria for evaluating a taxonomy of ERP-derived purchase behavior changes, particularly classification coverage, distinguishability of change types, classification ambiguity, unnecessary categories, interpretability, and agreement between independent evaluators. The distinction between internal and external measurements supports both structural taxonomy assessment and empirical evaluation using detected behavioral changes and expert classifications.
- **Limitation and important distinction:** External measurements were proposed but not empirically evaluated because of resource and domain knowledge requirements. No validated quality thresholds or causal relationships between internal measurements and external quality attributes are established. The proposed structural measurements primarily assume hierarchical taxonomies. The paper addresses taxonomy quality rather than temporal change detection or feature-contribution explainability. The citation key is taken from the filename because no separate key was supplied.

---

## bibtex-Title: Nickerson2013TaxonomyDevelopment

**Title: `A method for taxonomy development and its application in information systems`**

**PDF:** `docs/literature/.literature-source-files/017_Nickerson2013TaxonomyDevelopment.pdf`

**Summary:**
- **Topic:** Systematic taxonomy development for classifying objects within a domain of interest, grounded in the Design Science Research (DSR) paradigm.
- **Goal:** Develop a rigorous, iterative taxonomy development method that replaces ad hoc classification approaches and produces useful taxonomies with conceptually and empirically justified dimensions and characteristics.
- **Method:** Literature survey of 73 taxonomy-related publications published up to 2009, comprising 41 Information Systems (IS), 20 Computer Science (CS), and 12 business-related papers, followed by methodological development and demonstration through a taxonomy of mobile applications.
- **Taxonomy definition:** Defines a taxonomy as a set of dimensions, each containing at least two mutually exclusive and collectively exhaustive characteristics. Every object must have exactly one characteristic within each dimension, allowing multidimensional classification.
- **Meta-characteristic:** Establishes an overarching characteristic from which all taxonomy characteristics must logically follow. Its selection depends on the taxonomy's intended purpose, target users, and expected application, thereby reducing arbitrary feature and dimension selection.
- **Taxonomy development approach:** Introduces a seven-step iterative method combining empirical-to-conceptual and conceptual-to-empirical approaches. The process begins by determining the meta-characteristic and ending conditions, followed by iterative taxonomy construction and refinement until all selected ending conditions are satisfied (Figure 1, p. 345).
- **Empirical-to-conceptual approach:** Examines subsets of empirical objects, identifies common and discriminating characteristics, groups similar objects using statistical techniques such as cluster analysis or informal methods, and organizes characteristics into dimensions.
- **Conceptual-to-empirical approach:** Derives dimensions and characteristics from existing theoretical foundations, domain knowledge, experience, and researcher judgment, followed by examination of empirical objects to assess their suitability.
- **Objective ending conditions:** Proposes eight additional objective conditions alongside mutual exclusivity and collective exhaustiveness. These include representative object coverage, absence of unused characteristics, absence of newly added or reorganized dimensions and characteristics in the final iteration, and uniqueness of dimensions, characteristics, and characteristic combinations (Table 2, p. 344).
- **Subjective ending conditions:** Defines five necessary quality attributes of a useful taxonomy: concise, robust, comprehensive, extendible, and explanatory. The authors acknowledge potential conflicts between conciseness and robustness and emphasize that these conditions are necessary but not necessarily sufficient for usefulness.
- **Evaluation:** Demonstrates the proposed method through six iterations involving 15 mobile application examples. The resulting taxonomy contains seven dimensions: Temporal, Communication, Transaction, Access, Multiplicity, Location, and Identity. Its usefulness is assessed through classification of existing applications and identification of unoccupied characteristic combinations (Table 9, p. 352).
- **Key finding:** Among the 73 surveyed publications, 24 used intuitive approaches, 27 used inductive approaches, 19 used deductive approaches, and three used other approaches. More than 40% (30 publications) did not explicitly identify their taxonomy development method, supporting the authors' motivation for systematic methodological guidance.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides a foundational methodology for constructing an interpretable taxonomy of B2B purchase behavior changes by combining literature-derived dimensions with empirically observed ERP-based change patterns. Its multidimensional structure supports representing simultaneous changes across different purchase behavior dimensions, while its ending conditions provide criteria for evaluating classification coverage, distinguishability, conciseness, and explanatory value.
- **Limitation and important distinction:** The method requires substantial researcher judgment, does not establish sufficient conditions for taxonomy usefulness, and is demonstrated in detail in only one application domain. Cluster analysis is discussed as a supporting technique rather than implemented in the demonstration. The paper provides a taxonomy development methodology, not an automatic temporal change detection or feature-contribution explanation algorithm. The citation key is taken from the filename because no separate key was supplied.

---

## bibtex-Title: Rudin2019InterpretableModels

**Title: `Stop Explaining Black Box Machine Learning Models for High Stakes Decisions and Use Interpretable Models Instead`**

**PDF:** `docs/literature/.literature-source-files/018_Rudin2019InterpretableModels.pdf`

**Summary:**
- **Topic:** Inherently interpretable machine learning models as an alternative to black box models with posthoc explanations, particularly in high-stakes decision-making.
- **Goal:** Challenge the assumed trade-off between predictive accuracy and interpretability, identify shortcomings of Explainable ML, and outline challenges in developing inherently interpretable models.
- **Method:** Conceptual commentary supported by theoretical arguments, optimization formulations, and examples from criminal justice, healthcare, credit risk assessment, energy reliability, and computer vision.
- **Explainability approach:** Inherently interpretable models expose their actual computations rather than relying on separate explanation models. Interpretability is domain-specific and can be achieved through sparsity, additivity, monotonicity, logical rules, or domain-specific structural constraints.
- **Classification approach:** Discusses logical models, including Certifiably Optimal Rule Lists (CORELS), decision trees, and rule sets, as well as sparse scoring systems generated using RiskSLIM (Risk-Supersparse-Linear-Integer-Models).
- **Global and local interpretability:** Distinguishes globally interpretable models from models that provide concise, locally interpretable explanations for individual decisions, even when the complete model is relatively complex.
- **Reported finding:** The author argues that complex classifiers do not necessarily outperform simpler interpretable models when structured data contain meaningful features and appropriate preprocessing is applied.
- **Reported finding:** A comparison presented in Table 1 shows that CORELS and COMPAS achieve similar true-positive, false-positive, true-negative, and false-negative rates on recidivism data, despite CORELS being substantially simpler and transparent.
- **Conceptual argument:** The Rashomon Set describes a collection of reasonably accurate predictive models. The author hypothesizes that sufficiently large Rashomon Sets may contain models that are both accurate and interpretable.
- **Conclusion:** Inherently interpretable models should be considered before deploying black box models with potentially misleading or incomplete posthoc explanations.
- **Relevance classification:** Conceptually relevant.
- **Relevance to my research question:** Provides a theoretical foundation for transparent, rule-based classification of purchase behavior changes using meaningful ERP-derived features and explanations that faithfully reflect the actual detection and classification logic.
- **Limitation:** The author acknowledges that constructing interpretable models can require substantial computational effort, domain expertise, and computationally difficult constrained optimization.
- **Important distinction:** Explaining a model's decision is not equivalent to explaining the real-world causes of an observed outcome. The paper does not investigate B2B purchase behavior, ERP time series, temporal change detection, or customer-specific change typologies; its relevance is primarily to the explainability and interpretability component of the thesis.

---

## bibtex-Title: Gatt2018NaturalLanguageGeneration

**Title: `Survey of the State of the Art in Natural Language Generation: Core tasks, applications and evaluation`**

**PDF:** `docs/literature/.literature-source-files/019_Gatt2018NaturalLanguageGeneration.pdf`

**Summary:**
- **Topic:** Natural Language Generation (NLG), particularly the automatic transformation of non-linguistic data into understandable natural language texts.
- **Goal:** Provide a comprehensive overview of NLG research developments since 2000, covering core tasks, system architectures, data-driven methods, applications, and evaluation approaches.
- **Method:** Literature survey synthesizing existing research on rule-based, statistical, and neural approaches to NLG, with particular emphasis on data-to-text generation.
- **Data and unit of analysis:** Reviews applications that transform numerical data, database records, sensor measurements, and structured knowledge representations into textual reports, including financial reports, weather forecasts, and clinical summaries.
- **Core tasks:** Identifies six fundamental NLG tasks: content determination, text structuring, sentence aggregation, lexicalisation, referring expression generation, and linguistic realisation.
- **Generation approach:** Distinguishes three architectural categories: modular architectures, planning-based approaches, and integrated or global approaches.
- **Temporal data processing:** Describes data abstraction and data interpretation as preprocessing stages for numerical inputs, including the identification of meaningful trends and events using signal processing techniques or fuzzy set theory.
- **Template-based generation:** Discusses predefined text templates with variable placeholders as an approach that provides control over output quality, particularly in domains requiring limited linguistic variation.
- **Evaluation:** Distinguishes intrinsic evaluation (correctness, readability, fluency, and semantic adequacy) from extrinsic evaluation (effectiveness in achieving application-specific objectives, such as supporting decision-making).
- **Key finding:** The literature survey identifies a transition from hand-crafted, domain-specific rules towards statistical, data-driven, and integrated generation approaches.
- **Conclusion:** The authors recommend combining multiple evaluation methods because human judgements, automatic metrics, and behavioural measures capture different dimensions of text quality and do not consistently correlate.
- **Relevance classification:** Conceptually relevant.
- **Relevance to my research question:** Provides a conceptual foundation for automatically translating detected purchase behavior changes, assigned change types, and quantified feature contributions into concise, understandable textual descriptions for sales personnel.
- **Limitation:** Hand-crafted templates require substantial manual development and scale poorly when considerable linguistic variation is required. Modular generation architectures are also susceptible to error propagation.
- **Important distinction:** The paper addresses the linguistic presentation of structured information rather than the detection, classification, or feature-contribution analysis of purchase behavior changes. It supports the communication layer of the thesis but does not empirically validate customer-level change detection using ERP data.

---

## bibtex-Title: Artstein2008InterCoderAgreement

**Title: `Inter-Coder Agreement for Computational Linguistics`**

**PDF:** `docs/literature/.literature-source-files/020_Artstein2008InterCoderAgreement.pdf`

**Summary:**
- **Topic:** Statistical measurement of inter-coder agreement and the reliability of manually annotated data.
- **Goal:** Examine the mathematical foundations, underlying assumptions, applicability, and interpretation of agreement coefficients used in computational linguistics.
- **Method:** Literature survey and mathematical comparison of agreement coefficients, supported by illustrative calculations and results from previous annotation studies.
- **Evaluation metrics:** Discusses percentage agreement, Scott’s π, Cohen’s κ, Fleiss’s multi-π, Krippendorff’s α, and weighted Cohen’s κ.
- **Chance correction:** Demonstrates why percentage agreement alone is insufficient, as observed agreement is influenced by the number of categories and their frequency distributions.
- **Krippendorff’s α:** Supports multiple annotators, missing values, and different magnitudes of disagreement through configurable distance functions for nominal, ordinal, interval, and ratio scales.
- **Key finding:** Scott’s π and Krippendorff’s α estimate expected agreement using pooled category distributions, whereas Cohen’s κ uses individual coder distributions. The authors demonstrate that differences between these approaches decrease as the number of annotators increases.
- **Key finding:** Highly imbalanced category distributions can produce high observed agreement but low chance-corrected agreement. Reliable annotation requires agreement on rare categories rather than merely agreement on the dominant category.
- **Quantitative finding:** In a previous anaphoric annotation study conducted by the authors with 18 coders, Krippendorff’s α varied depending on the selected distance metric: Jaccard (0.642), Passonneau (0.654), and Dice (0.691).
- **Evaluation design:** Discusses independent annotation, predefined coding guidelines, explicit annotator selection criteria, confidence intervals, and confusion matrices as components of reproducible reliability assessment.
- **Conclusion:** The authors recommend Krippendorff’s α when categories are not equally distinct, particularly for hierarchical classifications and set-valued annotations. They consider 0.8 a reasonable agreement threshold but reject its universal applicability.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides a statistical foundation for expert-based validation of the proposed purchase behavior change taxonomy, particularly for assessing whether independent experts consistently assign detected changes to the same change types. Weighted agreement coefficients could accommodate partial agreement between overlapping or related change types.
- **Limitation:** The interpretation of weighted agreement coefficients depends on the selected distance function and disagreement weights, reducing comparability across studies. Expert-based annotations may also have limited reproducibility across different annotator populations.
- **Important distinction:** Inter-coder agreement measures annotation reliability rather than objective validity or machine-learning performance. Agreement among experts does not establish that a detected purchase behavior change is objectively correct. The paper does not investigate B2B customers, ERP data, or temporal purchase behavior changes.

---

## bibtex-Title: Morris2019SimulationStudies

**Title: `Using simulation studies to evaluate statistical methods`**

**PDF:** `docs/literature/.literature-source-files/021_Morris2019SimulationStudies.pdf`

**Summary:**
- **Topic:** Systematic design, execution, analysis, and reporting of simulation studies for evaluating statistical methods under controlled conditions.
- **Goal:** Establish practical methodological guidance for conducting reproducible simulation studies and comparing statistical methods against known ground truth.
- **Method:** Methodological tutorial combining statistical theory, a review of 100 articles containing simulation studies published in Volume 34 of _Statistics in Medicine_ (2015), and a worked illustrative simulation study.
- **Evaluation framework:** Introduces ADEMP (Aims, Data-generating mechanisms, Estimands, Methods, Performance measures) as a structured framework for planning and reporting simulation studies.
- **Data-generating mechanisms:** Distinguishes parametric simulation from resampling existing datasets. Discusses simple, realistic, and deliberately extreme scenarios for evaluating methodological performance and robustness.
- **Experimental design:** Recommends varying multiple simulation factors through factorial designs to investigate interactions and identify conditions under which methods fail.
- **Performance measures:** Discusses bias, empirical standard error (EmpSE), mean squared error (MSE), confidence interval coverage, Type I error rate, power, sensitivity, and specificity. Metric selection should correspond to the specific evaluation target.
- **Method comparison:** Recommends applying competing methods to identical simulated datasets to reduce random variation in comparisons and ensure consistent evaluation conditions.
- **Simulation uncertainty:** Emphasizes reporting Monte Carlo standard errors (SEs) and determining the number of simulation repetitions based on the desired precision of estimated performance measures.
- **Reproducibility:** Recommends documenting data-generating mechanisms, storing random-number-generator states, checking simulated data characteristics, publishing simulation code, and investigating failed repetitions.
- **Quantitative finding:** Of the 100 reviewed simulation studies, 97 used parametric data-generating models, three used resampling methods, and 93 did not report Monte Carlo SEs for estimated performance.
- **Conclusion:** The authors identify insufficient transparency in simulation design and failure to quantify Monte Carlo uncertainty as two major shortcomings of existing simulation studies.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides a methodological foundation for evaluating Change Point Detection and rolling-window profile comparison through synthetic change injection with known change types, magnitudes, and occurrence times. The ADEMP framework is transferable to structured evaluation of detection accuracy, detection delay, false-alarm rates, and robustness when naturally labeled ERP data are unavailable.
- **Limitation:** Simulation results are specific to the selected data-generating mechanisms and experimental conditions. The paper does not investigate purchase behavior changes or customer-level time series; its contribution to the thesis concerns evaluation methodology rather than detection algorithms or change typologies.

---

## bibtex-Title: Chavelli2026TSBSEG

**Title: `TSB-SEG: A Systematic Time-Series Segmentation Benchmark`**

**PDF:** `docs/literature/.literature-source-files/022_Chavelli2026TSBSEG.pdf`

**Summary:**
- **Topic:** Systematic benchmarking of univariate and multivariate time-series segmentation methods, jointly evaluating Change Point Detection (CPD) and State Detection (SD).
- **Goal:** Identify whether individual segmentation methods consistently outperform alternatives, investigate the relationship between CPD and SD performance, and derive practical guidelines for algorithm selection and hyperparameter tuning.
- **Method:** Introduces TSB-SEG, a unified benchmark covering 26 algorithms, divided into a scalable main pool of 21 algorithms (15 CPD and 6 SD) and an extended-scope pool of five algorithms. All methods are integrated into the open-source library `tsseg`.
- **Data and unit of analysis:** 592 labeled time series from eight heterogeneous datasets covering human activity recognition, industrial monitoring, healthcare, robotics, simulations, and biology. Series contain 240–56,251 observations, 0–78 change points, and 1–43 distinct states. Multivariate series contain 4–10 dimensions. PAMAP2 provides an additional scalability evaluation with nine series containing up to 447,000 observations.
- **Detection approach:** Categorizes CPD methods by search procedure (profile and peaks, bottom-up, top-down, convex relaxation, optimal dynamic programming, Bayesian search) and homogeneity criterion (statistical models, distribution comparisons, subsequence shapes, learned representations). Evaluated methods include PELT, BinSeg, BottomUp, Window, DynP, ClaSP, and BOCD.
- **Classification approach:** Distinguishes three SD approaches: state-sequence methods, segment-then-group methods, and window clustering. SD extends CPD by assigning identical state labels to structurally similar, potentially non-contiguous segments.
- **Evaluation design:** Compares Default and Parameter-search configurations under Non-Guided conditions (unknown number of change points or states) and Guided conditions (ground-truth number provided). Statistical comparisons use two-sided Wilcoxon signed-rank tests with Holm correction.
- **Evaluation metrics:** CPD is evaluated using F1-score with a 1% localization margin, Covering, Gaussian F1, and Bidirectional Covering (BiC). SD is evaluated using Adjusted Rand Index (ARI), Adjusted Mutual Information (AMI), temporally-weighted ARI (WARI), and State Matching Score (SMS). SMS distinguishes four interpretable error types: Delay, Transition, Isolation, and Missing.
- **Key finding:** In Non-Guided CPD, PELT, BottomUp, and BinSeg form the statistically tied leading group, with mean tuned BiC scores of 0.68–0.69. ClaSP achieves 0.70 but performs less consistently across individual series. Figure 6 demonstrates PELT's favorable accuracy-runtime trade-off, achieving a BiC of 0.69 with a median runtime of 0.65 seconds, compared with approximately 18 seconds for ClaSP.
- **Key finding:** CLaP achieves the highest mean tuned SMS for SD, with 0.63 under Non-Guided conditions and 0.71 under Guided conditions. Time2State and E2USD demonstrate greater robustness on complex multivariate series.
- **Key finding:** CPD accuracy is a useful but imperfect proxy for SD accuracy. Approximately 34% of evaluated SD runs exhibit an absolute difference between SMS and BiC of at most 0.05. Correct change-point localization does not necessarily guarantee correct state identification, particularly when states recur.
- **Conclusion:** No segmentation algorithm consistently dominates across datasets. PELT, BinSeg, and BottomUp provide strong general-purpose CPD performance, while dataset characteristics and hyperparameter selection substantially influence results. For most methods, tuning a single penalty, window-size, or threshold parameter captures most of the performance improvement.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides empirical justification for comparing PELT with window-based detection methods on multivariate ERP customer time series. The distinction between boundary detection and subsequent state classification supports separating purchase behavior change detection from change-type assignment. The segment-then-group approach also provides a methodological connection to clustering detected behavioral changes.
- **Limitation and important distinction:** The benchmark focuses on offline segmentation, moderately multivariate data, and discrete changes; gradual transitions and mixed or hierarchical states are only partially addressed. Tuned scores are optimistic because hyperparameters are selected using evaluation labels. The paper does not investigate ERP purchase behavior, business-oriented change typologies, or feature-contribution explanations. Its Delay error category describes boundary localization errors rather than online detection delay.

---

## bibtex-Title: Opitz2024Metrics

**Title: `A Closer Look at Classification Evaluation Metrics and a Critical Reflection of Common Evaluation Practice`**

**PDF:** `docs/literature/.literature-source-files/023_Opitz2024Metrics.pdf`

**Summary:**
- **Topic:** Mathematical properties, interpretability, and appropriate selection of evaluation metrics for multi-class classification, particularly under imbalanced class distributions.
- **Goal:** Clarify the properties of commonly used classification metrics, investigate whether they satisfy researchers' expectations, and provide guidance for transparent and justified metric selection.
- **Method:** Mathematical analysis of confusion-matrix-based evaluation metrics, supported by formal proofs, illustrative examples, an empirical comparison of classification system rankings, and a review of 42 SemEval classification shared-task overview papers.
- **Evaluation metrics:** Analyzes Accuracy (Micro F1), macro Recall, macro Precision, two variants of macro F1, weighted F1, Cohen’s Kappa, and Matthews Correlation Coefficient (MCC).
- **Metric properties:** Defines five desirable properties: monotonicity (PI), class sensitivity (PII), class decomposability (PIII), prevalence invariance (PIV), and chance correction (PV).
- **Prevalence calibration:** Introduces confusion matrix scaling that equalizes class prevalence while preserving relative within-class error distributions, thereby making evaluation metrics invariant to class prevalence.
- **Key finding:** Macro Recall satisfies all five defined metric properties and provides strict chance correction with a baseline of 1/n for n classes. It is equivalent to Accuracy after prevalence calibration.
- **Key finding:** Conventional macro F1, calculated as the arithmetic mean of class-wise F1 scores, is not prevalence-invariant. Consequently, unweighted averaging across classes does not necessarily ensure equal treatment of classes.
- **Key finding:** Two different metrics are commonly called macro F1: the arithmetic mean of class-wise F1 scores and the harmonic mean of macro Precision and macro Recall. Their mathematical properties and interpretations differ, requiring explicit specification of the calculation formula.
- **Key finding:** As summarized in Table 5, weighted F1, Cohen’s Kappa, and MCC violate monotonicity, meaning that additional classification errors can increase their scores under certain conditions. Accuracy and weighted F1 are strongly influenced by class prevalence.
- **Quantitative finding:** Among the 42 reviewed shared-task papers, only 23.8% provide a metric formula, 10.9% provide a sensible justification for metric selection, and 73.8% provide no substantive justification or merely refer to established practice.
- **Conclusion:** No universally optimal classification metric exists. The author recommends explicitly defining and justifying evaluation metrics, reporting complementary measures such as Accuracy and macro Recall, and presenting class-wise recall scores where appropriate.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides a mathematical foundation for evaluating the automatic classification of purchase behavior changes into interpretable change types, particularly when individual change types occur with unequal frequencies. Supports the justified selection of macro Recall, macro F1, class-wise Precision and Recall, and confusion matrices to assess classification performance without obscuring performance on rare change types.
- **Limitation and important distinction:** The analysis concerns multi-class classification against reference labels and does not account for complex phenomena such as domain shifts. It does not evaluate temporal change-point localization, detection delay, ERP data, or feature-contribution explanations. Its relevance is primarily to evaluating change-type classification rather than temporal change detection.

---

## bibtex-Title: Song2024FineSurE

**Title: `FineSurE: Fine-grained Summarization Evaluation using LLMs`**

**PDF:** `docs/literature/.literature-source-files/024_Song2024FineSurE.pdf`

**Summary:**
- **Topic:** Fine-grained, automated evaluation of text summarization using Large Language Models (LLMs).
- **Goal:** Overcome the limitations of summary-level Likert-scale evaluations by introducing a multidimensional framework that identifies individual factual errors and missing key information.
- **Method:** FineSurE combines sentence-level fact checking and keyfact-level alignment using LLMs, with GPT-4-turbo as the default evaluator.
- **Data and unit of analysis:** FRANK (2,246 summaries from nine summarization systems) and REALSumm (2,500 summaries from 25 summarization systems), based on news articles with human annotations.
- **Evaluation dimensions:** Faithfulness (proportion of factually correct sentences), completeness (proportion of covered keyfacts), and conciseness (proportion of sentences aligned with keyfacts).
- **Classification approach:** Classification of factual errors into seven established types: out-of-context, entity, predicate, circumstance, grammatical, discourse link, and coreference errors, supplemented by the categories "other error" and "no error".
- **Explainability approach:** Sentence-level error categorization with concise textual reasoning and explicit mapping between keyfacts and corresponding summary sentences, returned in structured JSON format.
- **Evaluation:** Comparison against similarity-based, NLI-based, QA-based, and LLM-based evaluators, including ROUGE, BERTScore, BARTScore, SummaC-Conv, UniEval, QAFactEval, and G-Eval. Evaluation metrics include balanced accuracy (bAcc), Pearson correlation, Spearman correlation, and rank correlation.
- **Key finding:** FineSurE (GPT-4) achieves 86.4% balanced accuracy for sentence-level factual error detection and 42.2% mean accuracy for error-type classification, compared with 29.1% for fine-tuned Bart-Large (Tables 1–2).
- **Key finding:** FineSurE outperforms G-Eval in summary-level Pearson correlation with human judgments for completeness (0.688 vs. 0.314) and conciseness (0.505 vs. 0.314; Table 3).
- **Conclusion:** Fine-grained fact checking and keyfact alignment provide more detailed assessments of summarization quality than conventional summary-level evaluation.
- **Relevance classification:** Weakly relevant.
- **Relevance to my research question:** Indirectly relevant to evaluating the faithfulness, completeness, and conciseness of automatically generated textual descriptions of detected purchase behavior changes, should LLM-based explanations be incorporated into the thesis.
- **Limitation:** Evaluation is primarily restricted to the news domain; other domains may require domain-specific prompt adjustments. Accurate classification of individual factual error types remains challenging.
- **Important distinction:** The paper evaluates textual summaries rather than temporal purchase behavior changes. It does not investigate ERP data, Change Point Detection, customer behavior typologies, or feature-contribution analysis. The citation key used above is derived from the uploaded filename because no separate BibTeX citation key was provided.

---

## bibtex-Title: Zhang2014MultiLabel

**Title: `A Review on Multi-Label Learning Algorithms`**

**PDF:** `docs/literature/.literature-source-files/025_Zhang2014MultiLabel.pdf`

**Summary:**
- **Topic:** Multi-label learning, where individual instances represented by feature vectors can simultaneously belong to multiple classes rather than a single mutually exclusive class.
- **Goal:** Provide a comprehensive review of multi-label learning fundamentals, evaluation metrics, representative algorithms, label correlations, and related learning settings.
- **Method:** Theoretical literature review of eight representative multi-label learning algorithms, comparing their underlying principles, computational complexity, label-correlation strategies, application domains, and optimization objectives.
- **Classification framework:** Distinguishes between problem transformation methods, which convert multi-label problems into established learning problems, and algorithm adaptation methods, which modify existing algorithms to handle multi-label data directly (Section 3.1, Figure 2).
- **Problem transformation methods:** Binary Relevance, Classifier Chains, Calibrated Label Ranking, and Random k-Labelsets.
- **Algorithm adaptation methods:** Multi-Label k-Nearest Neighbor (ML-kNN), Multi-Label Decision Tree (ML-DT), Ranking Support Vector Machine (Rank-SVM), and Collective Multi-Label Classifier (CML).
- **Label correlations:** Distinguishes first-order strategies that treat labels independently, second-order strategies that consider pairwise label relationships, and high-order strategies that model more complex dependencies at increased computational cost.
- **Threshold calibration:** Relevant labels can be selected using fixed thresholds, thresholds learned from training examples, or rankings that determine the number of relevant labels assigned to an instance.
- **Evaluation:** Distinguishes example-based and label-based metrics, including Subset Accuracy, Hamming Loss, Precision, Recall, F-measure, Ranking Loss, Average Precision, and macro-/micro-averaged AUC. Subset Accuracy requires an exact match of label sets, whereas Hamming Loss measures incorrectly classified instance-label pairs.
- **Key insight:** Binary Relevance offers a computationally efficient and straightforward classification approach but ignores dependencies between labels. Classifier Chains incorporate label correlations by using preceding label predictions as additional inputs.
- **Temporal relevance:** The authors discuss concept drift in multi-label data streams as a related learning problem, referencing existing approaches involving classifier updates, decreasing weights for historical observations, and change detectors. These approaches are not independently evaluated in the paper.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides a theoretical foundation for assigning multiple overlapping change types to individual detected purchase behavior changes, rather than enforcing mutually exclusive categories. For example, revenue decline, assortment narrowing, and margin deterioration could be represented as simultaneous labels. The reviewed classification and evaluation methods are potentially transferable to ERP-derived change vectors, provided suitable labeled data are available.
- **Limitation:** The authors identify the lack of a formal characterization of label correlations and principled mechanisms for exploiting them as open research problems. The review does not conduct an independent empirical comparison of the eight algorithms.
- **Important distinction:** The paper addresses supervised multi-label classification rather than the detection, discovery, or explanation of temporal purchase behavior changes. It supports the methodological design of overlapping change-type assignments but does not establish a purchase behavior taxonomy or validate any approach using ERP data. The citation key is taken from the uploaded filename because no separate key was provided.

---

## bibtex-Title: DFG2023GenerativeAIStatement

**Title: `Stellungnahme des Präsidiums der Deutschen Forschungsgemeinschaft (DFG) zum Einfluss generativer Modelle für die Text- und Bilderstellung auf die Wissenschaften und das Förderhandeln der DFG`**

**PDF:** `docs/literature/.literature-source-files/026_DFG2023GenerativeAIStatement.pdf`

**Summary:**
- **Topic:** Responsible use of generative artificial intelligence (AI) in scientific research, academic publications, research funding, and evaluation processes.
- **Goal:** Provide guidance on the use of generative models while safeguarding scientific integrity, good scientific practice, and the quality of research results.
- **Method:** Institutional position statement published by the Deutsche Forschungsgemeinschaft (DFG) in September 2023, rather than an empirical scientific study.
- **Scientific integrity:** Transparency and traceability of research processes and findings are emphasized as fundamental principles of scientific integrity when using generative models.
- **Disclosure requirements:** Researchers should disclose whether generative models were used, which models were employed, for what purpose, and to what extent when making research results publicly available.
- **Responsibility:** Researchers retain full responsibility for the scientific content and formal correctness of their work, regardless of the use of generative models.
- **Authorship and intellectual property:** Only responsible natural persons can be listed as authors of scientific publications. Researchers must ensure that AI usage does not infringe intellectual property rights or result in scientific misconduct, including plagiarism.
- **Conclusion:** The use of generative models in scientific research should not be excluded because of their potential benefits, but requires appropriate framework conditions to safeguard scientific quality and integrity.
- **Relevance classification:** Weakly relevant.
- **Relevance to my research question:** Relevant to documenting the transparent and responsible use of generative AI during the preparation of the bachelor thesis, particularly literature analysis, methodological development, and academic writing, rather than to purchase behavior change detection itself.
- **Important distinction:** The document provides normative guidance on scientific practice, not an empirically validated methodology for Change Point Detection, customer classification, or explainable AI.
- **Update notice:** The supplied PDF explicitly states that the original September 2023 position was revised in December 2025. Since April 16, 2026, AI usage in DFG review processes has been permitted subject to the applicable guidelines, superseding the original statement's prohibition.
- **Citation key:** Taken from the uploaded filename because no separate BibTeX citation key was provided.

---

## bibtex-Title: HeckertFilliben2003NistSematechEDA

**Title: `Exploratory Data Analysis (Chapter 1 of the NIST/SEMATECH e-Handbook of Statistical Methods)`**

**Source:** [https://www.itl.nist.gov/div898/handbook/eda/eda.htm](https://www.itl.nist.gov/div898/handbook/eda/eda.htm)

**Summary:**
- **Topic:** Exploratory Data Analysis (EDA) as a statistical approach for investigating data structures, identifying important variables, detecting anomalies, and assessing underlying statistical assumptions.
- **Goal:** Gain insight into datasets, uncover hidden patterns, identify outliers, and develop appropriate statistical models without prematurely imposing assumptions about the underlying data structure ([What is EDA?](https://www.itl.nist.gov/div898/handbook/eda/section1/eda11.htm), [What are the EDA Goals?](https://www.itl.nist.gov/div898/handbook/eda/section1/eda14.htm)).
- **Method:** Methodological handbook chapter combining graphical exploration, quantitative statistical techniques, assumption testing, and illustrative case studies.
- **Statistical assumptions:** Identifies four fundamental assumptions of measurement processes: randomness, fixed distribution, fixed location, and fixed variation. Violations of these assumptions can indicate model inadequacy ([Underlying Assumptions](https://www.itl.nist.gov/div898/handbook/eda/section2/eda21.htm)).
- **Time-series analysis:** Presents Run Sequence Plots, Autocorrelation Plots, Spectral Plots, and Complex Demodulation Plots as techniques for exploring time-dependent observations.
- **Multivariate analysis:** Identifies Star Plots, Scatter Plot Matrices, Conditioning Plots, Profile Plots, Principal Components, Clustering, and Discrimination/Classification as techniques for investigating underlying multivariate relationships ([Graphical Techniques: By Problem Category](https://www.itl.nist.gov/div898/handbook/eda/section3/eda34.htm), [General Problem Categories](https://www.itl.nist.gov/div898/handbook/eda/section1/eda17.htm)).
- **Quantitative techniques:** Discusses measures of location, variability, skewness, kurtosis, autocorrelation, distributional tests, and statistical outlier detection.
- **Evaluation:** Describes hypothesis testing, significance levels, type I and type II errors, statistical power, confidence intervals, and bootstrap-based uncertainty estimation.
- **Key insight:** Statistical significance must be distinguished from practical significance. Statistically significant differences may have negligible practical importance, while practically meaningful differences may remain statistically insignificant in small samples ([Quantitative Techniques](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35.htm)).
- **Change detection:** Run Sequence Plots enable visual identification of shifts in location, shifts in variation, and outliers. Box Plots support comparisons of location and variability between different groups of observations ([Run-Sequence Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/runseqpl.htm), [Box Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/boxplot.htm)).
- **Diagnostic approach:** The 4-Plot combines a Run Sequence Plot, Lag Plot, Histogram, and Normal Probability Plot to identify distributional deviations, temporal dependencies, changes in location and variation, and anomalous observations ([4-Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/4plot.htm)).
- **Conclusion:** Graphical exploration and confirmatory statistical methods are complementary. Statistical findings should be interpreted in conjunction with domain-specific judgment.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides a statistical foundation for exploratory analysis of customer-level ERP time series, identifying meaningful purchase behavior features, examining temporal changes, comparing reference and observation periods, and distinguishing statistically detectable changes from practically sales-relevant changes.
- **Limitation and important distinction:** The handbook explicitly provides only limited coverage of multivariate analysis. It offers general statistical and exploratory methods rather than a dedicated automatic Change Point Detection framework, purchase behavior taxonomy, or feature-contribution methodology validated on B2B customer data.

---

## bibtex-Title: VanDenBurg2020ChangePointEvaluation

**Title: `An Evaluation of Change Point Detection Algorithms`**

**PDF:** `docs/literature/.literature-source-files/027_VanDenBurg2020ChangePointEvaluation.pdf`

**Summary:**
- **Topic:** Systematic evaluation of unsupervised Change Point Detection (CPD) algorithms on real-world univariate and multivariate time series.
- **Goal:** Establish a realistic benchmark dataset and evaluation framework for comparing existing CPD algorithms against multiple human-generated ground truth annotations, addressing limitations of evaluations based primarily on simulated data.
- **Method:** Comparative benchmark study involving 13 existing detection algorithms and one baseline. Two experimental settings are investigated: the **Default experiment**, using standard hyperparameter configurations, and the **Oracle experiment**, using grid search to identify the best-performing configurations for each time series.
- **Data and unit of analysis:** 37 real-world time series from diverse application domains, comprising 33 univariate and 4 multivariate series with two or four dimensions. Five additional simulated quality control series are used to assess annotation quality. Across all 42 series, the average length is 327.7 observations, ranging from 15 to 991 observations.
- **Features or variables:** Time series are standardized to zero mean and unit variance. Changes in mean, variance, trend and seasonality are introduced to annotators as examples of change points, alongside the distinction between change points and outliers.
- **Detection or classification approach:** Evaluated methods include Binary Segmentation (`binseg`), Pruned Exact Linear Time (`pelt`), Bayesian Online Change Point Detection (`bocpd`), `bocpd` with Model Selection (`bocpdms`), Robust Functional Pruning Optimal Partitioning (`rfpop`), Energy Change Point (`ecp`) and Kernel Change-Point Analysis (`kcpa`). The `zero` baseline assumes that no change points exist.
- **Evaluation:** Eight data scientists and machine learning researchers provide five independent annotations per time series. Detection performance is evaluated using the segmentation covering metric and F1-score, with an allowed temporal error margin of five observations. Statistical comparisons use the Friedman test, Wilcoxon signed-rank test and Holm’s procedure.
- **Key finding:** Human annotators demonstrate substantial agreement, with median one-vs-rest scores of approximately 0.8 for the covering metric and 0.9 for the F1-score. Seasonal patterns and transitions spanning multiple time steps complicate reliable annotation.
- **Key finding:** In the Default experiment, `binseg` achieves the highest average univariate performance (covering: 0.672; F1: 0.698), followed closely by `pelt` (covering: 0.652; F1: 0.674). For multivariate series, `bocpdms` achieves the highest covering score (0.512), while `bocpd` achieves the highest F1-score (0.610). (Table 2, p. 11)
- **Key finding:** In the Oracle experiment, `bocpd` achieves the highest average F1-score for both univariate (0.886) and multivariate (0.941) time series. `rfpop` achieves the highest average univariate covering score (0.784), marginally exceeding `bocpd` (0.783). (Table 2, p. 11)
- **Key finding:** No algorithm statistically significantly outperforms the `zero` baseline in the univariate Default experiment. The authors identify excessive false-positive detections as a potential explanation for the comparatively strong baseline performance.
- **Conclusion:** Simple detection algorithms can compete with more complex approaches. Hyperparameter selection substantially influences detection performance, motivating further research into automated hyperparameter tuning.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides empirical evidence for selecting and comparing CPD algorithms, particularly `pelt` and `bocpd`, for detecting temporal changes in ERP-derived customer profiles. The multi-annotator evaluation framework, synthetic quality control series, temporal error tolerance and no-change baseline are transferable to evaluating customer-level purchase behavior changes when objective ground truth is unavailable.
- **Limitation and important distinction:** Oracle performance is not necessarily representative of practical unsupervised detection because optimal hyperparameters cannot generally be selected against unknown ground truth. The benchmark evaluates change point localization and temporal segmentation rather than detection delay, B2B-specific change typologies or explainable feature contributions.

---

## bibtex-Title: Wang2020TidyTemporalData

**Title: `A new tidy data structure to support exploration and modeling of temporal data`**

**PDF:** `docs/literature/.literature-source-files/028_Wang2020TidyTemporalData.pdf`

**Summary:**
- **Topic:** Structured representation, preprocessing, transformation and exploratory analysis of regular and irregular temporal data involving multiple observational units and heterogeneous variables.
- **Goal:** Develop a unified framework that extends tidy data principles to temporal data and bridges the gap between raw event-based data and model-ready time series.
- **Method:** Introduction of the `tsibble` data structure, implemented in the R package `tsibble`, which extends conventional data frames through three essential components: an explicit temporal **index**, a **key** consisting of one or more identifying variables, and a **time interval**.
- **Data and unit of analysis:** Two real-world case studies demonstrate the framework: 5,548,445 US domestic flights recorded in 2017 and 46,102,229 half-hourly electricity consumption observations from 2,924 Australian household customers in 2013.
- **Temporal aggregation:** The framework supports the transformation of irregular event-based observations into regular time series at different temporal resolutions using `index_by()`, `group_by()` and `summarize()`. Multiple measured variables and observational units can be retained within the same data structure.
- **Data quality and preprocessing:** The authors emphasize checking the uniqueness of key-index combinations and identifying temporal gaps before further analysis. The functions `has_gaps()`, `scan_gaps()`, `count_gaps()` and `fill_gaps()` support the identification and handling of implicitly missing observations. (Figure 3, p. 10)
- **Window-based approach:** The paper distinguishes three window operations: `slide()` for overlapping observation windows, `tile()` for non-overlapping windows and `stretch()` for progressively expanding windows. These operations support arbitrary analytical functions, including moving averages and rolling regression.
- **Evaluation:** The framework is demonstrated through exploratory case studies involving duplicate identification, temporal aggregation, rolling averages, missing-data visualization and seasonal pattern exploration rather than quantitative algorithm benchmarking.
- **Key finding:** In the flight case study, two-month moving averages smooth daily fluctuations in departure delay percentages and reveal different temporal trends across five airports, demonstrating the usefulness of window-based transformations for longitudinal monitoring. (Figure 7, p. 20)
- **Key finding:** Temporal gaps occur in 17.9% of households in the electricity consumption dataset, demonstrating the practical importance of identifying missing observations in customer-level time series before analysis.
- **Conclusion:** Explicit temporal semantics and modular data pipelines facilitate transparent, human-readable and traceable workflows for transforming, visualizing and modeling heterogeneous temporal data.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides a methodological foundation for transforming irregular ERP order transactions into structured customer-level weekly or monthly multivariate profiles. The index-key structure is transferable to customer-period identification, while temporal aggregation, missing-period handling and rolling-window operations support subsequent Change Point Detection and reference-observation window comparisons.
- **Limitation:** The presented implementation does not adequately handle structurally missing observations or user-defined calendars. Direct processing of remote database tables, such as SQLite and MySQL, is identified as future work.
- **Important distinction:** The paper provides temporal data infrastructure and descriptive exploration methods rather than an automatic behavior change detection algorithm. It does not evaluate Change Point Detection, classify purchase behavior changes or provide feature-contribution explanations. Its primary relevance lies in data preparation and reproducible temporal feature engineering.

---

## bibtex-Title: Thomson2023FactualAccuracyDataToText

**Title: `Evaluating factual accuracy in complex data-to-text`**

**PDF:** `docs/literature/.literature-source-files/029_Thomson2023FactualAccuracyDataToText.pdf`

**Summary:**
- **Topic:** Evaluation of factual accuracy in complex data-to-text Natural Language Generation (NLG), focusing on the identification and classification of factual errors in automatically generated and human-authored textual summaries.
- **Goal:** Define factual accuracy in complex data-to-text applications, develop a reliable human annotation protocol, investigate different types of factual errors and assess the effectiveness of automatic evaluation metrics.
- **Method:** Development of a gold-standard annotation protocol in which multiple annotators identify erroneous text spans, assign error categories and provide corrections or explanatory comments. A curator consolidates majority-supported annotations into a Gold Standard Mistake List (GSML).
- **Data and unit of analysis:** 90 automatically generated basketball game summaries from three neural NLG systems and 40 human-authored reference summaries from the RotoWire dataset. The analysis operates at the level of individual factual errors and text tokens.
- **Classification approach:** The authors define six error categories: `NAME` (incorrect named entity), `NUMBER` (incorrect number), `WORD` (incorrect word or phrase), `CONTEXT` (misleading contextual inference), `NOT CHECKABLE` (unverifiable statement) and `OTHER` (remaining errors). The taxonomy is additionally illustrated in other domains and languages.
- **Conceptual distinction:** The authors distinguish between **real-world accuracy**, referring to whether a statement is actually true, and **fidelity to data**, referring to whether a statement can be derived from the available input data. The study prioritizes real-world accuracy.
- **Evaluation:** Each automatically generated summary is independently assessed by three annotators. A subsequent verification process involving four verifiers assesses disputed annotations. Precision and recall are used to evaluate annotation reliability and automatic error detection.
- **Key finding:** Individual annotators achieve recall between 0.817 and 0.873 and precision between 0.916 and 0.979. Combining the annotations of two annotators increases recall to between 0.958 and 0.978. (Tables 5–6, pp. 22–23)
- **Key finding:** The three evaluated neural NLG systems produce an average of 24.33, 18.80 and 16.83 annotated errors per summary, respectively. Human-authored summaries contain an average of 1.58 genuine errors when manually introduced errors and `NOT CHECKABLE` annotations are excluded. (Tables 9–10 and Section 9.2)
- **Key finding:** The best hybrid human–automatic evaluation approach achieves mistake-level recall of 0.841 and precision of 0.879, outperforming the best fully automatic approach, which achieves recall of 0.691 and precision of 0.756. The latter fails to detect `CONTEXT`, `NOT CHECKABLE` and `OTHER` errors. (Tables 13–14, pp. 40–41)
- **Conclusion:** Human annotation enables reliable and detailed factual error identification. Automatic evaluation methods perform reasonably well on numerical and named-entity errors but struggle with semantically complex statements. The authors argue that reference-based metrics such as BLEU measure textual similarity rather than factual correctness.
- **Relevance classification:** Conceptually relevant.
- **Relevance to my research question:** Provides a conceptual foundation for ensuring factual accuracy when communicating detected purchase behavior changes through textual descriptions. The error taxonomy and distinction between factual correctness and fidelity to input data are transferable to evaluating descriptions of ERP-derived feature changes, numerical differences, temporal comparisons and potentially misleading interpretations.
- **Limitation:** The human annotation protocol costs approximately US$30 per 300-word text with three annotators. Furthermore, the base protocol treats all errors as equally severe, while ambiguous statements can permit multiple valid annotations.
- **Important distinction:** The paper investigates the factual accuracy of generated textual descriptions rather than the detection, classification or feature-level explanation of temporal behavior changes. Its relevance is limited to the reliable communication and evaluation of detected changes, not their underlying analytical identification or causal explanation.

---

## bibtex-Title: Hyndman2021ForecastingPrinciplesPractice

**Title: `Forecasting: Principles and Practice (3rd edition)`**

**Source:** [https://otexts.com/fpp3/](https://otexts.com/fpp3/)

**Summary:**
- **Topic:** Fundamental concepts and statistical methods for time series analysis, exploratory data analysis, temporal feature extraction, forecasting and model evaluation.
- **Goal:** Provide a comprehensive and practically applicable introduction to forecasting methods, emphasizing the understanding of temporal patterns and data characteristics before statistical modeling.
- **Method:** Textbook-based presentation of statistical concepts, analytical methods and practical examples using real-world datasets. Implementations use R and the tidy time series ecosystem, particularly `tsibble`, `fable` and `feasts` ([Preface](https://otexts.com/fpp3/preface.html), [Chapter 2: Time series graphics](https://otexts.com/fpp3/graphics.html)).
- **Data and unit of analysis:** Numerous real-world datasets from business, economics, tourism, retail and other domains. The `tsibble` structure supports multiple time series within a single dataset through explicit time indexes and identifying key variables, including weekly and monthly observations ([Chapter 2: Time series graphics](https://otexts.com/fpp3/graphics.html)).
- **Temporal behavior patterns:** The authors distinguish between **trend** (long-term increase or decrease), **seasonality** (fluctuations with fixed and known periodicity) and **cyclic behavior** (fluctuations without fixed frequency). Identifying these patterns is fundamental to understanding temporal behavior ([Chapter 2: Time series graphics](https://otexts.com/fpp3/graphics.html) Section 2.3).
- **Time series decomposition:** Time series can be decomposed into trend-cycle, seasonal and remainder components. STL (Seasonal and Trend decomposition using Loess) provides a flexible decomposition approach with adjustable trend and seasonal windows and an optional robust configuration ([Chapter 3: Time series decomposition](https://otexts.com/fpp3/decomposition.html)).
- **Features or variables:** Time series can be characterized through numerical features, including autocorrelation, trend strength and seasonal strength. Trend and seasonal strength are expressed on a scale from 0 to 1, enabling systematic comparisons across large collections of time series ([Chapter 4: Time series features](https://otexts.com/fpp3/features.html)).
- **Stationarity and transformations:** Trends, changing levels, seasonality and changing variance are indicators of non-stationarity. Differencing can stabilize the mean and reduce trend and seasonality, while logarithmic transformations can help stabilize variance ([Chapter 9: ARIMA models](https://otexts.com/fpp3/arima.html) Section 9.1).
- **Anomaly detection and data quality:** Robust STL decomposition can support outlier identification through analysis of the remainder component. The authors prefer a threshold of three interquartile ranges (IQRs) beyond the lower or upper quartile. They caution against automatically replacing unusual observations because these may contain meaningful information about the underlying process ([Chapter 13: Some practical forecasting issues](https://otexts.com/fpp3/practical.html) Section 13.9).
- **Evaluation:** Time series cross-validation uses a rolling forecasting origin, progressively expanding the training period and evaluating subsequent observations. This preserves temporal ordering and prevents future observations from being used to construct forecasts for earlier periods ([Chapter 5: The forecaster's toolbox](https://otexts.com/fpp3/toolbox.html)).
- **Explainability approach:** Graphical exploration, decomposition and numerical time series features provide descriptive interpretations of temporal patterns. These approaches help characterize observed behavior without constituting causal explanations or local feature-contribution analysis.
- **Relevance classification:** Methodologically relevant.
- **Relevance to my research question:** Provides a theoretical foundation for constructing, analyzing and interpreting ERP-derived customer-level time series. The distinction between trends, seasonality, changing levels and unusual observations is particularly relevant for differentiating meaningful purchase behavior changes from recurring patterns and isolated fluctuations. Temporal feature extraction and chronological evaluation are transferable to customer-profile comparison and change detection.
- **Limitation:** The authors explicitly state that the textbook prioritizes practical applicability rather than comprehensive mathematical treatment. STL does not automatically account for trading-day or calendar variation and directly supports only additive decomposition ([Preface](https://otexts.com/fpp3/preface.html), [Chapter 3: Time series decomposition](https://otexts.com/fpp3/decomposition.html)).
- **Important distinction:** The textbook primarily addresses time series analysis and forecasting rather than automatic detection and classification of B2B purchase behavior changes. Its strongest contribution to the thesis lies in the theoretical foundations of temporal data analysis, feature engineering, seasonality, stationarity and evaluation. This summary focuses on the relevant chapters of the continuously updated online third edition rather than exclusively the original 2021 print version.
