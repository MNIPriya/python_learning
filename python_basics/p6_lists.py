fruits = ["apple","strawberry", "peach"]
fruit = ["mango", "rasberry","blueberry"]
print(fruits)
print(len(fruits))
print(fruits[2])
print(fruits[-2])#it will traverse from back 
print(fruits[1:])#it will grab all the values after 1 index
print(fruits[1:2])# it will range the value 
#modify the list 
fruits.extend(fruit)
print(fruits)
fruits.append("banana")
fruits.insert(1,"grapes")
print(fruits)
#fruits.clear() #this clear all the list          
fruits.pop()
#fruits.count()
fruits.sort()
print(fruits)
fruit.reverse()
print(fruit)
     