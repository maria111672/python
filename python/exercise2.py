first = 5
second = 7
third = 9
average_value = (first + second + third) / 3
print(average_value)

##

def area_of_circle(r):
    pi = 3.14
    result = pi * r * r
    return result


area = area_of_circle(5)
print(area)

# def introduction(name, age, weight, height):
name = "esther"
age = 29
weight =  54
height = 2.2 
full_intro = f"my name is {name}, i am {age} years old, i weigh {weight} kilograms, and i am {height:.2f} meters tall"
print(full_intro)

###

def main():
    health = 10
    armor = 5
    add_armor(health, armor)


def add_armor(h, a):
    new_health = h + a
    print_health(new_health)


def print_health(new_health):
    print(f"The player now has {new_health} health")


# call entrypoint at the end
main()

###

def my_func():
    print("I do nothing")
    return None

def my_func():
    print("I do nothing")
    return

def my_func():
    print("I do nothing")

my_func()

##

def solution(celcius):
    celcius = float(celcius)
    fahrenheit = (celcius *9/5) + 5
    return round(fahrenheit)
print(solution(50))


##### default parameters
def get_greeting(email, name="there"):
    print("Hello", name + ", welcome! You've registered your email:", email)

get_greeting("lane@example.com")

match =("messi", "neymar", "ronaldo")
Top1 = ""
Top2 = ""
Top3 = ""
Top1,Top2,Top3 = match
print(Top1,Top2,Top3)
