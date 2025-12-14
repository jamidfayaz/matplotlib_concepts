import matplotlib.pyplot as plt

data = [10,12,15,20,22,23,25,27,30,32,35,36]

plt.hist(data, color='orange',alpha=0.8)

plt.title("Age Distribution")
plt.xlabel("Age Range")
plt.ylabel("Frequency")

plt.show()



import matplotlib.pyplot as plt

data = [10,12,15,20,22,23,25,27,30,32,35,36]

plt.hist(data, bins=5, color='purple')

plt.title("Age Distribution")
plt.xlabel("Age Range")
plt.ylabel("Frequency")

plt.show()
