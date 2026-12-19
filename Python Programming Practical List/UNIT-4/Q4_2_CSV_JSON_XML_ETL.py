# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML and HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape

records = [
    {"ID": 1, "Name": "Aarav", "Branch": "AI&ML", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Diya", "Branch": "CSE", "Score": 92, "Status": "Pass"},
    {"ID": 3, "Name": "Kabir", "Branch": "AI&ML", "Score": 67, "Status": "Pass"},
    {"ID": 4, "Name": "Meera", "Branch": "ECE", "Score": 74, "Status": "Pass"},
    {"ID": 5, "Name": "Ishaan", "Branch": "CSE", "Score": 55, "Status": "Pass"},
    {"ID": 6, "Name": "Anaya", "Branch": "AI&ML", "Score": 95, "Status": "Pass"},
    {"ID": 7, "Name": "Reyansh", "Branch": "ECE", "Score": 31, "Status": "Fail"},
    {"ID": 8, "Name": "Sara", "Branch": "CSE", "Score": 81, "Status": "Pass"},
    {"ID": 9, "Name": "Vivaan", "Branch": "AI&ML", "Score": 46, "Status": "Pass"},
    {"ID": 10, "Name": "Ira", "Branch": "ECE", "Score": 90, "Status": "Pass"},
]

fieldnames = list(records[0].keys())
with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", newline="", encoding="utf-8") as file:
    loaded = list(csv.DictReader(file))

for row in loaded:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [row["Score"] for row in loaded]
print("Count:", len(scores), "Mean:", round(statistics.mean(scores), 2),
      "Min:", min(scores), "Max:", max(scores))

print("\nBranch-wise statistics:")
for branch in sorted({row["Branch"] for row in loaded}):
    group = [row["Score"] for row in loaded if row["Branch"] == branch]
    print(branch, "| count:", len(group), "| mean:", round(statistics.mean(group), 2),
          "| min:", min(group), "| max:", max(group))

filtered = [row for row in loaded if row["Score"] >= 60]
with open("students.json", "w", encoding="utf-8") as file:
    json.dump(filtered, file, indent=4)

root = ET.Element("Students")
for row in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

headers = "".join(f"<th>{escape(name)}</th>" for name in fieldnames)
body = ""
for row in filtered:
    body += "<tr>" + "".join(f"<td>{escape(str(row[name]))}</td>" for name in fieldnames) + "</tr>"
html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{{font-family:Arial;margin:30px}}table{{border-collapse:collapse}}
th,td{{border:1px solid #777;padding:8px}}th{{background:#dce8f5}}</style></head>
<body><h1>Student Score Report (Score >= 60)</h1><table><tr>{headers}</tr>{body}</table></body></html>"""
with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print("\nExported filtered records:", len(filtered))
print("Created students.csv, students.json, students.xml and students.html")
