#list

marks=[24 ,25,55,85,66,66,33,87,]
print(marks)
print(type(marks))

#indixing in list

marks=[24 ,25,55,85,66,66,33,87,]
print(marks[0] ,marks[3])


#mutable list
student=["anshul",18,"cse","sonipat"]
student[0]="divyanshu mishra"
student[1]=21
print(student)

#slicing in list
marks =[25, 55, 63, 88, 45, 74]
print (marks[0: 5]) 
print (marks[-4:-1])

#list method
list=[20,25,33,99,69,65,]
list.append(36)
print(list.sort())
print(list)


list=[20,25,33,99,69,65,]
list.insert(4,45)
print(list.sort(reverse=True))
print(list.count(5))
print(list)


lala=['z','v','e','r','q','a']
print(lala.sort())
print(lala)

#WAP to ask the user to input three names and store them in a list?

user1= (input(" enter your first name:  "))
user2=(input(" enter your second name:  "))
user3=(input("enter your third name :"))

storedata=[user1, user2, user3 ]
print(storedata)

 
#WAP to check the list contain a palindrome of elements?

#case 1
list1=['r','a','c','e','c','a','r']
copy_list1 = list1.copy()
copy_list1.reverse()

if (copy_list1 ==list1):
    print("pallindrome")
else:
    print("kuch bhi nhi ha")
    
    
#case 2
    
list1=['r','c','a','r']
copy_list1 = list1.copy()
copy_list1.reverse()

if (copy_list1 ==list1):
    print("pallindrome")
else:
    print("kuch bhi nhi ha")
    
#WAP  to  count the A in table ?

listn=['a','v','d','r','a','a','a']
print(listn.count('a'))
    
    






















