7 _____________________________ WAP recursive funcation to print all elements in list 



#----------------------------- third method 
#adding index here 

# def print_list(list , idx= 0):
# 	if idx == len(list):
# 		return
# 	print(list[idx])
# 	print_list(list, idx + 1)

# a = [1,23,555,222,876,2345,333,666]

# print_list(a)


#----------------------------- second method 

# def print_list(list , idx):
# 	if(idx == len(list)):
# 		return
# 	print(list[idx])
# 	print_list(list, idx+1)

# print(print_list((1,2,3,4,5,21,44) , 0))




#_____________________________first method 

# list = [2,555,777,222,999,333,7777,222]

# def write(a):
# 	print(a)

# (write(list))



#---------------6 WAP sum of first N NATURAL numbers


#----------------------------- second method 

# def calc_sum(n):
# 	if(n == 0):
# 		return 0
# 	return calc_sum(n-1) + n 

# print(calc_sum(3))



#_____________________________first method 

# def sum(n):
# 	if(n == 1):
# 		return 1
# 	else:
# 		return n + sum(n-1)


# print(sum(6))



# last ---------------------------------



#5 _____________________--- WAP to return its number type 

# input = int(input("write a number" , ))
# x = input

# def calc_type(number):
# 	if number % 2 == 0:
# 		return "even"
# 	else:
# 		return "oddd"
    

# print(calc_type(x))






#4 _________________________________________________________ WAP to convert USDT TO PKR


# def calc_con(x):
# 	n = (x*277.83)
# 	print(x , "dollar in pkr will be = " , n)

# calc_con(3)

#output = 3 dollar in pkr will be =  833.49 


#3 _________________________________________________________ WAP to find factorial of N 



# def calc_fact(n):
# 	fact = 1
# 	for i in range(1 , n+1):
# 	    fact *= i
# 	print(fact)

# calc_fact(3)




# 2 ________________________________________wap to print elements of list in single line   


# list = [1, 3,4,5,77,88,44,44]
# roshni = ["rss" , "sasas"]

# def calc_sum(list):
# 	print(list)


# calc_sum(list)
# calc_sum(roshni)

# #________will be print in different lines 
# print(list[0] , end = "\n")
# print(list[0] , end = " \n")


# #________will be print in same lines 
# print(list[0] , end = " ")
# print(list[0], end = " ")








# 1 ________________________________________wap to print length of list 

# list = ["1","2","3","4","5","6"]
# name = ["ss", "sss", "ssssssssss" , "ssssssss"]

# def calc_len(list):
# 	print(len(list))

# calc_len(list)
# calc_len(name)