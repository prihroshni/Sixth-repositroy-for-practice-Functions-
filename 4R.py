#i want to print all 5,4,3,2,1 in one call 
#simpel i can use loops, but have to use recuirsion 

# def show(n):
# 	print(n)

# 	show(n-1):
# 	print(n)

# 	show(n-1):
# 	print(n)

# show(n)


# recursion _------------------------ 
# def show(n):
# 	if(n == 0):
# 		return
# 	print(n)
# 	show(n-1)
# 	print("end")

# show(3)


# # recursion  in factorial ------------------------------------- 

# def fact(n):
# 	if(n == 0 or n == 1):
# 		return 1 
# 	else:
# 		return n * fact(n-1)


# print(fact(4)) 


def sum(n):
	if(n == 1):
		return 1
	else:
		return n + sum(n-1)


print(sum(5))













