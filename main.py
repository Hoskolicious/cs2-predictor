import schedule
import time
import requests

def send_prediction():
    webhook_url = "https://discord.com/api/webhooks/1472382753369620656/ZffRMgdtTZR_FZk0tAA87qzGufxpEdJDIGtiZcRLyr3zAz9JUhL4I5UJlO_m_d-jnU0z"
    
    data = {
        "content": "🎯 CS2 Predictions for today:\n\nNaVi vs G2 - NaVi 65%\nFaZe vs Vitality - Vitality 58%"
    }
    
    requests.post(webhook_url, json=data)
    print("sent predictions")

# kör varje dag kl 09:00
schedule.every().day.at("09:00").do(send_prediction)

while True:
    schedule.run_pending()
    time.sleep(1)