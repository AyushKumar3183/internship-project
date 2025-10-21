
# x=int(input("enter your number"))
# i=1
# y=1
# while(i<x):
#     y=y*i
#     i+=1
# print(y) 
# palendrne no
#    
# i=int(input("enter your number :"))
# rev=0
# x=i
# while(i>0):
#     rev=rev*10 + i%10
#     i//=10

# if rev==x:
#     print("it is palendrone number")
# else:
#     print("it is not a palendrone number")
#armstrong number
# x=int(input("enter your number :"))
# org=x
# arm=0
# org2=x
# count=0
# while org2>0:
#     count+=1
#     org2//=10
# while(x>0):
#     arm=arm+(x%10)**count
#     x//=10
# if arm==org:
#     print("it is the armstrong number")
# else:
#     print("it is not armstrong number")    
# x=int(input("enter your number:"))
# sum=0
# while x>0:
#     digit=x%10
#     if sum<digit:
#         sum=digit
#     x//=10
# print("the largest number is ",sum) 
# sum=0
# while True:
    
#     x=input("enter your number:")
#     if x=="exit":
#         break
#     x=int(x)
#     if sum<x:
#         sum=x
    
# print("the largest number is ",sum) 

# while(True):
#     x=input("enter your country :")
#     if x.lower()=="india" :
#         y=int(input("enter your age :"))
#         if y>=18:
#             print("x is eligiable")
#         else:
#             z=18-y
#             print("your are eligable in :",z)    
#     else:
#         print("x is not eligiable")
#         break 
# count=0
# while(True):
#     p1=input("enter your country name") 
#     p2=input("enter your country name") 
#     count+=1
#     if p1.lower()==p2.lower():
        
#         print("player country match",count ) 
#         break 
#   
# x=input("enter your particular string or logbook: ")
# y=x[0]
# print("first person to enter is :",y)
# z=x[-1]
# print("last person to leave is :",z)
# print(x[-5:])
# print(x[0:5])
# t=x.lower()
# y=x.count("a")
# z=x.count("b")
# f=x.count("c")
# g=x.count("d")
# h=x.count("e")
# if y>z and y>f and y>g and y>h:
#     print("a is greatest :",y/2)
# elif z>y and z>f and z>g and z>h:
#     print("b is greatest ",z/2) 
# elif f>y and f>g and f>z and f>h:
#     print("c is greatestand ",f/2)
# elif g>f and g>z and g>y and g>h:
#     print("d is greatestand d ",g/2) 
# else:
#     print("the greatest is e ",h/2)
# if y%2!=0:
#     print(" a stay at night" )
# elif z%2!=0:
#     print(" b stay at night")
# elif f%2!=0:
#     print("c stay at night") 
# elif g%2!=0:
#     print("d stay at night")
# else:
#     print("e stay at night")          
# lower=0
# upper=0
# digit=0
# for i in x:
#     if i.islower():
#         lower+=1
#     elif i.isdigit():
#         digit+=1   
#     else:
#         upper+=1

# print("no of lower case and upper case,digit is :",lower,upper,digit)
# y=x.find("hello")
# z=x.find("world")

  # Assign some string value to x

# if x.startswith("hello") and x.endswith("hello"):
#     print("start and end with hello")
# elif x.startswith("hello"):
#     print("start with hello")
# elif x.endswith("hello"):
#     print("end with hello")




# x = ["ayush", "ashish", "bablu", "arbaj", "bilal"]

# y = [(name.upper() ,name.lower())for name in x]

# print(y)
# x = ("Feminist")
# p = x[::0]
# print(p)
# tuple = ("virat","dhoni","chahal","bumrah","ayush")
# y= tuple[2:4]
# print(tuple)
# print(y)
# x=(1,2,3,4)
# y=(5,6,7,8)
# z=x+y
# print(z)

# x=(10,20,30,40,50)
# print(max(x),min(x))
# y=sorted(x,reverse=True)
# print(y[1])

