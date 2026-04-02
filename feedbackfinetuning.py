
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
import pandas as pd

datagen = ImageDataGenerator(
    preprocessing_function=preprocess_input,
    horizontal_flip=True,
    zoom_range=0.1
)
tune_df = pd.read_csv('feedback.csv')
print(tune_df.head())
orig_classes = ["Afghan","African Wild Dog","Airedale","American Hairless","American Spaniel",
                "Basenji","Basset","Beagle","Bearded Collie","Bermaise","Bichon Frise","Blenheim","Bloodhound",
                "Bluetick","Border Collie","Borzoi","Boston Terrier","Boxer","Bull Mastiff","Bull Terrier","Bulldog",
                "Cairn","Chihuahua","Chinese Crested","Chow","Clumber","Cockapoo","Cocker","Collie","Corgi","Coyote",
                "Dalmation","Dhole","Dingo","Doberman","Elk Hound","French Bulldog","German Sheperd","Golden Retriever",
                "Great Dane","Great Perenees","Greyhound","Groenendael","Irish Spaniel","Irish Wolfhound",
                "Japanese Spaniel","Komondor","Labradoodle","Labrador","Lhasa","Malinois","Maltese","Mex Hairless",
                "Newfoundland","Pekinese","Pit Bull","Pomeranian","Poodle","Pug","Rhodesian","Rottweiler",
                "Saint Bernard","Schnauzer","Scotch Terrier","Shar_Pei","Shiba Inu","Shih-Tzu","Siberian Husky",
                "Vizsla","Yorkie"]
feedback_data_generator = datagen.flow_from_dataframe(
    dataframe=tune_df,
    directory=None,
    x_col="dog_pic",
    y_col="breed_name",
    classes= orig_classes,
    target_size=(224, 224),
    batch_size=8,
    horizontal_flip=True,
    class_mode="sparse"
)
print(feedback_data_generator.class_indices)
model = keras.models.load_model('dog_breed_classifier.keras')

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.0001),
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

history = model.fit(
    feedback_data_generator,
    epochs=5
)
#model.save('dog_breed_classifier_updated.keras')
