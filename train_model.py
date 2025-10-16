import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras import layers, models
import os

# ==============================
# 1. Check Dataset Folder
# ==============================
dataset_dir = 'Dataset'

print("Checking dataset directory...")
if not os.path.exists(dataset_dir):
    raise FileNotFoundError(f"❌ Dataset directory '{dataset_dir}' not found. Please check your folder path.")

print("✅ Dataset Directory Exists:", os.path.exists(dataset_dir))
print("📁 Subdirectories:", os.listdir(dataset_dir))


# ==============================
# 2. Load and Preprocess Data
# ==============================
datagen = ImageDataGenerator(
    rescale=1.0/255,
    validation_split=0.2
)

train_data = datagen.flow_from_directory(
    dataset_dir,
    target_size=(176, 176),
    batch_size=32,
    class_mode='categorical',
    subset='training'
)

val_data = datagen.flow_from_directory(
    dataset_dir,
    target_size=(176, 176),
    batch_size=32,
    class_mode='categorical',
    subset='validation'
)


# ==============================
# 3. Define CNN Model
# ==============================
model = models.Sequential([
    layers.Input(shape=(176, 176, 3)),  # ✅ Clean input layer
    layers.Conv2D(32, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),

    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),

    layers.Conv2D(128, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),

    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dropout(0.3),  # ✅ Added dropout to prevent overfitting
    layers.Dense(4, activation='softmax')  # ✅ Adjust number of classes if needed
])

# ==============================
# 4. Compile Model
# ==============================
model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

# ==============================
# 5. Train the Model
# ==============================
print("\n🚀 Starting Training...")
history = model.fit(
    train_data,
    validation_data=val_data,
    epochs=10
)

# ==============================
# 6. Save the Model
# ==============================
os.makedirs('models', exist_ok=True)
model_path = os.path.join('models', 'model.h5')

model.save(model_path)
print(f"\n✅ Model saved successfully at: {os.path.abspath(model_path)}")

# ==============================
# 7. Optional: Evaluate Model
# ==============================
loss, acc = model.evaluate(val_data)
print(f"\n📊 Validation Accuracy: {acc * 100:.2f}%")
print(f"📉 Validation Loss: {loss:.4f}")
