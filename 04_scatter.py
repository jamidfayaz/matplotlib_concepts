import matplotlib.pyplot as plt


# x = [1, 2, 3, 4, 5]
# y = [5, 15, 10, 20, 18]

# plt.scatter(x, y, color='red')    ####we can also add marker="any symbol" size =any no

# plt.title("Scatter Plot Example")
# plt.xlabel("X values")
# plt.ylabel("Y values")

# plt.show()





# ###program 2

# x = [5,7,8,7,2,17,2,9]
# y = [99,86,87,88,100,86,103,87]

# plt.scatter(x, y, color="red",s=150, alpha=0.5)
# plt.grid(True)
# plt.title("Scatter Plot")
# plt.show()


# ###program 3
# x = [5,7,8,7,2,17,2,9]
# y = [99,86,87,88,100,86,103,87]

# plt.scatter(x, y, color="red",s=150, alpha=0.5)
# for i in range(len(x)):
#     plt.text(x[i],y[i],y[i],ha="center")
# plt.grid(True)
# plt.title("Scatter Plot")
# plt.show()


# ##now we have multiscatter graphs

# x = [5,7,8,7,9]
# y = [9,10,11,11,12]
# x1 = [5,7,8,7,2]
# y1 = [8,9,10,12,11]

# plt.scatter(x,y,label="class a")
# plt.scatter(x1,y1,label="class b")

# plt.title("study")
# plt.xlabel("hrs")
# plt.ylabel("sthr")
# plt.legend()
# plt.grid(True)
# plt.show()






###to show color using third variable
x = [1,2,3,4,5]
y = [5,15,10,20,18]
colors = [10,20,30,40,50]  # Third variable

plt.scatter(x, y, c=colors, cmap='viridis', s=200)

plt.colorbar()  # Shows scale of colors
plt.title("Color-coded Scatter Plot")

plt.show()



import matplotlib.pyplot as plt

x = [1,2,3,4]
y = [10,20,15,30]

plt.scatter(x, y, s=150)

plt.annotate("Peak", xy=(4,30), xytext=(3,32),
             arrowprops=dict(arrowstyle="->"))

plt.title("Annotated Scatter Plot")
plt.show()
