import cv2
import os


# Get the exact directory where this script is located
base_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(base_dir, 'photo.png')

# Load the imsage
image = cv2.imread(image_path)
if image is None: 
    raise FileNotFoundError(f"Could not load image at {image_path}")

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#Load the face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"    
)

# Detect faces
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

# Draw rectangles around faces
for (x, y, w, h) in faces:
    cv2.rectangle(image, (x,y), (x + w, y + h), (0, 255, 0), 2)

# Show result
cv2.imshow("Detected Faces", image)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(f"Faces detected: {len(faces)}")