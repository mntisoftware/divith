import matplotlib.pyplot as plt
x=[22,45,67,89,34,45,67,23,56]
plt.hist(x, bins=[0,20,40,60,80,100],color='blue',edgecolor='red',linestyle='-')
plt.title("dataset")
plt.ylabel('frequency')
plt.xlabel('total bill')
plt.show()