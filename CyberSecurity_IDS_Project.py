print("=== CYBER SECURITY IDS (CSV + ML) ===")

import csv
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest

# LOAD DATA
data = []

with open("data.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        data.append([float(row[0])])

# ML MODEL
model = IsolationForest(contamination=0.1, random_state=42)
model.fit(data)
predictions = model.predict(data)

# SPLIT DATA
normal_x, normal_y = [], []
attack_x, attack_y = [], []
attack_count = 0

for i in range(len(data)):
    if predictions[i] == 1:
        normal_x.append(i)
        normal_y.append(data[i][0])
    else:
        attack_x.append(i)
        attack_y.append(data[i][0])
        attack_count += 1

# REPORT
print("\n=== SECURITY REPORT ===")
print("Total Records:", len(data))
print("Normal Traffic:", len(data) - attack_count)
print("Suspicious Activity:", attack_count)

print("\nThreats:")
for i in range(len(data)):
    if predictions[i] == -1:
        print("⚠", data[i][0])

# GRAPH
plt.figure(figsize=(8,5))

plt.plot(range(len(data)), [x[0] for x in data], color="gray", alpha=0.5)

plt.scatter(normal_x, normal_y, color="blue", label="Normal")
plt.scatter(attack_x, attack_y, color="red", label="Attack", s=100)

plt.title("Cyber Security IDS")
plt.xlabel("Index")
plt.ylabel("Value")
plt.legend()
plt.grid(True)

plt.show()