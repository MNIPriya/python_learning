# with 3 variable
def swapping(a,b):
    temp = a
    a = b 
    b = temp 
    print(a,b)
swapping(10,12)
# without 3rd variable  
def swap(a,b):
    a = a+b
    b = a-b
    a = a -b 
    print(a,b)
swap(10,12)