# x=(1,1,3,3,4)
# print(x.count(3))
# y=x*5
# print(y)

# x=(1,2,3,(4,5),6,(7,8))
# save=()
# for y in x:
#     if  isinstance(y,tuple):
#         for z in y:
#             save+=(z,)
#     else:         
#      save+=(y,)
# print(save)

# x=int(input("enter your number : "))
# tuple=()
# for i in range(1,x+1):
#     tuple+=(i,)
# print(tuple)

# x=(1,2,3,(4,5),6,(7,8),(9,10,11),(5,9,7,5,7))
# save=()
# for y in x:
#     if  isinstance(y,tuple):
#         if len(y)>len(save):
#             save=y
# print("the greatest nested tuple is : " ,save ) 

# x="dad"           
# y="bad"
# x1=sorted(x)
# y1=sorted(y)
# if len(x)==len(y):
#     if x1==y1:
#         print("It is anagram function")
#     else:
#         print("it is not anagram function")
# else:
#     print("it is not anagram function")   
# finding duplicate number  
# x=[1,2,3,4,5,5,6,7,8,8] 
# for i in range(len(x)):
#     for j in range(i+1,len(x)):
#          if x[i]==x[j]:
#             print("the duplicate no is ", x[i])
#             break
# x=input("enter logbook")
# for i in range(len(x)):
#     for j in range(i+1,len(x)):
#          if x[i]==x[j]:
#           if x[i]==x[i+1]:
#             print("the last person to leave is : ", x[i])
#             break
#           else:
#             break
# x = input("Enter your character: ")
# new = ""


# for i in x:
#     if "A" <= i <= "Z":  
#         new += chr(ord(i) + 32)  
#     elif "a" <= i <= "z":  
#         new += chr(ord(i) - 32)  
#     else:
#         print("Char is not an alphabet")
#         break  
# print(new)


 
# x=input("enter your logbook")
# count=0
# for i in x.lower():
#   if i=="a":
#     count+=1
# print(count)   

# x=int(input("enter your number : "))
# len=0
# for num in str(x):
#   len+=1 
# print(len)



# x=input("enter your string :")
# new=""
# for i in range(len(x)):
#   if x[i]==x[0]:
#     i=ord(x[i])-32
#     new+=chr(i)  
#   else:
#    new+=x[i]
# print(new)

# x=input("enter your number:")
# print(x[0]+x[:0:-1])


 
# str_val = input("enter you string : ")
# retStr = ""
# for i in range(len(str_val)):
    
#     str_val = str_val[::-1]
    

    
#     first_char = str_val[0]
#     retStr = retStr + first_char



    
#     str_val = str_val[1:]

# print(retStr)

# i=25
# x=int(input("Enter your number:"))
# while(i!=x):
#     x=int(input("Enter your number:"))
# print("congralution you win the game:")

# x=input("enter your list:").split()
# print(x)

# create program take input from user and enter in a list

# x=int(input("enter your size:"))
# y=[]
# t=0
# for i in range(x):
#   z=input("enter your list :")
#   if z.isdigit(): 
#     z=int(z)
 
#   y.append(z)
  
# for i in  y:
#   if type(i)==int or type(i)==float:
#    t+=i
# print("the sum of element is ",t)  

# x=[1,2,3,4,2,8,2,5,2,8]
# count = 0
# for i in  range(len(x)):
#   if x[i]==2:
#     count +=1
#     if i%4==0 and count%2==0 :
#       x[i]=0
# print(x)      
         
# x = [1, 2, 3, 4, 2, 8, 2, 5, 2, 8]
# i = 0
# while i < len(x):
#     if x[i] == 2 and i%2 !=0 :
        
        
#       x.pop(i)  
            
#     else:
#       i += 1  


# print(x)

# x = [1, 2, 3, 4, 2, 8, 2, 5, 2, 8]
# y= [1, 2, 3, 4, 2, 8, 2]
# z=[]
# for i in x:
#   z.append(i)
# for i in y:
#   z.append(i)  
# print(z)

