# employee_analysis.py
# Author: 24f1000823@ds.study.iitm.ac.in

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import base64
from io import BytesIO

# -------------------
# Step 1: Create sample dataset (employees.csv)
# -------------------
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Helen", "Ian", "Jane"],
    "Department": ["HR", "Finance", "HR", "IT", "Marketing", "Finance", "IT", "HR", "Marketing", "IT"]
}

df = pd.DataFrame(data)
df.to_csv("employees.csv", index=False)

# -------------------
# Step 2: Load data
# -------------------
df = pd.read_csv("employees.csv")

# -------------------
# Step 3: HR count
# -------------------
hr_count = (df["Department"] == "HR").sum()
print("Number of employees in HR:", hr_count)

# -------------------
# Step 4: Histogram
# -------------------
plt.figure(figsize=(8, 6))
sns.countplot(x="Department", data=df, palette="Set2")
plt.title("Department Distribution")
plt.xlabel("Department")
plt.ylabel("Frequency")

# Save plot to memory
buf = BytesIO()
plt.savefig(buf, format="png", bbox_inches="tight")
buf.seek(0)
img_base64 = base64.b64encode(buf.read()).decode("utf-8")

# -------------------
# Step 5: Save HTML with code + results
# -------------------
with open(__file__, "r") as f:
    code_str = f.read()

html_content = f"""
<html>
<head><title>Employee Department Analysis</title></head>
<body>
<h1>Employee Department Analysis</h1>

<h2>Python Code</h2>
<pre style="background:#f4f4f4;padding:10px;border:1px solid #ddd;">{code_str}</pre>

<h2>Results</h2>
<p><b>Number of employees in HR:</b> {hr_count}</p>
<img src="data:image/png;base64,{img_base64}" />

<p>Email for verification: 24f1000823@ds.study.iitm.ac.in</p>
</body>
</html>
"""

with open("employee_analysis.html", "w") as f:
    f.write(html_content)
