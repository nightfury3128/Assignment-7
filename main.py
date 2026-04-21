#TRACK NUMBER OF MEALS EACH PHILSOPHER ATE
import re
import csv

input_file = "std_rh.txt"
output_file = "std_rh.csv"

pattern = r"PHILOSOPHER (\d+) GOT TO EAT (\d+) TIMES"

data = []

with open(input_file, "r") as f:
    for line in f:
        match = re.search(pattern, line)
        if match:
            philosopher = int(match.group(1))
            meals = int(match.group(2))
            data.append((philosopher, meals))

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Philosopher", "Meals"])
    writer.writerows(data)

print(f"CSV file created: {output_file}")