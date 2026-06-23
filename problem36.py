# a=[]
# for i in range (1,6):
#     a.append(i*2)
# print(a)
#converting  into list comprehension 
# a = [i*2 for i in range (1,6)]
# print(a)
# a =[i for i in range (1,50) if i %7 == 0]
# print(a)

a=[]
for i in range (2,9):
    if i <5:
        a.append(i)
    else:
       a.append( i*2)
print(a)