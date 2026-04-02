import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
import pandas as pd
import os

MODEL_PATH = 'dog_breed_classifier.keras'
CSV_PATH = 'dogs.csv'
TEST_DIR = 'D:/DogClassifer/test/'
TRAIN_DIR = "D:/DogClassifer/train/"
IMAGE_TO_PREDICT = 'x_1bfe8ccb.jpg'
model = tf.keras.models.load_model(MODEL_PATH)

data = pd.read_csv(CSV_PATH)
class_names = sorted(os.listdir(TRAIN_DIR))

#проверяет все фото в папке и печатет только ошибки
def evaluate_test_folders(test_path):
    for breed_folder in os.listdir(test_path):
        folder_path = os.path.join(test_path, breed_folder)
        print(f'"{breed_folder}",')
        if os.path.isdir(folder_path):


            images_in_folder = [f for f in os.listdir(folder_path) if f.lower().endswith(('png', 'jpg', 'jpeg'))]

            for i, img_name in enumerate(images_in_folder, 1):
                img_full_path = os.path.join(folder_path, img_name)

                img = image.load_img(img_full_path, target_size=(224, 224))
                x = image.img_to_array(img)
                x = np.expand_dims(x, axis=0)
                x = preprocess_input(x)

                preds = model.predict(x, verbose=0)
                idx = np.argmax(preds[0])
                confidence = preds[0][idx] * 100

                predicted_breed = class_names[idx]
                if predicted_breed != breed_folder:
                    print(f"\nНазвание папки: {breed_folder}")
                    print("-" * 30)
                    print(f"{i}. {predicted_breed}, {confidence:.2f}%")

#предсказывает породу 1 изображения
def predict_breed(img_path):
    try:
        img = image.load_img(img_path, target_size=(224, 224))
        img_array = image.img_to_array(img)

        img_batch = np.expand_dims(img_array, axis=0)
        img_preprocessed = preprocess_input(img_batch)

        predictions = model.predict(img_preprocessed, verbose=0)

        class_idx = np.argmax(predictions[0])
        confidence = predictions[0][class_idx] * 100

        print("-" * 30)
        print(f"Файл: {img_path}")
        print(f"Предсказанная порода: {class_names[class_idx]}")
        print(f"Уверенность: {confidence:.2f}%")
        print("-" * 30)

    except Exception as e:
        print(f"Ошибка при обработке файла: {e}")



predict_breed(IMAGE_TO_PREDICT)
evaluate_test_folders(TEST_DIR)