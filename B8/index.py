# asdsnhvh
#a = 5
# print("Hello world!")



#Arthmatic operation
#add
# a = 10
# b =20
# c = a+b
# print(c)


#sub
# a = 10
# b =7
# print(a-b)


#multiply
# a = 2
# b =10
# print(a*b)



#divide 
# a = 10
# b= 2
# print(a/b)


#Modulus
# a = 10
# b= 2
# print(a%b)


#exponent
# a = 5
# print(a**3)


# a = 5
# print(a*a*a)


#Relational operartor

#comparison operator
# a = 10
# b = 10
# print(a==b)


#Not equal to
# a = 10
# b =10
# print(a!=b)


# #greater than
# a = 10
# b =12
# print(a>b)


# #less than 
# a = 12
# b = 10
# print(a<b)


#greater than equal 
# age = 18
# print(age>=18)



#less than equal to
# b = 13
# print(b<=13)



#Assignment Operator

# a = 10
# # a = a+5
# a+=5
# print(a)



# a = 2
# a -=1
# print(a)


# v = 10
# v*=2
# print(v)


#Data-Type is a process which tell us which type of data a particular variable holds
#int -- it stores numerical value
#string(str)--- it holds textual data ''
#float -- itstores deciamal value
#boolean(bool) :- it holds true/false

# a = 10
# print(type(a))

# name = 'Kevin'
# print(type(name))


# c = 13.56
# print(type(c))

# d = True
# print(type(d))


# num = '10'
# print(type(num))




# a = 10
# b = 12

# a,b = b,a
# print(a)
# print(b)




# a = 'wasiq '
# print(len(a))


# b = '1011'
# print(len(b))



# a = 'wasiq'
# print(a.capitalize())
# print(a.upper())


# a = 'wasiq'
# print(a)
# b='umair'
# print(b)

#list is an process which stores multiple items in single variable, it allow duplicate values, it's mutable(Changeble)

#index is an numerical location of an items present in a list
# a = ['wasiq','umair','abdul','',12,90.87,True,'wasiq']
# a[0]='Faheem' #here we update list
# a.append('sahil')  #here we add by value
# a.insert(0,'malik') #here we add by index
# a.remove('sahil')
# a.pop(1)
# print(a)



#tuple stores multiple item in single variable,it's indexed,it allows duplicate, it's ordered
#its im mutable or we can say un changeble
# tp = (12,45,'wasiq','Umair','Khan')
# tp[0]='Mike'
# print(tp)



# #set stores multiple item in single variable, it's un-ordered, it's unindexd,it doesnt allow duplicate value, sometimes its mutable and sometimes it's not
# st = {'wasiq','Hanan',32,90}
# st.add('Khan')
# st.remove('wasiq')
# print(st)




#dictionary stores multiple item in single variable, it stores data in key-value pairs
#it only allow value duplication, but not key

# dt ={
#     "name":'wasiq',
#     "roll-no":21,
#     'adress':190001,
#     'pin-code':190001,
#     "roll-no": 24
# }
# dt['name']='sahil' #here we update
# dt['class'] = '10th' #here we add
# del dt['roll-no'] #here we delte
# print(dt)



# print(lt[2:10])
# print(lt[1:])
# print(lt[:9])
# print(lt[-2])
# # print(lt[:-1])

# print(lt[::-1])

# print(lt[0:10:2])

# print(lt[:-1])

# print(lt[::-2])


# print(lt[2:3])

# print(lt[::-2])



# lt =['wasiq','umair','abdul',12,90.87,True,'wasiq',23,'Khan','Gazal']
# # print(lt[0:10:3])
# # print(lt[-2])
# # print(lt[::2])
# # print(lt[1:])
# # print(lt[:-1])
# print(lt[::-2])



# lt = [['wasiq',12,56,90],[True,'Khan',12,90]]
# # lt.append('Sahil')
# # lt[1].insert(2,'Mosin')
# # lt[0].append('Umair')
# # print(lt)
# # print(lt[1][1])
# lt[0][0]='hasik'
# lt.append('Mosin')
# lt[0].append('Musaib')
# lt[1].insert(0,'Sheikh')
# lt[0].remove('hasik')
# lt[1].pop(2)
# print(lt)




