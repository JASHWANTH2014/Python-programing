import matplotlib.pyplot as plt

departments = ["IT", "Finance", "HR"]
Slaries=[6000, 70000, 5000]

plt.bar(departments,Slaries, color=["black", "red", "pink"], width=0.5
plt.title ("Average salaries by department")
plt.xlabel("Department")
plt.ylabel("Average salary")

plt.show()

plt.barh(departments, salaries, color = "purple")
plt.xlabel("Department")
plt.ylabel("Average salary")

plt.show()