# x=int(input("enter your size:"))
# y=[]
# t=0
# for i in range(x):
#   z=input("enter your list :")
#   if z.isdigit(): 
#     z=int(z)
 
#   y.append(z)
# z=[]  
# for i in range(len(y)):
#   for j in range(i+1,len(y)):
#     if y[i]<y[j]:
#       temp = y[i]
#       y[i]=y[j]
#       y[j]=temp
# print("the sorted list is :",y) 

# x=int(input("enter your size:"))
# y=[]
# t=0
# for i in range(x):
#   z=input("enter your list :")
#   if z.isdigit(): 
#     z=int(z)
 
#   y.append(z)     
# list comphersion
# x=int(input("enter your number :"))
# x2 = ["x" if i%2 ==0 else 'z' if i%3==0 else i for i in range(x)] 
# print(x2)

# merging 2 list using list compersion
# x=[1,2,3,4,5]
# y=[7,8,9,56,1]
# x2=[val for list in [ x , y] for val in list  ]
# print(x2)

# x=int(input("enter your number of command :"))
# y=[]
# for i in range(x):
#     z=input().split()
#     if z[0].lower()=="append":
#         y.append(int(z[1]))
#     elif z[0].lower()=="insert":
#         y.insert(int(z[1]),int(z[2]))
#     elif z[0].lower()=="remove":
#         y.remove(int(z[1]))
#     elif z[0].lower() =="sort":
#         y.sort()
#     elif z[0].lower()=="reverse":
#         y.reverse() 
#     elif z[0].lower()=="pop":
#         y.pop()       
#     elif z[0].lower()=="print" :
#         print(y)
            
# find triplet of given no:

# x=[1,2,3,4,5,6,7,8,9]
# x1=int(input("enter your number:"))
# y1=[]
# for i in range(len(x)):
#   for j in range(i+1,len(x)):
#     for k in range(i+2,len(x)):
#       if x[i]+x[j]+x[k]==x1:
#         y1.append([x[i],x[j],x[k]])
        
# print(y1)



# x=int(input("enter your size:"))
# y=[]
# for i in range(x):
#   z=input("enter your list :")
#   if z.isdigit(): 
#     z=int(z)
 
#   y.append(z)
# i=0
# t=int(input("enter your number:"))
# while(i<len(y)):
#   j=i+1
#   while(j<len(y)):
#     if y[i]*y[j]==t:
#       y.pop(j)
#     else:
#       j+=1  
#   i+=1
# print(y)  

# x=int(input("enter your size:"))
# y=[]
# for i in range(x):
#   z=input("enter your list :")
#   if z.isdigit(): 
#     z=int(z)
 
#   y.append(z)
# i=0
# while(i<len(y)):
#   if y.count(y[i])>=2:
#     y.remove(y[i])
#   else:
#     i+=1  
# print(y)

# x=int(input("enter your number first no :"))
# y=int(input("enter you second no :"))
# print("before swapping :",x,y)
# x ,y = y ,x
# print("after swappinp:",x,y)

# list compherision
# l1=[formula for loop vraiable in sequence(list )]

# y=[i**2   for i in range(1,6)]
# print(y)
# l2=[i**3 for i in range(1,6)]
# print(l2)
# l3=[i**2+i+1 for i in range(1,6)]
# print(l3)
# l1=[[1,2],[3,4]]
# x=[i**2+j+1 for i,j in l1 ]
# print(x)

# Dictonaries
# x={"Name":"Ayush","Age":23,"job":"Python Developer","Gender":"Male"}
# print(x["Name"])

# create dictonary  and take input from user and compare value is if equal print them 
# d1={}
# d3={}
# d2=int(input("enter your size:"))
# for i in range (d2):
#   key=input("enter your key:")
#   value=input("enter your value :")
#   d1[key]=value
# print("your dictionary is :",d1) 

# for  i in d1:
#   for j in d1:
#    if d1[i] == d1[j]and i!=j:
#     d3[i]=d1.get(i)
# print(d3)
# print(d1.get('a'))

