import requests

r = requests.get('https://www.geeksforgeeks.org/software-testing/what-is-an-api/')
c = requests.get('https://media.geeksforgeeks.org/wp-content/uploads/20251215114155566486/frame_3258.webp')

print(r)#it gets the response from the webpage 
print(dir(r))#it tells whatever dir present in the web page 
print(r.text)#prints the whole html of the page
print(c.content)#it prints bits in the context
#this helps to get the image to be downloaded in python directory 
with open('request.png','wb') as f:
    f.write(c.content)
#checking the status
print(r.status_code)
#to check the error
print(r.ok)
#to check the headers
print(r.headers)
#to allow to test different quires
payload ={'username':'priya','password':'testing'}
g = requests.post('https://httpbin.org/post',data=payload)
print(g.text)#this gives the text
print(g.url)
print(g.json())
g_dict = g.json()
print(g_dict['form'])    