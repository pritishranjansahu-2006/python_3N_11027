# Name: <Your Name> | Roll No: <Your Roll No> | Unit 4 | Q4.1
# Multi-File Log Analyzer & Report Generator
from datetime import datetime
from collections import Counter

# 1. Generate sample log file (write mode)
lines = [
    "2026-01-01 10:00:01 INFO Server started successfully",
    "2026-01-01 10:00:05 INFO User login successful",
    "2026-01-01 10:01:10 WARNING Disk usage is high",
    "2026-01-01 10:02:15 ERROR Database connection failed",
    "2026-01-01 10:03:20 INFO Request processed",
    "2026-01-01 10:04:25 INFO User logout successful",
    "2026-01-01 10:05:30 WARNING Memory usage is high",
    "2026-01-01 10:06:35 ERROR Failed to load configuration file",
    "2026-01-01 10:07:40 INFO Cache cleared",
    "2026-01-01 10:08:45 INFO Request processed",
    "2026-01-01 10:09:50 WARNING Slow response from server",
    "2026-01-01 10:10:55 ERROR Database connection failed",
    "2026-01-01 10:12:00 INFO Backup started",
    "2026-01-01 10:13:05 INFO Backup completed successfully",
    "2026-01-01 10:14:10 INFO User login successful",
    "2026-01-01 10:15:15 WARNING Disk usage is high",
    "2026-01-01 10:16:20 INFO Request processed",
    "2026-01-01 10:17:25 ERROR Timeout while calling API",
    "2026-01-01 10:18:30 INFO User logout successful",
    "2026-01-01 10:19:35 INFO Server shutdown initiated",
    "2026-01-01 10:20:40 INFO Server stopped",
]
with open("server.log", "w") as f:
    f.write("\n".join(lines) + "\n")

# 2. Read and analyse (read mode)
total_lines = total_words = total_chars = 0
levels = Counter()
word_counter = Counter()
with open("server.log", "r") as f:
    for line in f:
        total_lines += 1
        total_chars += len(line)
        words = line.split()
        total_words += len(words)
        if len(words) > 2:
            levels[words[2]] += 1
            word_counter.update(w.lower() for w in words[3:])

top5 = word_counter.most_common(5)

# 3. Write report
with open("report.txt", "w") as f:
    f.write("LOG ANALYSIS REPORT\n" + "=" * 30 + "\n")
    f.write(f"Total lines     : {total_lines}\n")
    f.write(f"Total words     : {total_words}\n")
    f.write(f"Total characters: {total_chars}\n\n")
    for lvl in ("INFO", "WARNING", "ERROR"):
        f.write(f"{lvl:<8}: {levels[lvl]}\n")
    f.write("\nTop 5 frequent words:\n")
    for w, c in top5:
        f.write(f"  {w:<12}{c}\n")

# 4. Append audit entry (append mode)
with open("audit.txt", "a") as f:
    f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

with open("report.txt") as f:
    print(f.read())
print("Files created: server.log, report.txt, audit.txt")
