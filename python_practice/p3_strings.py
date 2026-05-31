#countvowels 
letter ="madam"
count = 0
for i in letter:
    if i in"aeiou":
        count += 1
print(count)
#reverse a string 
rev = letter[::-1]
print(rev)
#check if string is palindrome 
if letter== rev:
    print("it's is palindrome")
else:
    print("it's not palindrome")
#remove a space from string 
h = "hello world"
print(h.replace(" ",""))
#find the frequency of letter 
freq = {}
for i in h :
    if i in freq:
        freq[i] =+1
    else:
        freq[i] = 1
print(freq)
#conversion to upper case and lower case 
print(h.upper())
print(h.lower())
#cheking 2 strings are anagrams 
a = "listen "
b= "silent"
arr1 = list(a)
arr2 = list(b)
arr1 = arr1.sort()
arr2 = arr2.sort()
if arr1 == arr2:
    print("it's anagram")
else:
    print("it's not anagram")