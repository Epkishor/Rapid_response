import io
from functools import lru_cache

import numpy as np
import tensorflow as tf
from PIL import Image

from config import MODEL_PATH

CLASS_NAMES = ["accident", "no_accident"]
IMAGE_SIZE = (224, 224)
ALERT_THRESHOLD = 0.80


@lru_cache(maxsize=1)
def load_accident_model():
    return tf.keras.models.load_model(
        MODEL_PATH,
        custom_objects={
            "preprocess_input": tf.keras.applications.mobilenet_v2.preprocess_input
        },
        compile=False,
    )


def prepare_image(image_bytes: bytes):
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    image = image.resize(IMAGE_SIZE)
    image_array = np.array(image)
    return np.expand_dims(image_array, axis=0)


def predict_accident(image_bytes: bytes):
    model = load_accident_model()
    image_array = prepare_image(image_bytes)
    prediction = model.predict(image_array)

    predicted_index = int(np.argmax(prediction[0]))
    confidence = float(prediction[0][predicted_index])
    predicted_class = CLASS_NAMES[predicted_index]

    return {
        "prediction": predicted_class,
        "confidence": confidence,
        "alert_required": predicted_class == "accident" and confidence >= ALERT_THRESHOLD,
        "raw_output": prediction[0].tolist(),
    }
