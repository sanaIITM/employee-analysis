# employee_analysis.py
# Author: 24f1000823@ds.study.iitm.ac.in

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Step 1: Load employee data
# Replace this with your real dataset filename
df = pd.read_csv("employees.csv")

# Step 2: Calculate HR department frequency
hr_count = (df["Department"] == "HR").sum()
print("Number of employees in HR:", hr_count)

# Step 3: Create histogram of departments
plt.figure(figsize=(8, 6))
sns.countplot(x="Department", data=df, palette="Set2")
plt.title("Department Distribution")
plt.xlabel("Department")
plt.ylabel("Frequency")

# Step 4: Save figure as HTML
import base64
from io import BytesIO

buf = BytesIO()
plt.savefig(buf, format="png", bbox_inches="tight")
buf.seek(0)
img_base64 = base64.b64encode(buf.read()).decode("utf-8")

html_content = f"""
<html>
<head><title>Employee Department Analysis</title></head>
<body>
<h1>Employee Department Analysis</h1>
<p><b>Number of employees in HR:</b> {hr_count}</p>
<img src="data:image/png;base64,{img_base64}" />
<p>Email for verification: 24f1000823@ds.study.iitm.ac.in</p>
</body>
</html>
"""

with open("employee_analysis.html", "w") as f:
    f.write(html_content)

