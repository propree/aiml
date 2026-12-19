import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
#loading the titanic dataset
url="https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df=pd.read_csv(url)

#inspect data
print(df.info())
print(df.describe()) 

#now i amd handeling the missing values 
df["Age"]=df["Age"].fillna(df["Age"].median())
df["Embarked"]=df["Embarked"].fillna(df["Embarked"].mode()[0])

#remove the duplicates
df=df.drop_duplicates()

#filter data : Passengers in the first class
first_class=df[df["Pclass"]==1]
print("First class Passengers \n",first_class.head())


#Bar chart : Survival rate by class
survival_by_class = df.groupby("Pclass")["Survived"].mean()
survival_by_class.plot(kind="bar",color="orange")
plt.title("Survival Rete by classs")
plt.ylabel("Survival Rate ")
plt.show()



#Histogram : Age distribution 
sns.histplot(df["Age"],kde=True,bins=20,color="purple")
plt.title("Age Distribution ")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()



#scatter plot age vs fair 

plt.scatter(df["Age"],df["Fare"],alpha=0.5,color="green")
plt.title("Age vs Fare ")
plt.xlabel("Agee")
plt.ylabel("Faree")
plt.show()