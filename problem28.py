#WAP to find max element in a list 
list =[7,45,92,93]
# print(max(list))
maximum = list[0]
for i in list:
    if i > maximum:
        maximum = i
        print(maximum)