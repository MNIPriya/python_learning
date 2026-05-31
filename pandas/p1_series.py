import pandas as pd 
#print (pd.__version__)
data =[100,102,104,200,204]
series = pd.Series(data)
print(series)
#print(series.loc["a"])#location by label this is namedby the indexing value
print(series.iloc[0])#integer location 
print(series[series>=200])