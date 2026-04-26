import pandas as pd
data  = {
    "Name":['Ram','Shyam','Himesh'],
    "Age":[23,34,45],
    "city":['Delhi','Mumbai','Bangalore']
}

df=pd.DataFrame(data)
print(df)

#df.to_excel("output.xlsx",index=False)
#df.to_json("output.json",index=False)
df.to_excel("output.excel",index=False)