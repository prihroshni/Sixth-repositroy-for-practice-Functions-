#i want to print all 5,4,3,2,1 in one call 
#simpel i can use loops, but have to use recuirsion 

# def show(n):
# 	print(n)

# 	show(n-1):
# 	print(n)

# 	show(n-1):
# 	print(n)

# show(n)


def show(n):
	if(n == 0):
		return
	print(n)
	show(n-1)
	print("end")

show(3)