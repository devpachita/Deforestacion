
from keras.models import load_model
from keras.applications.mobilenet_v2 import preprocess_input
from keras.utils import img_to_array, load_img
from imutils import paths
import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix
import cv2

print("[INFO] loading network...")
model = load_model("models/model.keras")

IMG_SIZE = (224, 224)

def load_images_from_folder(folder, label):
    imagePaths = sorted(list(paths.list_images(folder)))
    data = []
    labels = []

    for imagePath in imagePaths:
        image = load_img(imagePath, target_size=IMG_SIZE)
        image = img_to_array(image)
        image = cv2.resize(image, (224, 224))
        image = preprocess_input(image)
        data.append(image)
        labels.append(label)

    return np.array(data), np.array(labels)


print("[INFO] loading test images...")

# 1 = Deforestation, 0 = Not-Deforestation
data_deforestation, labels_deforestation = load_images_from_folder("Test/deforestation", 1)
data_not_deforestation, labels_not_deforestation = load_images_from_folder("Test/not_deforestation", 0)

# Combine datasets
X_test = np.vstack([data_deforestation, data_not_deforestation])
y_test = np.hstack([labels_deforestation, labels_not_deforestation])

print("[INFO] predicting...")
preds = model.predict(X_test, batch_size=32)
print (preds)
y_pred=[]
# Convert probabilities to predicted classes
for i in range (0,len(y_test)):
    if (preds[i][0]>preds[i][1]):
        y_pred.append(1)
    else:
        y_pred.append(0)
#y_pred = np.argmax(preds, axis=1)

# Metrics
acc = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

TN, FP, FN, TP = cm.ravel()

TPR_deforestation = TP / (TP + FN)
TPR_Non_deforestation = TN / (TN + FP)

print("Confusion Matrix:")
print(cm)
print(f"TPR_deforestation: {TPR_deforestation:.4f}")
print(f"TPR_Non_deforestation: {TPR_Non_deforestation:.4f}")
print(f"Accuracy: {acc:.4f}")
