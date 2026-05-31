message = """hello world
cartoon """
print(message)
#characters in the string 
print(len(message))
#accessing through index
print(message[0:6])
print(message[:6])
print(message[6:])
print(message.lower())
print(message.upper())
#count
print(message.count("o"))
#find
print(message.find("world"))
dud = message.replace("world","universe")
print(dud)
greeting = "hello"
name = "priya"
message = greeting + ", "+ name
#f string 
new_message = f"{greeting} , {name} welcome!"
print(message)
print(new_message)
print(dir(name))
#slicing 
my_lists =[0,1,2,2,3,4,5,6,-7]
print(my_lists[5])
print(my_lists[-5])
#[start:end:step//skips the value]
print(my_lists[0:4])
print(my_lists[0:-5:2])
print(my_lists[0::2])
#reverse the string 
[::-1]