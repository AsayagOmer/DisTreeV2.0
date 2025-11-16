
import tkinter as tk
from tkinter import filedialog
from PIL import ImageTk, Image
import tensorflow as tf
from keras.src.utils import load_img, img_to_array
import numpy as np

# Load the pre-trained model
model = tf.keras.models.load_model('C:\\Users\\omera\\PycharmProjects\\DisTree2\\OrangeMobileNetV2.h5', compile=False)

# Define the class indices
class_indices = {0: 'black spot', 1: 'canker', 2: 'fresh', 3: 'greening disease'}

def output(image_path, class_indices):
    # Load and preprocess the image
    img = load_img(image_path, target_size=(224, 224, 3))
    img_array = img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Use the model to predict the class probabilities of the input image
    class_probabilities = model.predict(img_array)[0]

    # Convert the class probabilities to a class label
    predicted_class_index = np.argmax(class_probabilities)
    predicted_class = class_indices[predicted_class_index]

    print('Predicted class:', predicted_class)
    return predicted_class

def browse_image():
    global img
    global canvas
    global prediction_label

    # Open a file dialog to select an image file
    filename = filedialog.askopenfilename(initialdir="/", title="Select Image",
                                          filetypes=(("Image Files", "*.jpg *.jpeg *.png"),))
    if filename:
        img = Image.open(filename)
        img = img.resize((500, 500))  # Adjust the size of the displayed image
        img = ImageTk.PhotoImage(img)
        canvas.image = img  # Save reference to keep the image object alive
        canvas.create_image(0, 0, anchor="nw", image=img)
        prediction_label.config(text="Result: " + output(filename, class_indices))

def reset_image():
    canvas.delete("all")
    prediction_label.config(text="Result: ")

def exit_prediction_window():
    prediction_window.destroy()

def open_prediction_window():
    global prediction_window
    global canvas
    global prediction_label
    global img

    start_window.destroy()  # Close the start window
    prediction_window = tk.Tk()
    prediction_window.geometry("750x800")  # determines the size of the window
    prediction_window.title("Orange Disease Recognition - Result Window")  # add title to the window

    lblNum = tk.Label(prediction_window, text="Please upload picture of orange fruit:", height=2, font=("Arial", 22))
    lblNum.pack(side="top")

    browse_button = tk.Button(prediction_window, text="Upload", command=browse_image, width=10, font=("Arial", 15))
    browse_button.pack(pady=10)  # Increase the vertical spacing

    reset_button = tk.Button(prediction_window, text="Reset", command=reset_image, width=10, fg='red',
                             font=("Arial", 15))
    reset_button.pack(pady=10)  # Increase the vertical spacing

    canvas = tk.Canvas(prediction_window, width=500, height=500)  # Adjust the canvas size
    canvas.pack()

    prediction_label = tk.Label(prediction_window, text="Result: ", font=("Arial", 15))
    prediction_label.pack()

    exit_button = tk.Button(prediction_window, text="Exit", command=exit_prediction_window, width=10,
                            font=("Arial", 15), bg='red')
    exit_button.pack(pady=10)

    prediction_window.mainloop()


# Create the start window
start_window = tk.Tk()
start_window.geometry("750x400")  # determines the size of the window
start_window.title("Orange Disease Recognition")  # add title to the window

lblNum = tk.Label(start_window, text="Welcome to Orange Disease Recognition!", height=2, font=("Arial", 24))

lblNum.pack(side="top")

open_button = tk.Button(start_window, text="Start", command=open_prediction_window, width=20,
                        font=("Arial", 15))
open_button.pack(pady=10)  # Increase the vertical spacing

start_window.mainloop()
