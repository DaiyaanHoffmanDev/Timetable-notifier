import os
from dotenv import load_dotenv

load_dotenv() 

# password and username
user = os.getenv("UNTIS_USER")
password = os.getenv("UNTIS_PASS")

# see if works
print(f"I found the user: {user}")