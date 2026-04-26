import pandas as pd
data = {
    "Name":['Anuj','Sandhya','Anchal','Jiwanshu','Priyanka','Gaurav',],
    "Age":[24,24,23,25,26,27],
    "Salary":[45000,50000,40000,55000,60000,65000],
    "Performance":[3,4,5,2,1,4]
}
df = pd.DataFrame(data)

#dislay the data frame
print("Sample Dataframe")
print(df)
print("Names (Single column return series)")
name=df['Name']
print(name)

#selecting ultple columns
subset= df[["Name","Salary"]]
print('\nSubset with Name and Salary')
print(subset)