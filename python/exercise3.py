##### strings manipulation ##lesson 11

maria = "upper and lower"
print(maria.upper())

##

customer = "Bob"
total = 12.0
print(f"Thank you, {customer}! Total: ₦{total:.2f}")

##

raw_order_list = "latte,espresso,mocha"
menu_display = ""

# 1. Split the comma-separated string into a List
items = raw_order_list.split(" ")

# 2. Join the List using a newline character (\n) as the separator
menu_display = "\n".join(items)

print(items)

##

sentence = "latte and espresso"
words = sentence.split(" and ")
print(words)
rejoined = " and ".join(words)
print(rejoined)




##### lesson 12
def order_drink(drink, size):
    
    print(f"Dispensing {size} {drink}")

order_drink("esperro", "large")

### hard coding
def print_label(name):
    print("Name on cup: " + name)

# Pass the data directly into the call
print_label("Alice")
print_label("Bob")




### lesson 13 == functions and parameters
def make_drink():
    # Use the parameter variables exactly as they are passed
    name = "alice"
    drink = "pepsi"

    print(f"Serving {drink} to {name}")


make_drink()

####  default parameters
def sprinkle_sugar(packets=1):
    print("Adding " + str(packets) + " sugar packets.")

sprinkle_sugar()
sprinkle_sugar(3)



#### lesson 14

