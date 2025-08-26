import RPi.GPIO as GPIO
import smtplib
from email.message import EmailMessage
import time

# === CONFIG ===
GPIO_PIN = 17
EMAIL_ADDRESS = 'windcannonh2detector@gmail.com'
EMAIL_PASSWORD = 'udke uceq ekif crme'
EMAIL_TO = 'ethan.aquino@flyzipline.com,vishnu.srinivas@flyzipline.com'
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587

# === STATE FLAG ===
alarm_triggered = False

def send_email():
    msg = EmailMessage()
    msg.set_content(f"ALERT: H2 gas detected in pink wind cannon! Check for battery fire!")
    msg['Subject'] = 'PWC POSSIBLE FIRE: H2 GAS DETECTED'
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = EMAIL_TO

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)
            print("Email sent.")
    except Exception as e:
        print("Failed to send email:", e)

def gpio_callback(channel):
    global alarm_triggered
    if not alarm_triggered and GPIO.input(GPIO_PIN):
        print(f"ALARM: GPIO {GPIO_PIN} is HIGH (latched). Sending email.")
        send_email()
        alarm_triggered = True

GPIO.setmode(GPIO.BCM)
GPIO.setup(GPIO_PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

GPIO.add_event_detect(GPIO_PIN, GPIO.RISING, callback=gpio_callback, bouncetime=200)

print(f"Monitoring GPIO {GPIO_PIN} for latched alarm signal...")

try:
    while True:
        # Check if alarm has been cleared
        if alarm_triggered and GPIO.input(GPIO_PIN) == GPIO.LOW:
            print("Alarm cleared. Ready to detect next event.")
            alarm_triggered = False
        time.sleep(0.5)
except KeyboardInterrupt:
    print("Exiting...")
finally:
    GPIO.cleanup()