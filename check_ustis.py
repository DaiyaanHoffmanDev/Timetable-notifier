import os
import webuntis
from dotenv import load_dotenv

# to access the env file for loggin
load_dotenv()

# fuction to log in to untis
s = webuntis.Session(
    server='eduvos-campus.webuntis.com',
    username=os.getenv("UNTIS_USER"),
    password=os.getenv("UNTIS_PASS"),
    school='eduvos-campus',
    useragent='ID_Finder'
)

try:
    s.login()
    print("Logged in")

    # prints everuything in the session
    print("session info")
    import pprint
    # internal directory of the session
    pprint.pprint(s.__dict__) 
    print()

    s.logout()

except Exception as e:
    print(f"didnt work {e}")