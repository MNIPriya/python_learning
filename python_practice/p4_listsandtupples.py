#largest number
l = [1,24,15,16,1,1,1,3,3,3,5,5,5,9,9]
print(max(l))
#second largest element
l.sort(reverse=True)
print(l[2])
#remove the duplicate from the list
print(list(set(l))) #without preserving the order
print(list(dict.fromkeys(l)))
#sort method without using sort 
#bubble sort 
def bubble_sort(l):
    n = len(l)
    for i in range(n):
        for j in range(0,n-i-1):
            if l[j]>l[j+1]:
                l[j],l[j+1] = l[j+1],l[i]
    return l
print(bubble_sort([1,12,13,56,23,2,3])) 
#extending a list  
list = [1,12,13,56,23,2,3]
l.extend(list)
print(l)      
#finding the frequency in the list
li = {}
for i in l:
    li[i] = li.get(i,0)+1
print(li)
#reverse a lsit
rev = list[::-1]
print(list)
#other method
list.sort(reverse=True)
print(list)
#find the common element in the list 
arr1 = [1,2,4,7,9]
arr2 =[1,4,3,17]
common =(set(arr1)&set(arr2))
print(common)
