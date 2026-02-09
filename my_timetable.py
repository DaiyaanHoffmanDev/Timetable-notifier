import os
import webuntis
import datetime
from dotenv import load_dotenv

# gets the info of user
load_dotenv()

s = webuntis.Session(
    server='eduvos-campus.webuntis.com',
    username=os.getenv("UNTIS_USER"),
    password=os.getenv("UNTIS_PASS"),
    school='eduvos-campus',
    useragent='EduvosBot'
)

try:
    s.login()
    
    # use id from untis
    my_id = 247989 
    
    # checkjing the timetable 
    target_date = datetime.date.today() + datetime.timedelta(days=1)
    
    timetable = s.timetable(student=my_id, start=target_date, end=target_date)

    print(f"schedule for{target_date}")
    if not timetable:
        print("No classes for tomorrw found")
    else:
        for period in timetable:
            # get subject name
            subj = ", ".join([sub.name for sub in period.subjects])
            # get time to strt and nd
            start = period.start.strftime('%H:%M')
            end = period.end.strftime('%H:%M')
            print(f"{start} - {end} {subj}")
    print()

    s.logout()

except Exception as e:
    print(f"didnt work {e}")