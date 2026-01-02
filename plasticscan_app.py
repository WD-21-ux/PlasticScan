import cv2
import os
import csv
import datetime
import winsound
from plastic_database import plastic_info

def start_app(username):
    os.makedirs("scans", exist_ok=True)

    cap = cv2.VideoCapture(0)
    detected_code = None
    confidence = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.putText(frame, "Hold recycling symbol | SPACE = Scan | ESC = Exit",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

        cv2.imshow("PlasticScan Camera", frame)
        key = cv2.waitKey(1)

        if key == 27:
            break

        if key == 32:
            detected_code = "1"   # DEMO detection
            confidence = 0.88
            winsound.Beep(1000, 300)
            save_result(frame, detected_code, confidence, username)
            show_result(detected_code, confidence)
            break

    cap.release()
    cv2.destroyAllWindows()

def save_result(frame, code, conf, user):
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    img_path = f"scans/{user}_{ts}.jpg"
    cv2.imwrite(img_path, frame)

    with open("scans/history.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([ts, user, code, conf, img_path])

def show_result(code, conf):
    info = plastic_info[code]

    print("\n♻ PLASTIC INFORMATION ♻")
    print("-----------------------")
    print("Plastic Code :", code)
    print("Type         :", info["type"])
    print("Recyclable   :", info["recycle"])
    print("Disposal     :", info["disposal"])
    print("Confidence   :", round(conf*100, 2), "%")
