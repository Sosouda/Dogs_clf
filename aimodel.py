import pandas as pd
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input

data = pd.read_csv('dogs.csv')
print(data.head())
train_df = data[data['data set'] == 'train']
test_df = data[data['data set'] == 'test']

datagen = ImageDataGenerator(preprocessing_function=preprocess_input) #Расширяет размер выборки

train_generator = datagen.flow_from_dataframe(
    dataframe=train_df,
    directory="D:/DogClassifer/",
    x_col="filepaths",
    y_col="labels",
    target_size=(224, 224),
    batch_size=32,
    class_mode="sparse"
)

test_generator = datagen.flow_from_dataframe(
    dataframe=test_df,
    directory="D:/DogClassifer/",
    x_col="filepaths",
    y_col="labels",
    target_size=(224, 224),
    batch_size=32,
    class_mode="sparse"
)


print(train_generator.class_indices == test_generator.class_indices)
base_model = MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights='imagenet'
)
base_model.trainable = False

model = keras.Sequential([
    base_model,
    keras.layers.GlobalAveragePooling2D(),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(70, activation='softmax')
])
model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

history = model.fit(
    train_generator,
    epochs=10,
    validation_data=test_generator
)

model.save('dog_breed_classifier.keras')

plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label='Train Accuracy')
plt.plot(history.history['val_accuracy'], label='Val Accuracy')
plt.legend()
plt.title('Accuracy')

plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label='Train Loss')
plt.plot(history.history['val_loss'], label='Val Loss')
plt.legend()
plt.title('Loss')

plt.show()

