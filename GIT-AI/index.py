#this is comment
#Artmatic operations

#Addition
# a = 10
# b =12
# c = a+b
# print(c)


#subtrction
# a = 13
# b = 3
# print(a-b)


#Multiplication
# a = 12
# b=2
# print(a*b)


#Divide
# a = 10
# b = 2
# print(a/b)

#Modulus 
# a = 10
# b = 2
# print(a%b)

#exponent
# a = 5
# print(a**2)


# a = 5
# print(a*a*a)


#floor divison
# a = 7
# b=2
# print(a//b)



#Artmatic  operation
# a = 10
# b = 12
# c = a+b
# print(c)


# a = 12
# b = 2
# print(a-b)



# a = 2
# b =3
# print(a*b)


# a = 10
# b =2
# print(a/b)


#exponent
# a = 5
# print(a**2)


# a = 5
# print(a*a*a)


#modulus
# a = 10
# b =2
# print(a%b)



# #floor division
# a=7
# b =2
# print(a//b)


#Relational

# a = 10
# b =10
# print(a==b)


# a = 12
# b = 10
# print(a!=b)

# a = 10
# b = 10
# print(a!=b)




# a = 12
# b=10
# print(a>b)

# a = 19
# b = 20
# print(a<b)



# a = 18
# print(a>=18)


# a = 15
# print(a<=15)




#Assignmet operator


# a = 10
# # a = a+5
# a+=5
# print(a)


# a = 10
# # a = a-3
# a-=3
# print(a)



#Data-Type is a process which tells us which type of data a particulat variable holds
#int -- it stores mumerical value
#string -- it holds textual value it's denoted by quotes
#float --- it holds decimal values
#bool --- it holds true /false



# a = 10
# print(type(a))


# name = 'wasiq'
# print(type(name))


# c = 10.90
# print(type(c))



# d = True
# print(type(d))




# a = "10"
# print(type(a))



# xty = input('Enter your name:-')
# print(xty)


# a = '10'

# a = 'wasiq'
# print(a)

# b ='Hanan'
# print(b)


# #list stores multiple item/values into a single variable,it's ordered,it's indexed, it allow duplicate vale, it's mutable(changeble)
# #index is an numerical location of an item/value in a particulat list, index start from 0
# lt=['wasiq',21,'hanan','Hamiz',True,'apple','wasiq']
# lt[1]='ok' #it updates existing value
# lt.append
# ('Ibrahim') #it adds by value
# lt.insert(5,'Imaad') #it add new value at a particulat place and shift the existing value
# lt.remove('wasiq') #it removes by value
# lt.pop(3) #it removes by index
# print(lt)




#Tuple stores multiple item in single variale,it's ordered,it's indexed,it allow duplicate value, it's im mutable(Un-changeble)
# tp = ('wasiq','hello',12,78,True,'Khan','wasiq')
# tp[0]='Rizwan'
# print(tp)



# #set stores multiple item in single variable, it's not odered, its not indexed, it doesnt allow duplicate value 
# st ={'wasiq','Gazala','Khan',23,89,True}
# st.add('Arbeena')
# st.remove('Khan')
# print(st)


#dictionary stores multiple items into simgle variable, by the process of key-value pairs,it's ordered, it's mutable, it only allows duplicay in values not in keys


# dt={
#     "name":'wasiq',
#     'Roll-no':21,
#     "Adress":'SXR',
#     'fname':'wasiq'
# }

# # dt['name'] = 'waqas'
# dt['Pincode'] = 190001
# del dt['Roll-no']
# print(dt)


# grade = input("Enter yoy grade")

# if grade =='A':
#     print('Pass')

# else:
#     print("Fail")
    

#indention means block of code
#1indentation = 1tab = 4 spaces
#input() gives us by defualt value str
#Typecating mean converting one data type to another data type
# x = int(input("Enter your age:-"))
# if x>=18:
#     print("You can vote")
# else:
#     print("You cannot vote")

#10
#11
# n = int(input("Enter an number:-"))

# if n % 2 == 0:
#     print('Even number')
# else:
#     print("Odd number")
    
    
    
num = int(input("Enter an number:"))
if num>0:
    print('Positive number')
else:
    print("Negative")
    