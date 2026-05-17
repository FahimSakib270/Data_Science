# #arithmetric operator
# print(4+4)
# print(2-1)
# print(3*2)
# print(5/2)
# print(5//2)
# print(8%2)
# print(2**4)

# #relational operator 
# print(4>5)
# print(4<5)
# print(4>=3)
# print(4<=3)
# print(3==4)
# print(4!=3)

# #logical operator

# print(1 and 3)
# print(1 or 0)
# print(not 1)

# #bitwise 

# #bitwise and 
# print(2&3)

# #bitwise or 
# print(2|3)

# #bitwise xor
# print(2^3)

# #assignment operator 
# a = 2 
# a += 2 
# print(a)

# # membership operator 
# # in/ not in 

# print("D" in "Dhaka")

# print("d" not in "Dhaka")
# print("D" not in "Dhaka")


# print(1 in [2,3,4,5])


# find the sum of a 3 digit number entered by user 

num = int(input("Enter a 3 digit number "))
# 233%10
a = num%10
num = num//10
# 34%10
b = num%10
num = num//10
# 3%10
c = num%10
print(a+b+c)