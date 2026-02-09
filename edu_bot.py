import os
import webuntis
import datetime
import pytz
import requests
import time
from dotenv import load_dotenv

# Load your credentials from the .env file
load_dotenv()

# timezone 
SA_TIME = pytz.timezone('Africa/Johannesburg')

def send_whatsapp_msg(message):
    phone = os.getenv("WHATSAPP_PHONE")
    api_key = os.getenv("WHATSAPP_API_KEY")
    
    # URL sending the message
    safe_message = message.replace(" ", "%20").replace("\n", "%0A")
    
    url = f"https://api.callmebot.com/whatsapp.php?phone={phone}&text={safe_message}&apikey={api_key}"
    
    response = requests.get(url)
    if response.status_code == 200:
        print("message sent")
    else:
        print(f"failed {response.status_code}")

def run_bot():
    # start webuntis sesh
    s = webuntis.Session(
        server='eduvos-campus.webuntis.com',
        username=os.getenv("UNTIS_USER"),
        password=os.getenv("UNTIS_PASS"),
        school='eduvos-campus',
        useragent='EduvosBot'
    )

    try:
        s.login()
        print("logged into edu")

        my_id = 247989 
        target_date = datetime.date.today() + datetime.timedelta(days=1)
        timetable = s.timetable(student=my_id, start=target_date, end=target_date)

        print(f"Processing {len(timetable)} periods for {target_date}...")

        # hold online list
        online_list = []

        for period in timetable:
            subj_name = ", ".join([sub.name for sub in period.subjects])

            if "(OL)" in subj_name:
                start_t = period.start.strftime('%H:%M')
                online_list.append(f"⏰ {start_t} - {subj_name}")

        # check if anything else
        if online_list:
            #message sent to whatsapp
            summary_text = f" online class Date: {target_date}" + ".join(online_list) + ""stay home "
            send_whatsapp_msg(summary_text)
        else:
            print("zero classes found 2morrow")

        s.logout()
        print("logged out of eduvos")

    except Exception as e:
        print(f"didnt work {e}")

if __name__ == "__main__":
    run_bot()