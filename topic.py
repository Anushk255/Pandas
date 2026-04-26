import pandas as pd

data = {
    "Name":['Anuj','Sandhya','Anchal','Jiwanshu','Priyanka','Gaurav',],
    "Age":[24,24,23,25,26,27],
    "Salary":[45000,50000,40000,55000,60000,65000],
    "Performance":[3,4,5,2,1,4]
}
df=pd.DataFrame(data)
print(df)
print(f'Shape: {df.shape}')
print(f'Column Names: {df.columns}')