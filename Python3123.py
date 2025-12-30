secret_number = 777

print(
"""
I'm thinking of a number.
Enter an integer number
and guess what number I've
picked for you.
So, what is the secret number?
"""
)

user_number = int(input("Enter a number: "))

while user_number != secret_number:
    print("Ha! You're stuck in my loop!")
    user_number = int(input("Enter a number again: "))

print("Well done, muggle! You are free now.")
15