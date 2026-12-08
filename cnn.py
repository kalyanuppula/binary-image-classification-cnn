import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# 1. Data Preprocessing & Augmentation
train_datagen = ImageDataGenerator(
    rescale=1./255,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True
)

test_datagen = ImageDataGenerator(rescale=1./255)

training_set = train_datagen.flow_from_directory(
    'dataset/training_set',
    target_size=(64, 64),
    batch_size=32,
    class_mode='binary'
)

test_set = test_datagen.flow_from_directory(
    'dataset/test_set',
    target_size=(64, 64),
    batch_size=32,
    class_mode='binary'
)

# 2. Building the CNN Model
cnn = Sequential([
    # First Convolutional Layer
    Conv2D(filters=32, kernel_size=3, activation='relu', input_shape=[64, 64, 3]),
    MaxPooling2D(pool_size=2, strides=2),
    
    # Second Convolutional Layer
    Conv2D(filters=32, kernel_size=3, activation='relu'),
    MaxPooling2D(pool_size=2, strides=2),
    
    # Flattening
    Flatten(),
    
    # Full Connection
    Dense(units=128, activation='relu'),
    Dropout(0.5),
    
    # Output Layer (Use 'sigmoid' for 2 classes, 'softmax' for 3+ classes)
    Dense(units=1, activation='sigmoid')
])

# 3. Compiling the CNN
cnn.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# 4. Training the Model
history = cnn.fit(
    x=training_set,
    validation_data=test_set,
    epochs=25
)

# 5. Save the trained model
cnn.save('image_classifier_cnn.keras')