# lt=['wasiq',34,90,True,'Gazala','Abdul']
# lt[0]='hasik'
# lt.append('saba') #by value
# lt.insert(0,'ikhlas') #by index
# lt.remove('hasik')
# lt.pop(1)
# print(lt)

#tuple stores multiple item in single variable, it's ordered, it's indexed, it's im mutable
# tp = ('wasiq',34,90,True,'Gazala','Abdul')
# tp[0]='musaib'
# print(tp[0])


#set stores multiple item into single variable, it's un orderd, it's un indexed, it doesnt allow duplicate value
# st = {'wasiq',34,90,True,'Gazala','Abdul','wasiq'}
# st.add('hanan')
# st.remove('wasiq')
# print(st)


# dt={
    
#     "name":"wasiq",
#     "roll-no":21,
#     "pin-code":190001,
#     "fname":'wasiq'
# }

# dt['name']='basim'
# dt['Age'] = 19
# del dt['fname']
# print(dt)


#slicing means when we get one particular item from one place to another
# lt =['wasiq','Ubaid','Aina',12,45,True,'Khan']
# # print(lt[1:5:2])
# # print(lt[1:])
# # print(lt[:2])
# # print(lt[-2])
# # print(lt[::3])


# print(lt[::-1])

# print(lt[::-2])

# lt =[['wasiq',12,45,'abdul','khan'],[34,89,'zahid'] ]
# lt[0][1] = 'Arif'
# # lt[0].append('salaman')
# lt[0].insert(0,'ubaid')
# del lt[0][1]
# print(lt)

#slicing in nested list
# lt =[['wasiq',12,45,'abdul','khan'],[34,89,'zahid'] ]
# print(lt[0][::-1])


# lt = [ [['wasiq','khan',32],[12,45,'ubaid']],  [['hanan','manan',56],['inam','Maryam',78]], [[45,True,'Ayat'],['Gazala','Tahir',12]] ]
# print(lt[0][1][2])
# print(lt[2][1][1])

# print(lt[2][0][2])
# print(lt[1][1][2])
# print(lt[2][0][1])
# print(lt[0][1][2])
# print(lt[1][0][1])
# print(lt[2][1][0])
# print(lt[0][0][1])
# print(lt[1][1][1])



# lt = [[['Hamid','khan',12],[34,67,89]],[[True,'hello','ok'],['Wasiq','Khan',39]]]

# lt[0][0][0]='majid'
# lt[0][0].append('salman')
# lt[0][0].insert(1,'Muneef')

# # del lt[1]
# # lt[0][0].pop(3)

# lt[0][0].remove('khan')
# print(lt)




# dt={
    
#     'name':'wasiq',
#     'Roll-no':9,
#     "Adress":'SXR',
#     'namee':'wasiq'
# }

# dt['Roll-no'] = 21 #updation
# dt['pincode'] = 19001
# del dt['Adress']
# print(dt)

# '10'

# dt={
#     1:{"Name":'wasiq','Adress':"SXR",'pincode':190001},
#     2:{"Name":'Ubaid','Adress':"JMU"},
#     3:{"Name":'Hanan','Adress':"BLR"}
# }



# dt[1]={'name':"Umair",'Adress':'DEL','pincode':19321}
# dt[2]['Name'] = 'sakeena'
# dt[4]={'Name':'Salamn','Adress':"SHP"}
# del dt[1]
# del dt[2]['Name']
# print(dt)


# dt={
#     1:{"Name":"Sahil",'Pin-code':190001},
#     2:{"Name":"Umair",'Pin-code':190021},
#     3:{"Name":"Musaib",'Pin-code':190221}
# }

# dt[1] = {"Name":"Khan","Pin-code":1902121}
# dt[2]['Name'] = 'Amir'
# dt[4]={'Name':"Saba",'Pin-code':193224}
# del dt[1]['Pin-code']
# print(dt)




# dt={
#     1:{"Name":{"firstname":"Wasiq","Lastname":'Manzoor'},"Adress":{"Localadress":"SXR","Pincode":190001}},
#     2:{"Name":{"firstname":"Musaib","Lastname":'zahoor'},"Adress":{"Localadress":"SXR","Pincode":190002}},
#     3:{"Name":{"firstname":"Sahil","Lastname":"Mushtaq"},"Adress":{"Localadress":"SXR","Pincode":190003}}
# }


