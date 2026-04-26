import pandas as pd

print("Start")

#df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
#df = pd.read_excel("SampleSuperstore (1).xlsx")
df=pd.read_json("sample_Data.json")
print(df)