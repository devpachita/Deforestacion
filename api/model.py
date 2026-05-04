import numpy as np
from tensorflow.keras.models import load_model
from PIL import Image
import io

# Cargar modelo una sola vez (optimizado)
model = load_model("models/model.keras")

IMG_SIZE = 224  # AJUSTA ESTO A TU MODELO

def preprocess_image(image_bytes):
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    image = image.resize((IMG_SIZE, IMG_SIZE))
    
    img_array = np.array(image) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    return img_array

def predict(image_bytes):
    processed = preprocess_image(image_bytes)
    prediction = model.predict(processed)[0][0]

    return {
        "percentage": float(prediction * 100),
        "label": "Deforestación" if prediction > 0.5 else "No Deforestación"
    }