# dt[1]['Name']['firstname']='hasik'
# dt[4]= {"Name":{"firstname":"Ahil","Lastname":"Mushtaq"},"Adress":{"Localadress":"SXR","Pincode":190003}}

# print(dt)


# dt={
#     1:{'Name':'wasiq','Roll-no':23},
#     2:{'Name':"Maria",'Roll-no':21},
#     3:{'Name':"Khan",'Roll-no':22}
# }
# dt[2]['Name']='Sahil'
# dt[4]={'Name':'Baim','Roll-no':24}
# del dt[1]['Roll-no']
# print(dt)






dt ={
    
    1:{'Name':{'firstName':"Wasiq",'Lastname':"Manzoor"},'Adress':{"city":'SXR','Pincode':190001}},
    2:{'Name':{'firstName':"Sahil",'Lastname':"Bhat"},'Adress':{"city":'KPR','Pincode':190002}},
    3:{'Name':{'firstName':"Umair",'Lastname':"Geer"},'Adress':{"city":'BLR','Pincode':120001}}
}

# print(dt)
# print(dt[1]['Name']['firstName'])
# print(dt[3]['Adress']['Pincode'])

# dt[1]['Ad

#       ress']['Pincode'] = 192121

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
    
    
    
# num = int(input("Enter an number:"))
# if num>0:
#     print('Positive number')
# else:
#     print("Negative")
    
    
    
    
    
#A
# grade = input('Enter your grade:-')

# if grade =='A':
#     print("Pass")
# else:
#     print("Fail")

#20
# Age =int( input("Enter your age:-"))

# if Age>18:
#     print("You can vote")
# else:
#     print("You cannot vote")



# n = int(input("Enter an number:-"))
# if n%2==0:
#     print("Even number")
# else:
#     print('odd number')



# grade = input("Enter you grade:-")

# if grade == 'A':
#     print('Topper')
# elif grade == 'B':
#     print("Good")
# elif grade =='C':
#     print('Average')
# else:
#     print('Fail')


#AND means both of the conditions should be true
#OR means atleast one condition should be true

# x = int(input("Enter an number:-"))
# if x>0:
#     print('Positive number')
# elif x ==0:
#     print('You entered zero')
# else:
#     print('Negative number')



# b_age = int(input('Enter Boys age:-'))
# g_age = int(input('Enter Girls age:-'))


# # if b_age>21 and g_age>18:
# #     print("You can enter to restaurant")
# # else:
# #     print('You cannot')
    
    

# if b_age>21 or g_age>18:
#     print("You can enter to restaurant")
# else:
#     print('You cannot')
    

#10.0
#10.90

#int--float safe
#float --int data loss

# n1 = float(input("Enter an number:-"))
# op = input("Enter an operator(+,-,*,/)")
# n2 = float(input("Enter an number:-"))


# if op == '+':
#     print(n1+n2)
# elif op == '-':
#     print(n1-n2)
# elif op == '*':
#     print(n1*n2)
# elif op == '/':
#     print(n1/n2)
# else:
#     print('Invalid operator')



# a = int(input("Enter an number:-"))
# b = int(input("Enter an number:-"))
# c = int(input("Enter an number:-"))


# if a>=b and a>=c:
#     print(a,'is greater')
# elif b>=a and b>=c:
#     print(b, 'is greater')
# else:
#     print(c,'is graeter')

# print('1'.isalpha())


# ch = input('Enter an character:-')
# if ch in 'aeiouAEIOU':
#     print('Vowel')
# elif ch.isalpha():
#     print('consonant')
# else:
#     print('Not an Alphabel')
    
    





# print('My name is wasiq')



#Loop is a program that runs multiple times untill it met specific consition or we can say until condition becomes true
#i in an temperory variable
#i have an dedult value of 0
#i = i+1 =1
#i = 1 = I+1
#i +1 = 3
#i+1 = 4
#......i=8
#i = i+1 = 9
#i = i+1 = 10
# for i in range(10):
#     print(i) #1,2,3,4,...8,9


