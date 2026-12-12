# Issue #5 - Key Insights

## Insight 1

Fraud is rare: 7,506 of 1,296,675 transactions (0.58%). Accuracy alone would mislead; a model needs recall, precision and PR-AUC, plus class weighting.

![Figure 1](diagrams/01_class_distribution.png)

## Insight 2

Highest-risk categories: shopping_net (1.76%), misc_net (1.45%), grocery_pos (1.41%), against 0.58% overall. These deserve stricter verification.

![Figure 2](diagrams/02_fraud_by_category.png)

## Insight 3

The fraud rate peaks at hour 22 (2.88%). Between 22:00 and 03:59 it is 2.09%, versus 0.12% for the rest of the day. Month to month it ranges from 0.38% to 1.04%.

![Figure 3](diagrams/03_fraud_by_hour.png)

## Insight 4

The median fraudulent amount is $396.50, versus $46.69 for legitimate transactions (estimated from the sample), so amount is a candidate model feature. Outliers above $545.48 (top 1%, 12,987 rows) have a fraud rate of 27.72%.

![Figure 4](diagrams/04_amount_distribution.png)

## Insight 5

Age group 55-64 has the highest fraud rate (0.77%) and 35-44 the lowest (0.43%).

![Figure 5](diagrams/05_fraud_by_age.png)
