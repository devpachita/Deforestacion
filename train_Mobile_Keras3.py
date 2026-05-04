# python train_Mobile_Keras3.py --dataset Train

# version_nueva.py
# Compatible with Keras 3
print("Inicio")
import os
import time
import numpy as np
import matplotlib.pyplot as plt
from imutils import paths
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelBinarizer
from sklearn.metrics import classification_report
print("Por aqui voy")
import keras
from keras import layers
from keras import models
from keras.applications import MobileNetV2
from keras.applications.mobilenet_v2 import preprocess_input
from keras.utils import load_img, img_to_array, to_categorical
from keras.optimizers import Adam
#from keras.callbacks import EarlyStopping, ReduceLROnPlateau
print("Importe Keras")
import cv2

# ----------------------------
# 1️⃣ Load images
# ----------------------------

print("[INFO] Loading images...")
data = []
labels = []

#start = time.time()

image_paths = sorted(list(paths.list_images("Train")))

for imagePath in image_paths:
    image = keras.utils.load_img(imagePath)
    image = img_to_array(image)

    # Resize BEFORE preprocess
    image = cv2.resize(image, (224, 224))
    image = preprocess_input(image)

    label = imagePath.split(os.path.sep)[-2]

    data.append(image)
    labels.append(label)

data = np.array(data, dtype="float32")
labels = np.array(labels)

print("Data shape:", data.shape)
print("Labels shape:", labels.shape)

# ----------------------------
# 2️⃣ Train / Test split
# ----------------------------

(trainX, testX, trainY, testY) = train_test_split(
    data, labels, test_size=0.1, stratify=labels, random_state=42
)

lb = LabelBinarizer()
trainY = lb.fit_transform(trainY)
testY = lb.transform(testY)
trainY=keras.utils.to_categorical(trainY,2)
testY=keras.utils.to_categorical(testY,2)

# ----------------------------
# 3️⃣ MobileNetV2 Model
# ----------------------------

print("[INFO] Preparing model...")

baseModel = MobileNetV2(
    weights="imagenet",
    include_top=False,
    input_shape=(224, 224, 3)
)

# Freeze base model
baseModel.trainable = False

# Head
x = baseModel.output
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dense(256, activation="relu")(x)
x = layers.Dropout(0.5)(x)
outputs = layers.Dense(2, activation="softmax")(x)

model = models.Model(inputs=baseModel.input, outputs=outputs)

# ----------------------------
# 4️⃣ Compile
# ----------------------------
lr=0.0005
#optimizer = Adam(learning_rate=1e-4)
optimizer = Adam(learning_rate=lr)

model.compile(
    optimizer=optimizer,
    loss="binary_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# ----------------------------
# 5️⃣ Callbacks
# ----------------------------

# callbacks = [
#     EarlyStopping(monitor="val_loss", patience=5, restore_best_weights=True),
#     ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=3)
# ]

# ----------------------------
# 6️⃣ Training
# ----------------------------

EPOCHS = 30
BS = 16

print("[INFO] Training...")

history = model.fit(
    trainX, trainY,
    validation_data=(testX, testY),
    epochs=EPOCHS,
    batch_size=BS)
    #callbacks=callbacks
#)

# ----------------------------
# 7️⃣ Evaluation
# ----------------------------

print("[INFO] Evaluating...")

predictions = model.predict(testX)
predictions = (predictions > 0.5).astype("int32")

print(classification_report(testY, predictions, target_names=lb.classes_))

# ----------------------------
# 8️⃣ Save model
# ----------------------------

os.makedirs("output", exist_ok=True)
model.save("output/model.keras")

# ----------------------------
# 9️⃣ Plot results
# ----------------------------

plt.style.use("ggplot")
plt.figure()
plt.plot(history.history["loss"], label="train_loss")
plt.plot(history.history["val_loss"], label="val_loss")
plt.plot(history.history["accuracy"], label="train_acc")
plt.plot(history.history["val_accuracy"], label="val_acc")
plt.title("Training Loss and Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Loss/Accuracy")
plt.legend()
plt.savefig("output/plot.png")

#end = time.time()
#print("Execution time:", end - start)
