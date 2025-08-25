# Quick script to generate a random password

import secrets
import string
import sys

# get nuumber passed to script

if len(sys.argv) == 2:
    length = int(sys.argv[1])
else:
    length = 16

chars = string.ascii_letters + string.digits + string.punctuation
password = ''.join(secrets.choice(chars) for _ in range(length))
print(password)