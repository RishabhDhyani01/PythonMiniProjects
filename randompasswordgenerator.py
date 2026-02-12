import random as r
import string as s

pass_len = 12
data = s.ascii_letters + s.digits + s.punctuation

password = ""
for i in range(pass_len):
    password += r.choice(data)

print("Your random password is :",password)