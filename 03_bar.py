import matplotlib.pyplot as plt
import numpy as np

# subjects = ["Math", "Science", "English"]
# marks = [80, 70, 90]

# plt.bar(subjects, marks)

# plt.title("Vertical Bar Chart")
# plt.xlabel("subjects")
# plt.ylabel("marks")
# plt.show()


# ###for horizontal bar graph
# import matplotlib.pyplot as plt

# subjects = ["Math", "Science", "English"]
# marks = [80, 70, 90]

# plt.barh(subjects, marks)

# plt.title("Horizontal Bar Chart")
# plt.show()




# # ###for adding no. on the top of the bars
subjects = ["Math", "Science", "English"]
marks = [80, 70, 90]

plt.bar(subjects, marks,width=0.8,alpha=0.4)
for i in range(len(subjects)):
    plt.text(i,marks[i],marks[i],ha="center")

plt.title("Vertical Bar Chart")
plt.xlabel("subjects")
plt.ylabel("marks")
plt.grid(axis="y")
plt.show()



# ####for vertically alliginig the marks text
# subjects = ["Math", "Science", "English"]
# marks = [80, 70, 90]

# plt.barh(subjects, marks,height=0.5)   #alpha transprancy
# for i in range(len(marks)):
#     plt.text(marks[i],i,marks[i],va="center")

# plt.title("horizontal")
# plt.xlabel("subjects")
# plt.ylabel("marks")
# plt.grid(axis="y")
# plt.show()


#####advanced bar 
# products = ["Apple", "Banana", "Mango", "Orange"]
# sales_2024 = [50, 80, 40, 70]
# sales_2025 = [60, 90, 55, 85]

# x = np.arange(len(products))

# plt.bar(x - 0.2, sales_2024, width=0.4, label="2024")
# plt.bar(x + 0.2, sales_2025, width=0.4, label="2025")

# plt.xticks(x, products)
# plt.xlabel("Products")
# plt.ylabel("Sales")
# plt.title("Sales Comparison")
# plt.legend()
# plt.show()


# #some extra fns
# plt.grid(true)
# plt.grid(axis="y")
# plt.xticks(rotation="45")