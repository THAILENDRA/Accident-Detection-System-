import cv2
import numpy as np
from detection import AccidentDetectionModel
from alert_system import get_laptop_location, send_accident_alert

model = AccidentDetectionModel("model.json", "model_weights.h5")
font = cv2.FONT_HERSHEY_SIMPLEX
alert_sent = False

def startapplication():
    global alert_sent
    video = cv2.VideoCapture('accident.mp4') 
    
    while True:
        ret, frame = video.read()
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        roi = cv2.resize(gray_frame, (250, 250))

        pred, prob = model.predict_accident(roi[np.newaxis, :, :])
        
        if(pred == "Accident"):
            prob_percent = (round(prob[0][0]*100, 2))
            
            
            if prob_percent >= 98 and not alert_sent:
                lat, lon = get_laptop_location()
                if lat and lon:
                    send_accident_alert(prob_percent, lat, lon)
                    alert_sent = True
            
            cv2.rectangle(frame, (0, 0), (280, 40), (0, 0, 0), -1)
            cv2.putText(frame, pred+" "+str(prob_percent), (20, 30), font, 1, (255, 255, 0), 2)
        else:
            alert_sent = False

        if cv2.waitKey(33) & 0xFF == ord('q'):
            return
        cv2.imshow('Video', frame)

if __name__ == "__main__":
    startapplication()
