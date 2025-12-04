import pandas as pd
data={
    "calories": [420,380,390],
    "duration":[50,40,45]
}
s=pd.DataFrame(data,index=['day1','day2','day3'])
print(s.loc['day1':'day2'])
print(s)
