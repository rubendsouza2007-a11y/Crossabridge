#n="123456"
n=int(input("Enter any number with more then two digits:"))
print("the largest digit is:",max(str(n)))
print("the smallest digit is :",min(str(n)))#3421
max_digit = max(str(n))
min_digit = min(str(n))
print("the sum of the largest and smallest digit is :",int(max_digit)+int(min_digit))
print("the difference between the largest and smallest digit is :",int(max_digit)-int(min_digit))