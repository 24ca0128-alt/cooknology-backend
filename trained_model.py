import tensorflow as tf
from tensorflow.keras import layers, callbacks
import os

# --- 1. SETUP ---
dataset_path = '/Users/thurahtun/Desktop/project/python-recipe-app/food_dataset'
IMG_SIZE = (224, 224)
BATCH_SIZE = 32

print(f"Reading data from: {dataset_path}")

# --- 2. LOAD DATA ---
train_ds = tf.keras.utils.image_dataset_from_directory(
    directory=os.path.join(dataset_path, 'train'),
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    label_mode='categorical',
    shuffle=True
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    directory=os.path.join(dataset_path, 'valid'),
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    label_mode='categorical',
    shuffle=False
)

# 🔥 FIX: Get class names BEFORE prefetching
class_names = train_ds.class_names
print(f"Found {len(class_names)} classes.")

# Performance boost
train_ds = train_ds.prefetch(buffer_size=tf.data.AUTOTUNE)
val_ds = val_ds.prefetch(buffer_size=tf.data.AUTOTUNE)

# --- 3. BUILD MODEL ---
data_augmentation = tf.keras.Sequential([
    layers.RandomFlip("horizontal"),
    layers.RandomRotation(0.2),
    layers.RandomZoom(0.2),
])

base_model = tf.keras.applications.EfficientNetB0(
    include_top=False,
    weights='imagenet',
    input_shape=(224, 224, 3)
)
base_model.trainable = False

inputs = tf.keras.Input(shape=(224, 224, 3))
x = data_augmentation(inputs)
x = base_model(x, training=False)
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dropout(0.2)(x)
# Use the variable 'class_names' we saved earlier
outputs = layers.Dense(len(class_names), activation='softmax')(x)

model = tf.keras.Model(inputs, outputs)

# --- 4. COMPILE & TRAIN (PHASE 1) ---
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

checkpoint = callbacks.ModelCheckpoint(
    filepath='trained_model.h5',
    save_best_only=True,
    monitor='val_loss',
    mode='min',
    verbose=1
)

print("Starting Training (Phase 1)...")
history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=10,
    callbacks=[checkpoint]
)

# --- 5. FINE TUNING (PHASE 2 - The "Finest" Part) ---
print("\n Starting Fine-Tuning (Phase 2)...")
base_model.trainable = True
for layer in base_model.layers[:-20]:
    layer.trainable = False

model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=1e-5),
              loss='categorical_crossentropy',
              metrics=['accuracy'])

history_fine = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=10,
    callbacks=[checkpoint]
)

print("Model saved as 'trained_model.h5'")