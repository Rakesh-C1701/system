
System Debugging Utilities - Example code
----------------------------------------
Files:
- parse_crash_logs.py : Parse Android-style logs (sample_crash.log) to extract crash signatures and counts.
- visualize.py        : Plot counts of recurring crash signatures (visualize.png).
- sample_crash.log    : Example file with multiple crashes.

Quick start:
$ python3 parse_crash_logs.py sample_crash.log  # writes crashes.csv and signatures.txt
$ python3 visualize.py crashes.csv              # writes visualize.png
