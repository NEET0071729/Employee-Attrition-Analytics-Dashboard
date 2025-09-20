# employee_attrition_dashboard.py

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, avg
import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Spark Session
spark = SparkSession.builder \
    .appName("Employee Attrition Analytics") \
    .getOrCreate()

# 2. Load Dataset
df = spark.read.csv("employee_attrition.csv", header=True, inferSchema=True)

# 3. Quick Data Cleaning
df = df.na.drop()

# 4. Basic Analytics
# Attrition count
attrition_count = df.groupBy("Attrition").count()

# Attrition by Department
attrition_dept = df.groupBy("Department", "Attrition").count()

# Attrition by Gender
attrition_gender = df.groupBy("Gender", "Attrition").count()

# 5. Convert to Pandas for Visualization
attrition_count_pd = attrition_count.toPandas()
attrition_dept_pd = attrition_dept.toPandas()
attrition_gender_pd = attrition_gender.toPandas()

# 6. Streamlit Dashboard
st.set_page_config(page_title="Employee Attrition Dashboard", layout="wide")

st.title("📊 Employee Attrition Analytics Dashboard")

# Overall Attrition
fig1 = px.bar(attrition_count_pd, x="Attrition", y="count", color="Attrition",
              title="Overall Attrition")
st.plotly_chart(fig1, use_container_width=True)

# Attrition by Department
fig2 = px.bar(attrition_dept_pd, x="Department", y="count", color="Attrition",
              barmode="group", title="Attrition by Department")
st.plotly_chart(fig2, use_container_width=True)

# Attrition by Gender
fig3 = px.bar(attrition_gender_pd, x="Gender", y="count", color="Attrition",
              barmode="group", title="Attrition by Gender")
st.plotly_chart(fig3, use_container_width=True)

# Additional Insights
st.subheader("🔎 Key Insights")
st.write("- High attrition in certain departments may signal workplace issues.")
st.write("- Gender imbalance in attrition rates may indicate HR challenges.")
st.write("- Salary/age-based attrition trends can guide retention policies.")

# Stop Spark
spark.stop()