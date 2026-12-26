import pandas as pd
import requests

url="https://jsonplaceholder.typicode.com/users"

response=requests.get(url)
print(response.status_code)
data=response.json()
print(data[0])

rows=[]

for user in data:
    rows.append (
    {"id":user["id"],
     "name":user["name"],
     "email":user["email"],
     "username":user["username"],
     "company_name":user["company"]["name"],}
)

df=pd.DataFrame(rows)
print(df.shape)
print(df.head())

df.to_csv("apli_users.cvs",index=False)

