# result =[]
# for x in [10,5,2]:
#     for y in[2,3,4]:
#         result.append(x**y)
# print(result)

result =[ x**y for x in [10,5,2] for y in [2,3,4]]
print(result) 
