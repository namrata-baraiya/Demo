      
#price = 45
#notebook = 8
#paid = 500
#bill_payment = 45 * 8
#print(bill_payment)
#check = paid - bill_payment
#print("final price:",check)

#x = "python"
#y = "is"
#z = "awsome"
#print(x + y + z)

#a = False
#b = False
#print(a and b)


#a = ["namu","krisha","harsh"]
#b = ("shivam","kartik","taksh")
#c = {"shivam","kartik","taksh"}
#print(type(a))
#print(type(b))

#set = {'a','b','c',1,2} 
#print(type(set))

#same = "I love \"python coding\""
#print(same)


#first_name = input("Enter first name:")
#middle_name = input("Enter middle name:")
#last_name = input("Enter last name:")

#full_name = " ".join((first_name, middle_name, last_name))
#print("\nFull name:",full_name)
'''
bca='AICW Training  BCA'
print(bca[-7:12])
print(bca.title())
print(bca.upper())
print(bca.lower())
print(bca.capitalize())
n = 'AICW Training for BCA'
print(n.isupper())
print(n.islower())
print(n.replace('a','u'))
print(n.split()) #Empty
print(n.split('for')) # for word is delete
name ="Harsh"
name2 = "Jadav"
full = "_".join((name,name2))
print(full)

a = "hello"
b = "world"
ab = a.split()
final = "** ".join((a,b))
print(final)

li = [True,1,2,100,'Bob','Alice']
print(li[4:6])
print(type(li))
li.append("Jack")
print(li)
li.insert(7,"Taksh")
li.extend(["asfiya","krutika"])
li.pop(4)
li.remove("Alice")
print(li)

employee= {"name":"harsh","age" :21,"salary":21000}
print(employee.items())
print(employee.update({"age":33}))
print(employee.items())

s1 = {1,2,'nn'}
s2 = {3,2,'kk'}
#s3 = s1.union(s2)
#s3 = s1.intersection(s2)
s2.update({15,"bb"})
print(s2)
'''
'''
age = int(input("Please enter your age: "))

if  age > 0 and age < 13:
    print("child")
elif age >= 13 and age < 20:
    print("teenager")
    print("what is your qualification")
elif age >= 20 and age < 64:
    print(" young")
elif age >=65:
    print("senior")
else:
    print("invalid age")
'''
'''
for i in range(6):
    print(i)  
'''
'''
i = 0
while i<5:
    print(i)
    i = i+1
'''
'''
n = 3
for i in range(1,n + 1):  
    for j in range(i):        
        print("*", end=" ")   
    print()
'''
'''
n=4
for i in range (1,n+1):
    print('*'*i)
'''
'''
n=4
for i in range (1,n+1):
    print('* '*i)
'''
'''
lst = [2,4,3]
for i in lst:
    print('* ' * i)
'''
'''
def bargraph(n):
    r = max(n)      # maximum height
    c = len(n)      # number of bars

    for i in range(r, 0, -1):      # rows 
        for j in range(c):         
            if n[j] >= i:
                print("* ", end="")
            else:
                print("  ", end="")
        print()

n = [7, 6, 4, 6, 5]
bargraph(n)
'''
'''
class Car:
    def start(self):
        print("Car is running")
    def end(self):
        print("Car is stop")

c = Car()
c.start()
c.end()

'''
'''
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        return f"Name: {self.name}, Age: {self.age}"

        '''