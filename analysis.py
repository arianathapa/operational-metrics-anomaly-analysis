# =========================================================
# Operational Metrics Anomaly Analysis
# Author: Ariana Thapa
#
# Purpose:
# Analyze daily business metrics to detect abnormal changes
# that may indicate operational risks.
# =========================================================

# -------------------------
# 1. IMPORT LIBRARIES
# -------------------------
# pandas: data manipulation and analysis
# matplotlib / seaborn: data visualization
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# -------------------------
# 2. LOAD DATA
# -------------------------
# Load structured business metrics data from CSV
df = pd.read_csv("business_metrics.csv")


# -------------------------
# 3. DATA CLEANING & PREPARATION
# -------------------------
# Convert date column to datetime for time-series analysis
df["date"] = pd.to_datetime(df["date"])

# Sort records chronologically
df = df.sort_values(by="date")


# -------------------------
# 4. DAILY METRIC AGGREGATION
# -------------------------
# Aggregate values by date and metric to create daily summaries
daily_metrics = (
    df.groupby(["date", "metric"])["value"]
      .mean()
      .reset_index()
)

# Ensure correct order within each metric for comparison
daily_metrics = daily_metrics.sort_values(by=["metric", "date"])


# -------------------------
# 5. DAY-OVER-DAY CHANGE CALCULATION
# -------------------------
# Retrieve previous day's value for each metric
daily_metrics["previous_value"] = (
    daily_metrics.groupby("metric")["value"].shift(1)
)

# Calculate daily change to measure volatility
daily_metrics["change"] = daily_metrics["value"] - daily_metrics["previous_value"]


# -------------------------
# 6. RULE-BASED ANOMALY DETECTION
# -------------------------
# Define a configurable threshold for abnormal behavior
threshold = 20

# Flag metrics where change exceeds threshold
daily_metrics["anomaly_flag"] = daily_metrics["change"].abs() > threshold

# Isolate anomalous observations
anomalies = daily_metrics[daily_metrics["anomaly_flag"] == True]


# -------------------------
# 7. OUTPUT & VISUALIZATION
# -------------------------
# Display detected anomalies for review
print("Flagged Anomalies:")
print(anomalies)

# Visualize metric trends to support interpretation
plt.figure()
sns.lineplot(data=daily_metrics, x="date", y="value", hue="metric")
plt.title("Daily Business Metrics Trend")
plt.xlabel("Date")
plt.ylabel("Metric Value")
plt.show()