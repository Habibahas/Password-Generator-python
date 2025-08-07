import random
import string

length = int(input("""Welcome to the password generator!
Enter the total number of the characters in the password: """))

num_letters = int(input("Enter the numbers in the password: "))
num_digits = int(input("Enter the digits in the password: "))
num_punctuation = int(input("Enter the punctuation in the password: "))

if length != num_letters + num_digits + num_punctuation:
    print("The total number of characters is not equal to the sum of letters, digits, and punctuation.")
else:
   letters = string.ascii_letters
   digit = string.digits
   punctuation = string.punctuation 

   password_chars = ( 
       random.choices(letters,k=num_letters) +
       random.choices(digit,k=num_digits) +
       random.choices(punctuation,k=num_punctuation) )

   random.shuffle(password_chars)
   password = "".join(password_chars)
   print("Generated password:", password)
# Auto detect text files and perform LF normalization
* text=auto
