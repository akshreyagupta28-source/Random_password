import random
import string

pass_len = int(input("Enter the length of password you want: "))

charvalues = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(pass_len):
    password += random.choice(charvalues)

print("Your random password is: " + password)


"""this will provide u the random password of n length """
