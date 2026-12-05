import requests
import time
import os

TOKEN = os.environ.get("TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

MESSAGE = """⚠️⚠️⚠️
اهلا بيك في Goddess Luna Goon Community 😵‍💫🕎

سيب كرامتك ورجولتك بره قبل ما تدخل اي جروب من جروباتي 🤤🤏

Goon World 😵‍💫🕎
https://t.me/+-7BlUhqsL7BmM2Jh

Goon Land 😵‍💫🕎
https://t.me/+oVkvWk6G82ZhNTU0

Dirty Zone 😵‍💫🕎
https://t.me/+AL9kV0hXZMs5NWMx

SIN كفار 😵‍💫🕎
https://t.me/+wTKBGip-79g4OWVh

Owner 😵‍💫🕎
@GoddessLuna666"""

def send_welcome():
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": MESSAGE
    }
    try:
        response = requests.post(url, data=data, timeout=15)
        if response.status_code == 200:
            print("✅ تم إرسال الرسالة")
        else:
            print("❌ خطأ:", response.text)
    except Exception as e:
        print("❌ خطأ:", e)

print("🚀 البوت بدأ...")
while True:
    send_welcome()
    time.sleep(600)
