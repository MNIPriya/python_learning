#print number from 10 to 15 
number = 10 
while number <= 15 :
    print(number)
    number +=  1 
#print cubes from 1 to 5 
num = 1 
while num <= 5:
    print(f"cube is {num**3}")
    num +=1
##print odd number from 1 to 10 
nums = 1
while nums <= 10:
    if nums % 2 != 0:
        print(nums)
    nums += 1
#product from 1 to 5 
product = 1
numbers = 1
while numbers <= 5:
    product *= numbers
    numbers += 1
print(product)
#reverse each word in the sentence 
sentence = input("enter the sentence ")
words = sentence.split()
for word in words:
    i = len(word) - 1
    while i >= 0:
        print(word[i], end="" )
        i -= 1
    print(end = " ")
#count consonant in string 
wording = input("enter a word to check ")
count = 0 
vowels = 'aeiou '
index = 0 
while index  < len(wording):
    if word[index].lower() not in vowels.isalpha():
        count += 1
    index += 1
print(f" number of consonansts is {count}")