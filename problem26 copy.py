#WAP if a list contains palindrome of elements 

list = [121, 123, 454]
for i in list:
    s = str(i)
    rev = s[::-1]
    if s == rev:
        print(i, "is palindrome")
    else :
        print(i,"is not plaindrome")