![Anthony Nartey — Analytics Engineering · Data pipelines, models and dashboards](assets/skyline.png)

I build data pipelines and test the numbers behind business decisions. My favourite question is **“What happens if we run it twice?”**

[Email me](mailto:anthonynartey481@icloud.com) · [Featured projects](#featured-projects) · [More dashboards](#more-dashboards) · [Tools I use](#tools-i-use)

## Featured projects

### [Hailshift](https://github.com/RASKOLNIKOV10884498/Hailshift) · New York yellow taxi shift planning

**Would one shift schedule work across New York?** Across **11,141,317 yellow taxi pickups** in the first quarter of 2025, the busiest hour began at **4 pm in Queens** and **6 pm in Manhattan**. In March alone, 7 pm edged ahead of 4 pm in Queens by just 47 pickups across 31 days. I built Hailshift so operators can compare those patterns and test how many taxis different shifts might require.

I used Airflow, Databricks and dbt to process the trip records. Replaying all three monthly files added **zero rows** and left the Delta table version unchanged.

[Open Hailshift ↗](https://raskolnikov10884498.github.io/Hailshift/) · [Explore the map](https://raskolnikov10884498.github.io/Hailshift/#map) · [Test a fleet scenario](https://raskolnikov10884498.github.io/Hailshift/#lab) · [Replay experiment](https://github.com/RASKOLNIKOV10884498/Hailshift/blob/main/GUIDE.md#experiments-on-real-data) · [Airflow DAGs](https://github.com/RASKOLNIKOV10884498/Hailshift/tree/main/dags)

### [Home Credit](https://github.com/RASKOLNIKOV10884498/home-credit-analytics) · Credit risk and review capacity

**What can a team catch if it reviews one application in ten?** I tested a credit risk model using five-fold validation. The review queue captured **6,600 of 19,860** historical cases of repayment difficulty **(33.2%)**. It also included 17,994 applications without recorded difficulty, a workload the team would need to plan for.

[Adjust review capacity ↗](https://raskolnikov10884498.github.io/home-credit-analytics/) · [Model validation](https://github.com/RASKOLNIKOV10884498/home-credit-analytics/blob/main/modelling/README.md) · [Engineering guide](https://github.com/RASKOLNIKOV10884498/home-credit-analytics/blob/main/ENGINEERING.md)

### [ProductPulse](https://github.com/RASKOLNIKOV10884498/ProductPulse) · E-commerce returns

**Which category should the returns team investigate first?** I’d start with **Tops & Tees**. In TheLook’s simulated 2025 data, the category had **267 returns** and a **31.9%** return share, compared with **28.3%** across the store. I modelled orders, items and browsing events separately in dbt to keep the counts consistent.

[Compare product categories ↗](https://raskolnikov10884498.github.io/ProductPulse/) · [dbt models](https://github.com/RASKOLNIKOV10884498/ProductPulse/tree/main/dbt_productpulse/models) · [Metric definitions](https://github.com/RASKOLNIKOV10884498/ProductPulse/blob/main/GUIDE.md#data-and-metric-definitions)

### [LedgerGuard](https://github.com/RASKOLNIKOV10884498/ledgerguard)

**What happens when a payment is retried?** I built a double-entry ledger with transaction reversals and checks that protect against duplicate processing.

Python · PostgreSQL · Double-entry accounting

## More dashboards

| Project and source | Explore the findings |
| --- | --- |
| [Device Financing](https://github.com/RASKOLNIKOV10884498/device-financing-portfolio-analytics) | [Simulate a collections review ↗](https://raskolnikov10884498.github.io/device-financing-portfolio-analytics/dashboard/) · In the synthetic portfolio, **22 of 75** overdue orders account for **50.99%** of scheduled overdue value. |
| [Urban Mobility](https://github.com/RASKOLNIKOV10884498/urban-mobility-analytics) | [Explore NYC pickup areas ↗](https://raskolnikov10884498.github.io/urban-mobility-analytics/) · Four weather variables explained **9.6%** of daily variation in green taxi trips in 2021. |
| [Vision Bank](https://github.com/RASKOLNIKOV10884498/vision-bank-dashboard) | [Adjust the debt-to-income threshold ↗](https://raskolnikov10884498.github.io/vision-bank-dashboard/) · Of **15 fictional loans** above 50% debt-to-income, **7** also carry the High Risk label. |
| [Freight Operations](https://github.com/RASKOLNIKOV10884498/logistics-dashboard) | [Compare carriers and routes ↗](https://raskolnikov10884498.github.io/logistics-dashboard/) · In a sample of **2,000 shipments**, DHL had the highest delayed share at **13.88%** against **9.95%** across all carriers. |

## Tools I use

- **Pipelines and storage** · Python, Airflow, Databricks, BigQuery, PostgreSQL
- **Modelling and validation** · SQL, dbt, DuckDB, scikit-learn, GitHub Actions
- **Reporting** · Power BI, Streamlit, ECharts

For analytics engineering opportunities or questions about a project, [email me](mailto:anthonynartey481@icloud.com).
