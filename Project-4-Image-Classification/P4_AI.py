#Project 4: Image Classification using a pre trained MobileNetV2 model.

#importing numpy as python lists work slower comparatively.
import numpy as np

from tensorflow.keras.applications.mobilenet_v2 import (
    MobileNetV2,
    preprocess_input,
    decode_predictions
)

from tensorflow.keras.preprocessing import image

print("Loading MobileNetV2 Model...")

# Load the pre-trained MobileNetV2 model
model = MobileNetV2(weights="imagenet")

print("Model Loaded Successfully!")

# Image path
image_path = r"C:\Users\naish\OneDrive\Pictures\flower.jpg"

# Load the image and resize it to 224 x 224 pixels
img = image.load_img(image_path, target_size=(224, 224))

# Convert the image into a NumPy array
img_array = image.img_to_array(img)

# Add a batch dimension
img_array = np.expand_dims(img_array, axis=0)

# Preprocess the image
img_array = preprocess_input(img_array)

# Predict the image class
predictions = model.predict(img_array)

# Decode the prediction
result = decode_predictions(predictions, top=1)[0][0]

print()
print("Prediction Result")
print("Predicted Object :", result[1].replace("_", " ").title())
print("Confidence Score :", round(result[2] * 100, 2), "%")
print("")
print("Image Classification Completed Successfully!")