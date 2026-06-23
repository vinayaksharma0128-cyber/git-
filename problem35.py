list =[-1,-2,-3,-4,-5,-7,-8,-9]
#find missing number in the list
sum = 0
a =0
for i in range (min(list),max(list)+1):
    if i not in list :
        print("The missing number is :",i)