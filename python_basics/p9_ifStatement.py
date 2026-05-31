is_male = False
is_tall = True
if is_male or is_tall:
    print("i am a male or tall or both ")
else :
    print("i am female ")
if is_male and is_tall:
    print("i am a male or tall or both ")
else :
    print("i am female ")
#elseif
if is_male and is_tall:
    print("i am a male or tall or both ")
elif not(is_tall):
    print("you are short")
else :
    print("i am female ")
#comarision operator
def max_num(a,b,c):
    if a>=b and a>=c:
        return a 
    elif b>=a and b>=c:
        return b
    else :
        return c
result = max_num(15,100,500)
print(result)