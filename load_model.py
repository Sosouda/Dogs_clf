import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
import os

MODEL_PATH = 'dog_breed_classifier.keras'
TRAIN_DIR = "D:/DogClassifer/train/"
model = tf.keras.models.load_model(MODEL_PATH)
class_names = sorted(os.listdir(TRAIN_DIR))

def predict_breed(img_path):
    try:
        img = image.load_img(img_path, target_size=(224, 224))
        img_array = image.img_to_array(img)

        img_batch = np.expand_dims(img_array, axis=0)
        img_preprocessed = preprocess_input(img_batch)
        predictions = model.predict(img_preprocessed, verbose=0)

        class_idx = np.argmax(predictions[0])
        confidence = predictions[0][class_idx] * 100

        return class_names[class_idx], confidence
    except Exception as e:
        print(f"Ошибка при обработке файла: {e}")

