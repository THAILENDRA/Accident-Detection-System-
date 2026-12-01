import smtplib
import geocoder
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime


SENDER_EMAIL = ""
SENDER_PASSWORD = ""
RECEIVER_EMAIL = ""

def get_laptop_location():
    """Get laptop location using IP-based geolocation"""
    try:
        location = geocoder.ip('me')
        if location.latlng:
            return location.latlng[0], location.latlng[1]
    except Exception as e:
        print(f"Location error: {e}")
    return None, None

def send_accident_alert(accident_percentage, latitude, longitude):
    """Send email alert with accident details and location"""
    try:
        message = MIMEMultipart()
        message["From"] = SENDER_EMAIL
        message["To"] = RECEIVER_EMAIL
        message["Subject"] = f"⚠️ ACCIDENT DETECTED - {accident_percentage:.2f}%"
        
        body = f"""
        🚨 ACCIDENT ALERT 🚨
        
        Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        Accident Probability: {accident_percentage:.2f}%
        
        Location Coordinates:
        Latitude: {latitude}
        Longitude: {longitude}
        
        Google Maps: https://www.google.com/maps?q={latitude},{longitude}
        
        This is an automated alert from Accident Detection System.
        """
        
        message.attach(MIMEText(body, "plain"))
        
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(message)
        
        print(f"✓ Alert sent successfully to {RECEIVER_EMAIL}")
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False