#i = 0
#i+1 = 1
# for i in range(10):
#     print("My name is wasiq")



# for i in range(0,20,2):
#     print(i)
    

#break stops the current number of iteration
# for i in range(10):
#     if i == 4:
#         break
#     print(i)
    
#continue it skips the current iteration
# for i in range(10):
#     if i == 4:
#         continue
#     print(i)


# tab= int(input("Enter an number:-"))
# for i in range(1,11):
#     #res = 3x1
#     #res = 3x2
#     #res = 3x3
#     #res = 3X4
#     res = tab*i
#     print(tab,'x',i,'=',res)
   
   
   
# lt = ['wasiq','umair',45,67,True,'khan','abid']

# for l in lt:
#     if l == 'khan':
#         break
#     print(l)



# st={
#     "name":"wasiq",
#     "roll-no":21,
#     'class':'2nd'
# }

# for dt,v in st.items():
#     print(dt,v)




# for i in range(10):
#     if i>6:
#         break
#     print(i)



# for i in range(10):
#     if i<6:
#         continue
#     print(i)






# lt = ['wasiq','23','89','11','Madeha','khan','umer']

# flag = 0
# x = input("Enter your item to check:-")

# for z in lt:
#     if x ==z:
#         flag =1
        
# if flag ==1:
#     print(x,'is in list')
# else:
#     print(x,'is not in the list')


#hello
#mom
# word = input("Enter your word:-")

# rev = ''

# for ch in word:
#     #'' = h+ '' = h
#     #h = e +h = eh
#     #eh = l+eh = leh
#     #leh = l+leh = lleh
#     #lleh = o + lleh = olleh
    
#     #'' = m +'' = m
#     #m = o + m = om
#     #om = m + om = mom
#     #rev = mom
#     rev = ch +rev
    
#     #hello = olleh
#     #mom ==mom
# if word == rev:
#     print('Palindrome')
# else:
#     print('Its not palindrome')



#5
#6
#3
#4
# x = int(input("Enter an number:-"))
# if x<=1:
#     print('Not prime')

# else:
#     #i+1
#     #i+1
#     for i in range(2,x):
#         #5 /2
#         #5/3
#         #5/4
        
#         #6/2
#         #3/2
#         #4/2 = 
#         if x%i==0:
#             print("Not prime")
#             break
#     else:
#         print("Prime number")


# while True:
#     n = int(input("Enter an number:-"))
#     if n%2==0:
#         print('Even number')
#     else:
#         print('odd number')
    
#     ch = input("Enter yes to repeat:-")
#     if ch!='yes':
#         print('You are done')
#         break



# 1. for Loops

# A for loop iterates over a sequence (like a list, tuple, dictionary, set, or string) or a range of numbers. Use it when you know how many times you want to loop or have a specific collection to process.


# 2. while Loops

# A while loop repeats a block of code as long as a specific condition remains True. Use it when you don't know beforehand how many iterations you will need
    
# while True:
#     x = int(input("Enter an number:-"))
#     if x<=1:
#         print('Not prime')

#     else:
#         for i in range(2,x):

#             if x%i==0:
#                 print("Not prime")
#                 break
#         else:
#             print("Prime number")

#     op = input('Enter yes to repeat')
#     if op!='yes':
#         print("You are done")
#         break
    
    








# Exception handling in Python uses try, except, else, and finally blocks to catch and manage runtime errors without crashing your program.




# try:
#     a = int(input('Enter an number:-'))
#     b = int(input('Enter an number:-'))
#     print(a/b)
# except ZeroDivisionError as e:
#     print(e)


# try:   
#     a = int(input('Enter an nuumber:-'))
#     print(a)
# except ValueError as v:
#     print(v)


# try:
#     a = '21'+2
#     print(a)
# except TypeError as t:
#     print(t)

# try:
#     print(a)
# except NameError as n:
#     print(n)
    
    
# try:
#     lt= ['wasiq',12,45]
#     print(lt[4])
# except IndexError as i:
#     print(i)




# try:
#     a = 'wasi'
#     a.append('q')
#     print(a)
# except AttributeError as a:
#     print(a)