# count no of word and take input from user
# x=input("enter your word :")
# i=1
# count=1
# word=" ,"
# while(i<len(x)) :
#   if  x[i] not in word and x[i-1] in word :
#    count+=1 
#   i+=1
# print("total no of word is :",count)
 
  
# write the program to count no of alphabet from user
# x=input("enter you word:")
# y={i:x.count(i) for i in x}
# for i in sorted(y):
#   print(f"{i} no of count is {y[i]}")
 
# take input from user and calculate its average marks of it 
# d1={}
# d2=int(input("enter your size:"))
# for i in range (d2):
#   key=input("enter your key:")
#   value=input("enter your value :")
#   d1[key]=value
# print("your dictionary is :",d1)
# count=0
# sum=0
# for i in d1: #0 1 2 3 4 5 
#   sum+=int(d1[i])
#   count+=1
# print(sum/count)  

# create 2 dictionary and try to merge them if 2 person has same mark then tries to print theri average marks
# d1={}
# d2=int(input("enter your size:"))
# for i in range (d2):
#   key=input("enter your key:")
#   value=input("enter your value :")
#   d1[key]=value
#   print("your dictionary is :",d1)
# d3={}
# d4=int(input("enter your size:"))
# for i in range (d4):
#   key=input("enter your key:")
#   value=input("enter your value :")
#   d3[key]=value
# print("your dictionary is :",d3)
# sum=0

# for i in d1:
#   for j in d3:
#     if i==j:
#       sum=int(d1[i])+int(d3[j])
#       avg=sum/2
#       d1[i]=avg
#       d3[j]=avg
# d1.update(d3)
# print(d1)

# count no of word that given by user using dictionaries
# x = input("Enter your word: ")

# word_count = {}

# words = x.split()

# for word in words:
#     if word in word_count:
#         word_count[word] += 1
#     else:
#         word_count[word] = 1

# print(word_count)

# merge two set

# x={1,2,3,4,6,5}
# y={1,5,8,9,3,4,7}
# x.update(y)
# print(x)

# x={1,2,3,4,5 ,7}
# y={5,6,7,8}
# z=[1,23,6,4,8,2,9,1]
# w=(32,65,954,62569,695,85)
# # set constructor
# s2=set(w) 
# s1=set(z)
# print(s2)
# print(s1)
# print(x.union(y))
# print(x.intersection(y))
# print(x.pop())
# print(x.difference(y))
# print(x.symmetric_difference(y))
# A={10,20,30,40}
# B={30,40}
# print(A.issuperset(B))
# print(A.issubset(B))
# print(A.isdisjoint(B))

# # set comperhersion
# y={i**2 for i in x}
# print(y)

# s=set(range(1,101))
# z={x**2-y*2 for x in s
# for y in s if  x>y and  x%2==0 and y%2==1 }
# print(len(z))

# function
# def add(x,y):
#   d1=x+y
#   print(d1)
# def sub(x,y):
#   d2=x-y 
#   print(d2) 
# def mul(x,y):
#   d3=x*y
#   print(d3) ,
# def div(x,y):
#   if y>x:
#    d4=x/y
#    print(d4)
#   else:
#     print("your division is zero")
# def operation(x,y):
#   dic={ "addtion":add,
#         "subtraction":sub,
#         "multiplication":mul,
#         "division":div
#         }
#   for operation_name,operation_function in dic.items():
#     print(operation_name,end=": ")
#     operation_function(x,y)
         
# operation(896,5692) 

# replacing values to keys and keys to values

# x={"name":"ayush","age":32}
# y={}
# for i in x:
#   y[x[i]]=i
# print(y)

# factorial of number with recursion
# def fact(n):
#   if n==1 or n==0 :
#     return 1
#   else:
#    return n*fact(n-1) 
# x=fact(4) 
# print(x) 

# def sum1(*arg):
#   add=0
#   for i in arg:
#     add+=1
#     print(i)
# sum1(1,2,3,4,6,5,7,92) 

