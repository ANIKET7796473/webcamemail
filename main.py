import cv2
import time
import os
from emailing import send_email

# Create images folder if it doesn't exist
if not os.path.exists("images"):
    os.makedirs("images")

video = cv2.VideoCapture(0)
time.sleep(1)
first_frame = None
status_list = []
image_counter = 0  # for naming saved images

while True:
    status = 0
    check, frame = video.read()

    if not check:
        print("Failed to capture frame")
        break

    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray_frame_gav = cv2.GaussianBlur(gray_frame, (5, 5), 0)

    if first_frame is None:
        first_frame = gray_frame_gav
        continue

    delta_frame = cv2.absdiff(first_frame, gray_frame_gav)
    thresh_frame = cv2.threshold(delta_frame, 10, 255, cv2.THRESH_BINARY)[1]
    dil_frame = cv2.dilate(thresh_frame, None, iterations=2)

    contours, _ = cv2.findContours(dil_frame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        if cv2.contourArea(contour) < 5000:
            continue
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
        status = 1

        # Save image when motion is detected
        image_counter += 1
        image_path = f"images/motion_{image_counter}_{int(time.time())}.png"
        cv2.imwrite(image_path, frame)
        print(f"Image saved: {image_path}")

    status_list.append(status)
    status_list = status_list[-2:]

    # Send email when object leaves frame
    if len(status_list) == 2 and status_list[0] == 1 and status_list[1] == 0:
        send_email()

    # Show all windows
    cv2.imshow('Gray Frame', gray_frame_gav)
    cv2.imshow('Delta Frame', delta_frame)
    cv2.imshow('Threshold Frame', thresh_frame)
    cv2.imshow('Dilated Frame', dil_frame)
    cv2.imshow('Final Frame', frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

video.release()
cv2.destroyAllWindows()
