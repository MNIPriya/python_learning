#avoid the short variable use the self explanatory variable 
#bad code
def calc(a,b):
    return a+b 
#good code
def calculate_sum(num1,num2):
    return num1+num2 
#use a constant for the repeated value ,hard code value of constant 
# bad code
def calculate_discount(price):
    return price *0.1
#good code
discount_rate = 0.1
def calculate_discounts(price):
    return price*discount_rate
#avoid the comments,use docstring for giving the summary  
#pythonic guidelines for ai development 
#use list instead of loops 
#bad code
square_num =[]
for i in range(10):
    square_num.append(i**2)
#good code
square_num =[i**2 for i in range(10)]
#use enumerate()instead of counting 
#bad code
data = ['a','b','c']
index = 0
for item in data:
    print((index,item))
    index +=1
#good code,range just fetch the data ,but enumerate function will get the idex as well as the index 
for index,item in enumerate(data):
    print(index,item)
#usage of snake_case for describing the function as well as the variable ,all with the lowercase
#for class name we must use the camelCase 
#space between the operators 
result = 5 * 3 * 2
#consistent indentation
#blank lines between the 2 function or classes 
#use is instead of == 
variable == None
variable is None 
#avoid using the unused module 






    