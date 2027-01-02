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





# lt =['wasiq','hello',23,True,'ok',56.90,'Emaan','Gazala','Khan']

# print(lt[1:10])
# print(lt[1:10:3])
# print(lt[-2])
# print(lt[0:-1])
# print(lt[0:])
# print(lt[:4])
# print(lt[::2])
# print(lt[::-1])
# print(lt[::-2])







#nested list
# lt =[['Emaan','Khan',12,56,True],['Ubaid','Malik',False,91]]
# lt[0][0]='Imaad'
# lt[1].append('wasiq') #gere we add value
# lt[1].insert(1,'Rizwan')
# del lt[0][3]
# lt[0].pop(1)
# print(lt[0][0])
# print(lt)





# lt=[[['wasiq','abdul',34,89],[True,'khan','umaid']],[['Hamiz',78,90],[False,23,78]],[['Khan',89,11],['junaid','malik','gazala']]]


# lt[2][1][1] = 'wani'
# lt[0][0].append('Madeeha')
# lt[0][0].insert(1,'Huda')

# del lt[0][0][2]
# print(lt)





# # print(lt[2][0][0])
# # # print(lt[0][0][1])
# # print(lt[1][0][0])
# # print(lt[2][1][2])
# # print(lt[0][1][2])
# # print(lt[2][1][0])
# # print(lt[0][0][3])
# # print(lt[1][1][0])
# # print(lt[2][1][1])





# dt={
#     1:{'Name':'Wasiq','Roll-no':21,'Pin-code':190001},
#     2:{'Name':'Umer','Roll-no':22,'Pin-code':190002},
#     3:{'Name':'Hamiz','Roll-no':23,'Pin-code':192121}
# }


# dt[1]['Name']='Madeeha' #update
# dt[1]['Day'] = 'Friday'
# dt[4]={'Name':"Imaad","Roll-no":24,'Pin-code':190101} #add
# del dt[1]['Name']
# print(dt[1]['Pin-code'])
# print(dt)







# dt={
#     1:{'Name':{'FirstName':'Sheikh','LastName':"Wasiq"},'Adress':{'Street':'SXR','Pin-code':190001,'District':'Srinagar'}},
#     2:{'Name':{'FirstName':'Mir','LastName':"Madeeha"},'Adress':{'Street':'PMP','Pin-code':192121,'District':'Pulwama'}},
#     3:{'Name':{'FirstName':'Emman','LastName':"Khan"},'Adress':{'Street':'SXR','Pin-code':190003,'District':'Kupwara'}}
# }
# dt[1]['Name']['LastName'] = 'Hazim'
# print(dt[1]['Adress']['District'])
# print(dt[1])








# a = input('Enter your name:-')
# print(a)



#In Python, indentation refers to the spaces at the beginning of a code line used to define code blocks. 
#1 indentatop = 1 TAB
#1 TAB = 4 Spaces
#input gives by default value of string 
#Type-casting means converting one data into an another data type

# n = int(input("Enter your age:-"))
# print(type(n))
# if n>18:
#     print("Elgible")
# else:
#     print('Not elgible')
    
    
# grade = input("Enter you Grade:-")
# if grade == 'A':
#     print("Pass")
# else:
#     print('Fail')


# x = int(input("Enter any number:-"))

# if x % 2 ==0:
#     print('Even number')
# else:
#     print('odd number')



# grade = input("Enter you Grade:-")
# if grade == 'A':
#     print("Pass")
# else:
#     print('Fail')


#elif means where we have to check multiple condition

# grade = input("Enter an grade:-")

# if grade =='A':
#     print('Topper')
# elif grade == 'B':
#     print("Good")
# elif grade =='C':
#     print('Pass')
# else:
#     print('fail')



# x = int(input("Enter an number:-"))
# if x>0:
#     print('Positive number')
# elif x==0:
#     print('You entered zero')
# else:
#     print('Negative number')


#Logical operator
#AND-- both the condition should be true
#OR -- least one condition should be true


