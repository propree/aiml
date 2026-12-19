import matplotlib.pyplot as plt

#this is a basic plot
x=[1,2,3,4,-5]
y=[23,12,-12,23,2]
plt.plot(x,y)
plt.show()


# there are diff types of plot like line plot, bar chart,histogram
values=[10,23,25]
categories=["A","B","C"]
plt.bar(categories,values,color="cyan")
plt.title("its Preetesh's")
plt.show()