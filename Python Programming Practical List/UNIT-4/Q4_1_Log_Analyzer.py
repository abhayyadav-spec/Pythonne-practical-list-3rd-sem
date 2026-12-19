# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login successful",
    "2026-12-01 09:10:00 WARNING Disk usage is high",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Request processed",
    "2026-12-01 09:25:00 INFO User logout successful",
    "2026-12-01 09:30:00 WARNING Memory usage is high",
    "2026-12-01 09:35:00 ERROR File not found",
    "2026-12-01 09:40:00 INFO Backup completed",
    "2026-12-01 09:45:00 INFO Request processed",
    "2026-12-01 09:50:00 WARNING Slow response detected",
    "2026-12-01 09:55:00 ERROR Network timeout",
    "2026-12-01 10:00:00 INFO Server health check passed",
    "2026-12-01 10:05:00 INFO User login successful",
    "2026-12-01 10:10:00 ERROR Authentication failed",
    "2026-12-01 10:15:00 INFO Cache cleared",
    "2026-12-01 10:20:00 WARNING CPU usage is high",
    "2026-12-01 10:25:00 INFO Report generated",
    "2026-12-01 10:30:00 ERROR Service unavailable",
    "2026-12-01 10:35:00 INFO Server stopped",
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = Counter()
word_counts = Counter()
for line in lines:
    match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
    if match:
        severity[match.group(1)] += 1
    words = re.findall(r"[A-Za-z]+", line.lower())
    word_counts.update(words)

total_words = sum(word_counts.values())
total_characters = sum(len(line) for line in lines)
report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_characters}",
    f"INFO: {severity['INFO']}",
    f"WARNING: {severity['WARNING']}",
    f"ERROR: {severity['ERROR']}",
    "Top 5 frequent words:",
]
report.extend(f"{word}: {count}" for word, count in word_counts.most_common(5))

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Report generated at {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print("\nCreated: server.log, report.txt, audit.txt")
