import cv2
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cap=cv2.VideoCapture(0)

if not cap.isOpened():
    print("error could not open webcam")
    cap=None

if cap is not None:
    print("Face tracking started. Press 'q' in the display window to quit.")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to capture frame. Exiting.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30,30))

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

        # Display people count
        cv2.putText(frame, f'People Count: {len(faces)}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (255, 0, 0), 2, cv2.LINE_AA)

        cv2.imshow('Face Tracking and Counting', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
else:
    print("Camera not available.")


if cap is not None:
    cap.release()
cv2.destroyAllWindows()
print("Finished.")