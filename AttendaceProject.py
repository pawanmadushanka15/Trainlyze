import cv2
import numpy as np
import face_recognition
import os
from datetime import datetime

path = 'ImageAttendance'
images = []
classNames = []
myList = os.listdir(path)
print(myList)
for cl in myList:
    curImg = cv2.imread(f'{path}/{cl}')
    if curImg is None:
        continue
    rgbImg = cv2.cvtColor(curImg, cv2.COLOR_BGR2RGB)
    encodings = face_recognition.face_encodings(rgbImg)
    if not encodings:
        print(f'Warning: No face found in {cl}, skipping.')
        continue
    images.append(encodings[0])
    classNames.append(os.path.splitext(cl)[0])
print(classNames)

encodeListKnown = images
print('Encoding Complete')


def markAttendance(name, filename='attendance.csv'):
    """Append a recognized person's name and timestamp to the attendance CSV if not already logged."""
    if not os.path.exists(filename):
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('Name,Time\n')

    with open(filename, 'r+', encoding='utf-8') as f:
        myDataList = f.readlines()
        nameList = [line.split(',')[0].strip() for line in myDataList if line.strip()]
        if name not in nameList:
            now = datetime.now()
            dtString = now.strftime('%H:%M:%S')
            prefix = '' if (not myDataList or myDataList[-1].endswith('\n')) else '\n'
            f.write(f'{prefix}{name},{dtString}\n')


cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    if not success or img is None:
        break

    imgS = cv2.resize(img, (0, 0), None, 0.25, 0.25)
    imgS = cv2.cvtColor(imgS, cv2.COLOR_BGR2RGB)

    faceCurFrame = face_recognition.face_locations(imgS)
    encodeCurFrame = face_recognition.face_encodings(imgS, faceCurFrame)

    for encodeFace, faceLoc in zip(encodeCurFrame, faceCurFrame):
        matches = face_recognition.compare_faces(encodeListKnown, encodeFace)
        faceDis = face_recognition.face_distance(encodeListKnown, encodeFace)
        matchIndex = np.argmin(faceDis) if len(faceDis) > 0 else None

        if matchIndex is not None and matches[matchIndex]:
            name = classNames[matchIndex].upper()
            color = (0, 255, 0)  # Green for Known
            markAttendance(name)
        else:
            name = 'Unknown'
            color = (0, 0, 255)  # Red for Unknown

        y1, x2, y2, x1 = [coord * 4 for coord in faceLoc]
        cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
        cv2.rectangle(img, (x1, y2 - 35), (x2, y2), color, cv2.FILLED)
        cv2.putText(img, name, (x1 + 6, y2 - 6), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.imshow('webcam', img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

