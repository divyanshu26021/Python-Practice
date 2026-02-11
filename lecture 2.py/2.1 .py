#string opertaion 

str1="my nick name is anshul mishra "
str2="my name is divyanshu mishra"
sum=(str1+str2)
print(sum)

str1="my nick name is  "
str2="my name is divyanshu mishra"
print(len(str1))

#indexing

str4="gareeb gareeb he rahegaa"
ch=str4[4]
print(ch)

#slicing 
str5="katt do is string ko "
print(str5[5:8])
 
 #negative indexing
str6="bhai mai karu ya maru "
print(str6[-4:-2])




#string function 
str7="asdaaafghj"
ch=(str7.endswith("hj"))
print(ch)
print(str7.capitalize())
print(str7.replace("asd","anshul"))
print(str7.find("a"))
print(str7.count("a"))

#WAP input user first name and print its length
Firstname=input("enter your first name:  ")
print(len(Firstname))

#conditionl statement 

age =int(input("enter your age:  "))
if(age>=18):
    print("welcome  You are eligible for driving ")

elif(age<=18):
    print("sorry dude u have to wait")




#WAP to make a grade distribution take a value from user 

marks=int(input("enter your marks:  "))
if(marks>=90):
     print("you got GRADE A")

elif(marks>=80):
     print("you got GRADE B")
     
elif(marks>=70):
     print("you got GRADE C")
     
     
elif(marks>=60):
     print("you got GRADE D")
    
else:
    print(" sorry to say this  FAIL")
    
    
#WAP to check the number entered by the user is odd or even?

number=int(input("enter the number:  "))

rem=number % 2
    
if (rem==0):
    
    print("given data is even ")
else:
    print("given data is odd")

#WAP to check the number entered by the user which is greatest?
a=int(input("enter the number a:  "))

b=int(input("enter the number b:  "))

c=int(input("enter the number c:  "))

if(a >=b and a >=c ):
    print("first number is greatest ", a)
elif(b >= c):
    print("second  number is greatest ", b)
    
else:
        print("third  number is greatest ",c )\
        
#WAP to check the number entered by the user which is multiple of 8 or not ?
x = int(input("enter the number:  "))
if(x %8 ==0):
     print("multiple of 8")
else:
    print("not a multiple of 8")
        
        
    