import matplotlib.pyplot as plt

categories = ["math", "science", "English", "History", "Geography"]
scores = [88, 92, 80, 75, 85]

plt.bar(categories,scores, color = "orange")
plt.xlabel("subjects")
plt.ylabel("scores")
plt.title("Exam scores by subjects")

plt.show()
plt.show()