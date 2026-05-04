
# USAGE
# python detect_image_k3.py --image examples/image1.jpg
# import the necessary packages
import argparse
import numpy as np
import cv2
from keras.models import load_model
from keras.applications.mobilenet_v2 import preprocess_input

# -----------------------------
# Argument Parser
# -----------------------------
ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True,
    help="path to input image")
ap.add_argument("-m", "--model", type=str,
    default="output/model.keras",
    help="path to trained Keras 3 model (.keras)")
args = vars(ap.parse_args())

# -----------------------------
# Load Model
# -----------------------------
print("[INFO] loading model...")
model = load_model(args["model"])

# -----------------------------
# Load and preprocess image
# -----------------------------
image = cv2.imread(args["image"])

if image is None:
    raise ValueError("Image not found. Check the path.")

orig = image.copy()

# Convert BGR (OpenCV) → RGB
#image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Resize FIRST (important)
image = cv2.resize(image, (224, 224))

# Convert to float32 array
image = image.astype("float32")

# Preprocess for MobileNetV2
image = preprocess_input(image)

# Expand dimensions to match model input
image = np.expand_dims(image, axis=0)

# -----------------------------
# Prediction
# -----------------------------
print("[INFO] predicting...")
preds = model.predict(image)


# If model has 2 neurons with softmax
# class_idx=0
# if (preds[0][0]>preds[0][1]):
#     class_idx=1
#     confidence=preds[0][0]
# else:
#     confidence=preds[0][1]
class_idx = np.argmax(preds, axis=1)[0]
confidence = preds[0][class_idx]

classes = ["Deforestation", "Not-Deforestation"]
label = classes[class_idx]

color = (0, 0, 255) if label == "Deforestation" else (0, 255, 0)

print(f"Prediction: {label} ({confidence*100:.2f}%)")

# -----------------------------
# Draw result on image
# -----------------------------
output_label = f"{label}: {confidence*100:.2f}%"

cv2.putText(orig, output_label, (0, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5, color, 2)

cv2.imshow("Output", orig)
cv2.waitKey(0)
cv2.destroyAllWindows()