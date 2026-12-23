#exercise1

name = "Alexander"
age = 30
height = 1.74
has_coded_before = True

print(name)
print(type(name))
print(age)
print(type(age))
print(height)
print(type(height))
print(has_coded_before)
print(type(has_coded_before))


#exercise 2

wallet = 50
wallet = wallet - 6
wallet = wallet - 9
print(wallet)
print(wallet // 6)
print(wallet % 6)

#exercise 3

# guess: True
print(10 > 3)

# guess: True
print(10 == 10.0)

# guess: False
print("10" == 10)

# guess: False
print(7 != 7)

# guess: True
print(3 >= 3)

# guess: True
print(5 % 2 == 1)


#exercise 4

number = int(input("Enter a whole number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")


#exercise 5

score = int(input("Enter a score from 0 to 100: "))
if score >= 91 and score <= 100:
    print("A")
elif score >= 81 and score <= 90:
    print("B")
elif score >= 71 and score <= 80:
    print("C")
elif score >= 61 and score <= 70:
    print("D")
elif score >= 51 and score <= 60:
    print("E")
else:
    print("F")


#exercise 6

km = int(input("Enter the ride distance in km: "))
fare = 3.0
if km > 2:
    extra_km = km - 2
    fare = fare + extra_km * 1.5
print(fare)


#exercise 7

temperature = int(input("Enter the temperature in Celsius: "))
is_raining = input("Is it raining? (yes or no): ")

if temperature <= 10:
    if is_raining == "yes":
        print("Wear a warm coat and take an umbrella")
    else:
        print("Wear a warm coat")
elif temperature <= 20:
    if is_raining == "yes":
        print("Wear a light jacket and take an umbrella")
    else:
        print("Wear a light jacket")
else:
    if is_raining == "yes":
        print("Wear a t-shirt and take an umbrella")
    else:
        print("Wear a t-shirt")

