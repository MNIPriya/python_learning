import pandas as pd
calories ={
    "day1":1750,
    "day2":2001,
    "day3":1800,
    "day4":1150,
    "day5":1950,
    "day6":1850,
    "day7":1650,
    "day8":1850,
    "day9":1790,
    "day10":1700,
}
series = pd.Series(calories)
series.loc["day3"] +=500
print(series.loc["day3"])
data ={
    "name":["spongebob","patrick","squidward"],
    "age":[30,35,50]
}
df = pd.DataFrame(data,index =["employee1","employee2","employee3"])
# adding a new column 
df["job"] =["cook","n/a","cashier"]
# add a new row
new_row  = pd.DataFrame([{"name":"sandy","age":28 ,"job":"engineer"}], index = ["employee4"])
#new rows
new_rows  = pd.DataFrame([{"name":"bob","age":32 ,"job":"mechnic"}, 
                         {"name":"jim","age":29 ,"job":"idol"}],index = ["employee5","employee6"] 
                         )

df = pd.concat([df,new_row,new_rows])
print(df)
print(df.loc["employee1"])
print(df.iloc[2])

