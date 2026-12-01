# EDA Findings

## Opportunity category

| Category | Applications | Engagement rate |
|---|---:|---:|
| Internship | 5,421 | 21.5% |
| Course | 2,037 | 92.3% |
| Event | 545 | 94.1% |
| Competition | 425 | 84.2% |
| Engagement | 130 | 96.9% |
| **Total** | **8,558** | **47.6%** |

Internships accounted for 63.3% of all applications but had the lowest engagement rate. The low internship rate was strongly associated with rejections. 3,569 internship applications were rejected.

![Engagement rate by opportunity category](results/engagement_by_category.png)

## Application-status funnel

| Status | Records | Share |
|---|---:|---:|
| Rejected | 3,569 | 41.7% |
| Team Allocated | 3,276 | 38.3% |
| Started | 767 | 9.0% |
| Dropped Out | 617 | 7.2% |
| Waitlisted | 109 | 1.3% |
| Applied | 105 | 1.2% |
| Withdraw | 86 | 1.0% |
| Rewards Award | 29 | 0.3% |

The largest observed drop-off occurs before Team Allocation, largely because of internship rejections. A second drop-off occurs between allocation and active participation.

![Application status funnel](results/status_funnel.png)

## Application timing

Applications rose sharply from August 2023. January 2024 recorded 2,489 applications and a 31.4% engagement rate.

For records with a known opportunity start date, applicants applying 0–7 days before start had 94–98% engagement. Applicants applying 8–30 days before start had approximately 58% engagement.

This is an observed pattern. It should not be interpreted as proof that late application causes participation.

![Application volume and engagement over time](results/application_trends.png)

## Geography

The United States and India generated the highest application volumes.

| Country | Applications | Engagement rate |
|---|---:|---:|
| United States | 3,976 | 40.0% |
| India | 2,836 | 49.4% |
| Nigeria | 760 | 57.1% |
| Ghana | 275 | 61.8% |
| Pakistan | 219 | 71.2% |
| Bangladesh | 65 | 50.8% |
| Egypt | 50 | 78.0% |
| Ethiopia | 38 | 68.4% |
| Kenya | 38 | 73.7% |
| Rwanda | 28 | 46.4% |

Egypt, Kenya, and Pakistan showed higher observed engagement rates than the United States and India. These results are descriptive. They may be influenced by opportunity mix, selection criteria, applicant volumes, and unobserved factors.

![Top countries by applications](results/top_countries.png)

![Country engagement](results/country_engagement.png)

## Demographics

Applicants aged 23–26 represented 54.8% of records.

| Age group | Records | Share |
|---|---:|---:|
| Under 18 | 272 | 3.2% |
| 18–22 | 1,833 | 21.4% |
| 23–26 | 4,689 | 54.8% |
| 27–30 | 1,090 | 12.7% |
| 31+ | 674 | 7.9% |

The gender distribution was approximately 58.6% male, 41.2% female, and less than 1% other or unspecified.

![Age distribution](results/age_distribution.png)

![Gender distribution](results/gender_distribution.png)

Information Systems and Computer Science were the most common majors. Demographic variables appeared less influential than opportunity category in the team’s later model analysis. This does not establish that demographics have no effect.

## Days to apply

Ninety-nine records had application dates earlier than signup dates. These were flagged as anomalies and excluded from timing-distribution analysis.

![Days to apply distribution](results/days_to_apply_distribution.png)

## Main EDA conclusion

Opportunity category was the clearest differentiator of engagement in the exploratory analysis. Internships combined high application volume with low engagement. Courses, events, and engagement programs showed substantially higher engagement rates.
