#while loops
i = 1
while i<=10 :
    print(i)
    i +=1
#for loop 
for i in "hello":
    print(i)
for i in range(10):
     print(i)

#even or odd 
for i in range(11):
    if i%2==0:
        print(f"even {i}")
    else :
        print(f"odd {i}")

#exponent number 
def raise_to_power(base_num,pow_num):
    result = 1
    for index in range(pow_num):
        result = result * base_num
    return result
print(raise_to_power(45,9))
nums = [1,2,3,4,5]

for num in nums:
    if num == 3 :
        print('found')
        continue
    print(num)