# b_age = int(input("Enter your age:-"))
# g_age = int(input('Enter your age'))
 
# if b_age>21 and g_age >18:
#     print("You can enter to restaurant")
# else:
#     print("You cannot enter to restaurant")
    
    
    
#OR at least one condition should be true
# b_age = int(input("Enter boys  age:-"))
# g_age = int(input('Enter girl age:-'))
 
# if b_age>21 or g_age >18:
#     print("You can enter to restaurant")
# else:
#     print("You cannot enter to restaurant")




#greatest of three
# x = int(input('Enter an ist number:-'))
# y = int(input('Enter an second number:-'))
# z = int(input('Enter an third number:-'))

# if x>y and x>z:
#     print(x,'is the greatest')
# elif y>x and y>z:
#     print(y,'is greatest')
# else:
#     print(z,'is the greatest')



# a = 'wasiq'
# print(a.isalpha())
# print(type(a))


# x = input("Enter an aplhabet:-")
# if x in 'aeiouAEIOU':
#     print('Vowels')
# elif x.isalpha():
#     print('consonant')
# else:
#     print('Yo have not entrerd an alphabet')


#'12.45'  12 float to int data loss
#12   12.0 int to float

# n1 = float(input("Enter an ist number:-"))
# op = input("Enter an operator(+,-,*,/):-")
# n2 = float(input("Enter an second number:-"))

# if op =='+':
#     print(n1+n2)
# elif op =='-':
#     print(n1-n2)
# elif op =='*':
#     print(n1*n2)
# elif op=='/':
#     print(n1/n2)
# else:
#     print("Invalid operator")


# print('My name is wasiq')


#loop is a concept in python that runs multiple times unitill it met specific or we can say condition become true
#I is a valariable that stores temporary value 
#i have an default value 0


#i = i+1
# = 1+1
#i = 2+1
#i = 8 +1
#i 9+1 = 10

# for i in range(10):
#     #0
#     #1
#     #2
#     #3......8,9
#     print(i)
    
    
    
# for i in range(2,10,2):
#     print(i)



# for i in range(10):
#     print('My name is wasiq')





# for i in range(100000000000000000):
#     print(i)


# for i in range(0,20,2):
#     print(i)


# for i in range(1,20,2):
#     print(i)


# tab = int(input("Enter an number:-"))
# #i = i+1 =2
# #i = 2+1 = 3
# # 3+1
# for i in range(1,11):
        
       
#         #2 x1 =2
#         #2 x 2 = 4
#         #2 x3 = 6
#         #2 x 4 = 8
#     res = tab*i
#     print(tab,'X',i,'=',res)



# lt = ['wasiq','Gazala','Khan',23,89,True,'Abid','hanan',45,89]
# for l in lt:
#     print(l)

#continue
#break:- stops the iteration

# for i in range(10):
#     if i ==5:
#         break
#     print(i)




#continue skips the current iteration
# for i in range(10):
#     if i ==5:
#         continue
#     print(i)



# lt = ['wasiq','Gazala','Khan',23,89,True,'Abid','hanan',45,89]
# for l in lt:
#     if l =='Abid':
#         break
#     print(l)
    
    
    
# lt = ['wasiq','Gazala','Khan',23,89,True,'Abid','hanan',45,89]
# for l in lt:
#     if l =='Abid':
#         continue
#     print(l)



# d={
#     'Name':"Kevin",
#     "Class":'ist',
#     "roll-no":21
# }

# for i,k in d.items():
#     print(i,k)



# a = 'wasiq'
# for n in a:
#     print(n)

#string is indexed but imutable
# a = 'wasiq'
# a[0] = 'h'
# print(a)



lt = ['wasiq','Gazala','Khan','23','89','True','Abid','hanan','45','89']

flag = 0
#emaad
#89
x = input("Enter your item to check:-")

for z in lt:
    if x ==z:
        flag=1 
if flag ==1:
    print(x,'is in the list')
else:
    print(x,'is not in the list')