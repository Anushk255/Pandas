import pandas as pd
data  = {
    "Name":['Ram','Shyam','Himesh'],
    "Age":[23,34,45],
    "city":['Delhi','Mumbai','Bangalore']
}

df=pd.DataFrame(data)
print('Display the info of data set')
print(df.info())