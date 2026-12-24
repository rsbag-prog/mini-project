import pandas as pd
import matplotlib.pyplot as plt

studentname = ["Subodh", "Sahil", "Soham", "Ayush"]
percentage = [90, 75, 85, 76]

print("Student name: ", studentname)
print("Student percentage: ", percentage)
plt.figure(figsize=(12, 5))

plt.subplot(2, 2, 1)
plt.pie(percentage, labels=studentname, autopct='%1.1f%%')
plt.title("Student data (Pie Chart)")

plt.subplot(2, 2, 2)
plt.bar(studentname, percentage)
plt.title("Student data (Bar Chart)")
plt.xlabel("student name")
plt.ylabel("student percentage")
plt.show()


