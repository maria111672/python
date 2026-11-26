# lesson 4
"""
## lesson 5
import  keyword
print("Recipe completed successfully!")
print(keyword.iskeyword("if"))      # True
print(keyword.iskeyword("hello"))   # False
print(keyword.iskeyword("for"))     # True
print(keyword.iskeyword("my_var"))  # False
print(keyword.iskeyword("while"))


## lesson 7
milk_ounces = 16
pour_amount = 6
remaining = milk_ounces - pour_amount
print(remaining)
##
cereal_in_box = 10
required_scoops = 3
print(cereal_in_box >= required_scoops)
##
is_milk_fresh = True
is_cereal_fresh = False
can_serve = is_milk_fresh and is_cereal_fresh
print(can_serve)
##
print(2 + 3 * 4)
print((2 + 3) * 4)


 # lesson 8

bananas = "2"
milk = "1.5"
bananas_amount = int(bananas)
milk_num = float(milk)
print(bananas_amount + milk_num)
##
print(float("1.5"))
###
banana_count = 2
message = "I have " + str(banana_count) + " bananas"
print(message)
###
quantity = int("3")
price = float("2.99")
total_cost = (quantity * price)
print(total_cost)
###
value1 = "15"
value2 = "banana"
print(value1.isdigit())
print(value2.isdigit())

#how to calculate average
first = 5
second = 7
third = 9
average_value = (first + second + third) / 3
print(average_value)



## lesson 9 -if statements
selected_drink = "Green Tea"
target_temp = 100
if selected_drink == "Green Tea":
    target_temp = 80

print(target_temp)

### if and elif statements
selected_drink = "Coffee"
target_temp = 100

if selected_drink == "Green Tea":
    target_temp = 80
elif selected_drink == "Coffee":
    target_temp = 90

print(target_temp)

### if,elif and else statements
if selected_drink == "Green Tea":
    target_temp = 80
elif selected_drink == "Coffee":
    target_temp = 90
else:
    target_temp = 100  # Fallback temperature for any other drink

selected_drink = "Black Tea"
target_temp = 100
if selected_drink == "Green Tea":
    target_temp = 80
    print("This line will be skipped!")

print(target_temp)



####### lesson 10 - loops
for count in range(3):
    print("Grind " + str(count))
###
weight = 0.0
while weight < 1.5:
    weight = weight + 0.5
    print("Current weight: " + str(weight))

def grind_pepper():
    print("Grinding pepper...")

for twist_number in range(5):
    print(f"Grinding twist number {twist_number}")
    grind_pepper()

###
def agechecker(age) :
    if age >= 17 :
        return "adult"
    else:
        return "child"

print(agechecker(46))

animals = 10 or animals == 20 or animals == 4
bak = "dog" if animals == 11 else "cat" if animals == 4 else "rat" if animals == 9 else "domestic animals"
print(bak)
"""
"""
#### operators

x = 5
y = 3

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)

####
x = 5

print(1 < x < 10)

print(1 < x and x < 10)
"""
####3
"""
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
print(x is y)
print(x == y)

####
thislist = ["apple", "banana", "cherry"]
print(thislist[1])

thislist = ["apple", "banana", "cherry"]
print(len(thislist))

###
thislist = [ "banana", "cherry"]
if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")
else :
  print("not available")

### change list
thislist = ["apple", "banana", "cherry"]
thislist[1] = "blackcurrant"
print(thislist) 

### to add

thislist = ["school", "book", "student"]
thislist.append("subject")
print(thislist)

#### to insert
thislist = ["apple", "banana", "cherry"]
thislist.insert(1, "orange")
print(thislist)

#### to remove
thislist = ["apple", "banana", "cherry", "banana", "kiwi"]
thislist.remove("banana")
print(thislist)

### loops
thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i]) 

####

thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1

### print alphabet

import string

for letter in string.ascii_lowercase:
 print(letter)


"""
###

"""
number = int(input("Enter a number: "))
for i in range(1, 13):
    print(number, "x", i, "=", number * i)

############################ divisible by 5

counter = 0
for i in range(1, 51):
    if i % 5 == 0:
        counter += 1
        print(counter)

############################## even number counter

count = 0

for i in range(1, 101):
    if i % 2 == 0:
        count += 1

print(count)

############################## add all even numbers

total = 0

for i in range(1, 101):
    if i % 2 == 0:
        total += i

print(total)

############################
name = "maria"

for text in name:
    print(text)


############################ factorial
number = int(input("Enter a number: "))

factorial = 1

for i in range(1, number + 1):
    factorial *= i

print(factorial)

#################################
for i in range(1, 6):
    print("*" * i)

################################
number = input("Enter a number: ")

count = 0

for digit in number:
    count += 1

print(count)



for i in range (1,6):
    print(i)


for m in range (4,1,-1):
    print(m)


for m in range (2):
    print("hello")

for i in range (2,11,2):
    print(i)

for p in range (1,7,2):
    print(p)

total = 0
for i in range (1,10):
    total = total + i
print (total)


#for i in range (1,13):
   # print (7, "x", i, "=", 7 * 1)

"""
for d in range (1,21):
    if d % 5 == 0:
        print (d)

###################

count = 0
for i in range (1,21):
    if i % 2 == 0:
        count += 1
print(count)

######################

total = 0
for i in range (1,21):
    if i % 2 == 0:
        total += i
print(total)

##################
name = "jacob"
for letter in name:
    print(letter)
      

