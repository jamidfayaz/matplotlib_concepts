import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 40]

plt.plot(
    x, y,
    color="red",
    linewidth=3,
    linestyle="--",
    marker="o",
    markersize=10,
    markerfacecolor="yellow"
)

plt.title("Customized Line Plot")
plt.xlabel("jamid")
plt.ylabel("aqib")
plt.show()



####legend for labeling each line
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]

y1 = [10, 20, 25, 30, 40]   # Line 1 values
y2 = [5, 15, 20, 22, 35]    # Line 2 values

plt.plot(x, y1, label="Sales 2023", color='blue')
plt.plot(x, y2, label="Sales 2024", color='green')

plt.title("Sales Comparison")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.legend()  # Shows the labels for both lines

plt.show()
