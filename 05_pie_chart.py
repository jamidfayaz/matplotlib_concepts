import matplotlib.pyplot as plt

sizes = [40, 35, 15, 10]
labels = ["Apple", "Samsung", "Xiaomi", "Others"]

plt.pie(sizes, labels=labels, autopct="%1.1f%%")   ###this is for formatting

plt.title("Market Share")

plt.show()


#####explode and shadow
sizes = [40, 35, 15, 10]
labels = ["Apple", "Samsung", "Xiaomi", "Others"]
explode=[0,0.4,0,0]
plt.pie(sizes, labels=labels, autopct="%1.1f%%",labeldistance=1.2,pctdistance=0.3,explode=explode,shadow=True,startangle=180)   ###this is for formatting

plt.title("Market Share")

plt.show()



