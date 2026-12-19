import pandas as pd
data={
    "class": ["A","B","A","B","C","C"],
    "Score":[85,83,85,89,87,98],
    "Age":[15,34,31,21,23,24],
}
df=pd.DataFrame(data)
print("original Dataset \n",df);
grouped=df.groupby("class").mean()
print(grouped) 