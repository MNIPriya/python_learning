import requests  
r = requests.get('https://httpbin.org/basic-auth/priya/testing', auth = ('priya','testing'),timeout= 3)
print(r.text)