L= [4,5,1,2,9,2,0,3,9]
print("Original list is", L)

count=0
#variable to sum of
#the list
for i in L:
    count += i

#divide the total elements by
#number of elements
avg= count/len(L)

print("sum= ",count)
print("average= ",avg)

#Sorting the elements of the list
L.sort()

#printing the first element
print("Smallest element is:", L[0])

#printing the last element
print("Largest element is:", L[-1])
