miracle, esther, favour = "blue", "green", "red" 
print(miracle)
print(esther)
print(favour)
##
book = pencil = ruler = "white"
print(book)
print(pencil)
print(ruler)
##
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)
##


x = 1
print(type(x))

###range
p = range(10)
print(type(p))

##list
x = ["apple", "banana", "cherry"]
print(x)
print(type(x)) 

###tuple
x = ("apple", "banana", "cherry")
print(x)
print(type(x)) 

#### data type conversion

#convert from int to float:
x = float(1)

#convert from float to int:
y = int(2.8)

#convert from int to complex:
z = complex(1)

print(type(x))
print(type(y))
print(type(z))

##### strings
a = "HEllo, World!"
print(a[1])


##### strings loops
for x in "banana":
  print(x)


#### strings length
a = "Hello, World!"
print(len(a))


#### check string
txt = "The best things in life are free!"
print("free" in txt)
### u can add if statement
txt = "The best things in life are free!"
if "free" in txt:
    print("Yes, 'free' is present.")


####  check if NOT
txt = "The best things in life are free!"
print("expensive" not in txt)
### if statement
txt = "The best things in life are free!"
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")

### strip spaces
a = " Hello, World! "
print(a.strip())

### replace letters
a = "Hello, World!"
print(a.replace("H", "o"))

#### split string
a = "Hello, World!"
b = a.split(",")
print(b)

#### 
r = range(0, 10, 2)
print(list(r))
print(6 in r)
print(7 in r)

####
r = range(0, 10, 2)
print(list(r))
print(len(r))

### arrays
cars = ["Ford", "Volvo", "BMW"]
x = cars[0]
print(x)

### appending
cars = ["Ford", "Volvo", "BMW"]
cars.append("Honda")
print(cars)

###### match case
day = 4
match day:
  case 1:
    print("Monday")
  case 2:
    print("Tuesday")
  case 3:
    print("Wednesday")
  case 4:
    print("Thursday")
  case 5:
    print("Friday")
  case 6:
    print("Saturday")
  case 7:
    print("Sunday")

### default case
day = 4
match day:
  case 6:
    print("Today is Saturday")
  case 7:
    print("Today is Sunday")
  case _:
    print("Looking forward to the Weekend")