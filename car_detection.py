'''import cv2

image = cv2.imread("traffic.jpg")

if image is None:
    print("Image not found!")
else:
    hog = cv2.HOGDescriptor()
    hog.setSVMDetector(
        cv2.HOGDescriptor_getDefaultPeopleDetector()
    )

    people, weights = hog.detectMultiScale(image)

    print("Total People:", len(people))

    for (x, y, w, h) in people:
        cv2.rectangle(
            image, (x, y), (x+w, y+h), (255, 0, 0), 2
        )

    cv2.imshow("People Detection", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
# Car colour detection test
import cv2
import numpy as np
image = cv2.imread("traffic.jpg")

if image is not None:
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    print("Image converted to HSV successfully!")
else:
    print("Image not found!")
    
lower_blue = np.array([90, 50, 50])
upper_blue = np.array([130, 255, 255])

mask = cv2.inRange(hsv, lower_blue, upper_blue)

cv2.imshow("Blue Colour Detection", mask)
cv2.waitKey(0)
cv2.destroyAllWindows()
contours, hierarchy = cv2.findContours(
    mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)
# RED RECTANGLE AROUND BLUE OBJECTS
contours, hierarchy = cv2.findContours(
    mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)

for contour in contours:
    area = cv2.contourArea(contour)

    if area > 500:
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(image, (x, y), (x+w, y+h), (0, 0, 255), 2)

cv2.imshow("Blue Objects", image)
cv2.waitKey(0)
cv2.destroyAllWindows()


# BLUE OBJECT COUNT

contours, hierarchy = cv2.findContours(
    mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)

blue_count = 0

for contour in contours:
    area = cv2.contourArea(contour)

    if area > 500:
        x, y, w, h = cv2.boundingRect(contour)

        cv2.rectangle(
            image, (x, y), (x+w, y+h), (0, 0, 255), 2
        )

        blue_count += 1

print("Total Blue Objects:", blue_count)

cv2.imshow("Blue Objects", image)
cv2.waitKey(0)
cv2.destroyAllWindows()


# PEOPLE DETECTION AND COUNTING

hog = cv2.HOGDescriptor()
hog.setSVMDetector(
    cv2.HOGDescriptor_getDefaultPeopleDetector()
)

people, weights = hog.detectMultiScale(image)

for (x, y, w, h) in people:
    cv2.rectangle(
        image, (x, y), (x+w, y+h), (255, 0, 0), 2
    )

cv2.putText(
    image, "People: " + str(len(people)),
    (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
    1, (0, 0, 255), 2
)

print("Total People:", len(people))

cv2.imshow("Final Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()'''


'''import cv2
import numpy as np
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

# GUI WINDOW
root = Tk()
root.title("Car Colour Detection System")
root.geometry("900x650")
root.configure(bg="lightblue")

# HEADING
heading = Label(
    root,
    text="CAR COLOUR DETECTION SYSTEM",
    font=("Arial", 20, "bold"),
    bg="lightblue",
    fg="red"
)
heading.pack(pady=20)

# BROWSE IMAGE FUNCTION
'''
'''def browse_image():
    global photo

    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if file_path:
        img = Image.open(file_path)
        img = img.resize((400, 300))

        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo)
def browse_image():
    global photo, selected_image_path

    selected_image_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if selected_image_path:
        img = Image.open(selected_image_path)
        img = img.resize((400, 300))

        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo)


# BROWSE BUTTON

browse_btn = Button(
    root,
    text="Browse Image",
    font=("Arial", 14, "bold"),
    bg="white",
    command=browse_image
)
browse_btn.pack(pady=20)


# IMAGE PREVIEW

image_label = Label(root, bg="lightblue")
image_label.pack(pady=10)

# DETECTION FUNCTION

def detect_image():
    global photo

    image = cv2.imread(selected_image_path)

    if image is None:
        return

    # BLUE COLOUR DETECTION
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([130, 255, 255])

    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    contours, hierarchy = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    blue_count = 0

    for contour in contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)
            cv2.rectangle(image, (x, y), (x+w, y+h), (0, 0, 255), 2)
            blue_count += 1

    # PEOPLE DETECTION
    hog = cv2.HOGDescriptor()
    hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

    people, weights = hog.detectMultiScale(image)

    for (x, y, w, h) in people:
        cv2.rectangle(image, (x, y), (x+w, y+h), (255, 0, 0), 2)

    result = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    result = Image.fromarray(result)
    result = result.resize((400, 300))

    photo = ImageTk.PhotoImage(result)
    image_label.config(image=photo)

    result_label.config(
        text="Blue Objects: " + str(blue_count) +
        " | People: " + str(len(people))
    )
    # RESULT LABEL

result_label = Label(
    root,
    text="Detection Results Will Appear Here",
    font=("Arial", 14, "bold"),
    bg="lightblue",
    fg="black"
)
result_label.pack(pady=15)


# DETECT BUTTON

detect_btn = Button(
    root,
    text="Detect Cars and People",
    font=("Arial", 14, "bold"),
    bg="green",
    fg="white",
    command=detect_image
)
detect_btn.pack(pady=20)

# COLOUR DETECTION

hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# BLUE COLOUR
lower_blue = np.array([90, 50, 50])
upper_blue = np.array([130, 255, 255])

blue_mask = cv2.inRange(hsv, lower_blue, upper_blue)

# OTHER COLOURS
other_mask = cv2.inRange(
    hsv,
    np.array([0, 50, 50]),
    np.array([179, 255, 255])
)

other_mask = cv2.subtract(other_mask, blue_mask)

blue_contours, _ = cv2.findContours(
    blue_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)

other_contours, _ = cv2.findContours(
    other_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)

blue_count = 0
other_count = 0

# RED RECTANGLES FOR BLUE REGIONS
for contour in blue_contours:
    if cv2.contourArea(contour) > 500:
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(image, (x, y), (x+w, y+h), (0, 0, 255), 2)
        blue_count += 1

# BLUE RECTANGLES FOR OTHER COLOURED REGIONS
for contour in other_contours:
    if cv2.contourArea(contour) > 500:
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(image, (x, y), (x+w, y+h), (255, 0, 0), 2)
        other_count += 1
        result_label.config(
    text="Blue Regions: " + str(blue_count) +
    " | Other Regions: " + str(other_count) +
    " | People: " + str(len(people))
)

# START GUI

root.mainloop()



import cv2
import numpy as np
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

# GLOBAL VARIABLES
selected_image_path = None
photo = None

# MAIN GUI WINDOW
root = Tk()
root.title("Car Colour Detection System")
root.geometry("900x750")
root.configure(bg="lightblue")

# HEADING
heading = Label(
    root,
    text="CAR COLOUR DETECTION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="lightblue",
    fg="red"
)
heading.pack(pady=15)

# IMAGE PREVIEW
image_label = Label(root, bg="lightblue")
image_label.pack(pady=10)

# RESULT LABEL
result_label = Label(
    root,
    text="Select an image to start detection",
    font=("Arial", 14, "bold"),
    bg="lightblue",
    fg="black"
)
result_label.pack(pady=15)


# BROWSE IMAGE FUNCTION
def browse_image():
    global photo, selected_image_path

    selected_image_path = filedialog.askopenfilename(
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png")
        ]
    )

    if selected_image_path:
        img = Image.open(selected_image_path)
        img.thumbnail((600, 400))

        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo)

        result_label.config(
            text="Image selected. Click Detect."
        )


# DETECTION FUNCTION
def detect_image():
    global photo

    if not selected_image_path:
        result_label.config(text="Please select an image first!")
        return

    image = cv2.imread(selected_image_path)

    if image is None:
        result_label.config(text="Unable to read image!")
        return

    # CONVERT IMAGE TO HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # BLUE COLOUR MASK
    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([130, 255, 255])

    blue_mask = cv2.inRange(
        hsv, lower_blue, upper_blue
    )

    # OTHER COLOUR MASK
    other_mask = cv2.inRange(
        hsv,
        np.array([0, 50, 50]),
        np.array([179, 255, 255])
    )

    other_mask = cv2.subtract(
        other_mask, blue_mask
    )

    # FIND BLUE CONTOURS
    blue_contours, _ = cv2.findContours(
        blue_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # FIND OTHER COLOUR CONTOURS
    other_contours, _ = cv2.findContours(
        other_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    blue_count = 0
    other_count = 0

    # RED RECTANGLE FOR BLUE REGIONS
    for contour in blue_contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                image,
                (x, y),
                (x+w, y+h),
                (0, 0, 255),
                2
            )

            blue_count += 1

    # BLUE RECTANGLE FOR OTHER REGIONS
    for contour in other_contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                image,
                (x, y),
                (x+w, y+h),
                (255, 0, 0),
                2
            )

            other_count += 1

    # PEOPLE DETECTION
    hog = cv2.HOGDescriptor()

    hog.setSVMDetector(
        cv2.HOGDescriptor_getDefaultPeopleDetector()
    )

    people, weights = hog.detectMultiScale(image)

    for (x, y, w, h) in people:
        cv2.rectangle(
            image,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

    # DISPLAY RESULTS ON IMAGE
    cv2.putText(
        image,
        "Blue Regions: " + str(blue_count),
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    cv2.putText(
        image,
        "Other Regions: " + str(other_count),
        (20, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.putText(
        image,
        "People: " + str(len(people)),
        (20, 105),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # UPDATE GUI PREVIEW
    result_image = cv2.cvtColor(
        image, cv2.COLOR_BGR2RGB
    )

    result_image = Image.fromarray(result_image)
    result_image.thumbnail((600, 400))

    photo = ImageTk.PhotoImage(result_image)
    image_label.config(image=photo)

    # DISPLAY COUNT
    result_label.config(
        text="Blue Regions: " + str(blue_count) +
        " | Other Regions: " + str(other_count) +
        " | People: " + str(len(people))
    )


# BROWSE BUTTON
browse_btn = Button(
    root,
    text="Browse Image",
    font=("Arial", 14, "bold"),
    bg="white",
    command=browse_image
)
browse_btn.pack(pady=10)

# DETECT BUTTON
detect_btn = Button(
    root,
    text="Detect Cars and People",
    font=("Arial", 14, "bold"),
    bg="green",
    fg="white",
    command=detect_image
)
detect_btn.pack(pady=10)

# START GUI
root.mainloop()

import cv2
import numpy as np
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

# GLOBAL VARIABLES
selected_image_path = None
photo = None

# MAIN GUI WINDOW
root = Tk()
root.title("Car Colour Detection System")
root.geometry("900x750")
root.configure(bg="lightblue")

# HEADING
heading = Label(
    root,
    text="CAR COLOUR DETECTION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="lightblue",
    fg="red"
)
heading.pack(pady=15)

# IMAGE PREVIEW
image_label = Label(root, bg="lightblue")
image_label.pack(pady=10)

# RESULT LABEL
result_label = Label(
    root,
    text="Select an image to start detection",
    font=("Arial", 14, "bold"),
    bg="lightblue",
    fg="black"
)
result_label.pack(pady=15)


# BROWSE IMAGE FUNCTION
def browse_image():
    global photo, selected_image_path

    selected_image_path = filedialog.askopenfilename(
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png")
        ]
    )

    if selected_image_path:
        img = Image.open(selected_image_path)
        img.thumbnail((600, 400))

        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo)

        result_label.config(
            text="Image selected. Click Detect."
        )


# DETECTION FUNCTION
def detect_image():
    global photo

    if not selected_image_path:
        result_label.config(text="Please select an image first!")
        return

    image = cv2.imread(selected_image_path)

    if image is None:
        result_label.config(text="Unable to read image!")
        return

    # CONVERT IMAGE TO HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # BLUE COLOUR MASK
    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([130, 255, 255])

    blue_mask = cv2.inRange(
        hsv, lower_blue, upper_blue
    )

    # OTHER COLOUR MASK
    other_mask = cv2.inRange(
        hsv,
        np.array([0, 50, 50]),
        np.array([179, 255, 255])
    )

    other_mask = cv2.subtract(
        other_mask, blue_mask
    )

    # FIND BLUE CONTOURS
    blue_contours, _ = cv2.findContours(
        blue_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # FIND OTHER COLOUR CONTOURS
    other_contours, _ = cv2.findContours(
        other_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    blue_count = 0
    other_count = 0

    # RED RECTANGLE FOR BLUE REGIONS
    for contour in blue_contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                image,
                (x, y),
                (x+w, y+h),
                (0, 0, 255),
                2
            )

            blue_count += 1

    # BLUE RECTANGLE FOR OTHER REGIONS
    for contour in other_contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                image,
                (x, y),
                (x+w, y+h),
                (255, 0, 0),
                2
            )

            other_count += 1

    # PEOPLE DETECTION
    hog = cv2.HOGDescriptor()

    hog.setSVMDetector(
        cv2.HOGDescriptor_getDefaultPeopleDetector()
    )

    people, weights = hog.detectMultiScale(image)

    for (x, y, w, h) in people:
        cv2.rectangle(
            image,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

    # DISPLAY RESULTS ON IMAGE
    cv2.putText(
        image,
        "Blue Regions: " + str(blue_count),
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    cv2.putText(
        image,
        "Other Regions: " + str(other_count),
        (20, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.putText(
        image,
        "People: " + str(len(people)),
        (20, 105),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # UPDATE GUI PREVIEW
    result_image = cv2.cvtColor(
        image, cv2.COLOR_BGR2RGB
    )

    result_image = Image.fromarray(result_image)
    result_image.thumbnail((600, 400))

    photo = ImageTk.PhotoImage(result_image)
    image_label.config(image=photo)

    # DISPLAY COUNT
    result_label.config(
        text="Blue Regions: " + str(blue_count) +
        " | Other Regions: " + str(other_count) +
        " | People: " + str(len(people))
    )


# BROWSE BUTTON
browse_btn = Button(
    root,
    text="Browse Image",
    font=("Arial", 14, "bold"),
    bg="white",
    command=browse_image
)
browse_btn.pack(pady=10)

# DETECT BUTTON
detect_btn = Button(
    root,
    text="Detect Cars and People",
    font=("Arial", 14, "bold"),
    bg="green",
    fg="white",
    command=detect_image
)
detect_btn.pack(pady=10)

# START GUI
root.mainloop()

import cv2
import numpy as np
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

# GLOBAL VARIABLES
selected_image_path = None
photo = None

# MAIN GUI WINDOW
root = Tk()
root.title("Car Colour Detection System")
root.geometry("900x750")
root.configure(bg="lightblue")

# HEADING
heading = Label(
    root,
    text="CAR COLOUR DETECTION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="lightblue",
    fg="red"
)
heading.pack(pady=15)

# IMAGE PREVIEW
image_label = Label(root, bg="lightblue")
image_label.pack(pady=10)

# RESULT LABEL
result_label = Label(
    root,
    text="Select an image to start detection",
    font=("Arial", 14, "bold"),
    bg="lightblue",
    fg="black"
)
result_label.pack(pady=15)


# BROWSE IMAGE FUNCTION
def browse_image():
    global photo, selected_image_path

    selected_image_path = filedialog.askopenfilename(
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png")
        ]
    )

    if selected_image_path:
        img = Image.open(selected_image_path)
        img.thumbnail((600, 400))

        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo)

        result_label.config(
            text="Image selected. Click Detect."
        )


# DETECTION FUNCTION
def detect_image():
    global photo

    if not selected_image_path:
        result_label.config(text="Please select an image first!")
        return

    image = cv2.imread(selected_image_path)

    if image is None:
        result_label.config(text="Unable to read image!")
        return

    # CONVERT IMAGE TO HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # BLUE COLOUR MASK
    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([130, 255, 255])

    blue_mask = cv2.inRange(
        hsv, lower_blue, upper_blue
    )

    # OTHER COLOUR MASK
    other_mask = cv2.inRange(
        hsv,
        np.array([0, 50, 50]),
        np.array([179, 255, 255])
    )

    other_mask = cv2.subtract(
        other_mask, blue_mask
    )

    # FIND BLUE CONTOURS
    blue_contours, _ = cv2.findContours(
        blue_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # FIND OTHER COLOUR CONTOURS
    other_contours, _ = cv2.findContours(
        other_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    blue_count = 0
    other_count = 0

    # RED RECTANGLE FOR BLUE REGIONS
    for contour in blue_contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                image,
                (x, y),
                (x+w, y+h),
                (0, 0, 255),
                2
            )

            blue_count += 1

    # BLUE RECTANGLE FOR OTHER REGIONS
    for contour in other_contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                image,
                (x, y),
                (x+w, y+h),
                (255, 0, 0),
                2
            )

            other_count += 1

    # PEOPLE DETECTION
    hog = cv2.HOGDescriptor()

    hog.setSVMDetector(
        cv2.HOGDescriptor_getDefaultPeopleDetector()
    )

    people, weights = hog.detectMultiScale(image)

    for (x, y, w, h) in people:
        cv2.rectangle(
            image,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

    # DISPLAY RESULTS ON IMAGE
    cv2.putText(
        image,
        "Blue Regions: " + str(blue_count),
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    cv2.putText(
        image,
        "Other Regions: " + str(other_count),
        (20, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.putText(
        image,
        "People: " + str(len(people)),
        (20, 105),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # UPDATE GUI PREVIEW
    result_image = cv2.cvtColor(
        image, cv2.COLOR_BGR2RGB
    )

    result_image = Image.fromarray(result_image)
    result_image.thumbnail((600, 400))

    photo = ImageTk.PhotoImage(result_image)
    image_label.config(image=photo)

    # DISPLAY COUNT
    result_label.config(
        text="Blue Regions: " + str(blue_count) +
        " | Other Regions: " + str(other_count) +
        " | People: " + str(len(people))
    )


# BROWSE BUTTON
browse_btn = Button(
    root,
    text="Browse Image",
    font=("Arial", 14, "bold"),
    bg="white",
    command=browse_image
)
browse_btn.pack(pady=10)

# DETECT BUTTON
detect_btn = Button(
    root,
    text="Detect Cars and People",
    font=("Arial", 14, "bold"),
    bg="green",
    fg="white",
    command=detect_image
)
detect_btn.pack(pady=10)

# START GUI
root.mainloop()



import cv2
import numpy as np
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

# GLOBAL VARIABLES
selected_image_path = None
photo = None

# MAIN GUI WINDOW
root = Tk()
root.title("Car Colour Detection System")
root.geometry("900x750")
root.configure(bg="lightblue")

# HEADING
heading = Label(
    root,
    text="CAR COLOUR DETECTION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="lightblue",
    fg="red"
)
heading.pack(pady=15)

# IMAGE PREVIEW
image_label = Label(root, bg="lightblue")
image_label.pack(pady=10)

# RESULT LABEL
result_label = Label(
    root,
    text="Select an image to start detection",
    font=("Arial", 14, "bold"),
    bg="lightblue",
    fg="black"
)
result_label.pack(pady=15)


# BROWSE IMAGE FUNCTION
def browse_image():
    global photo, selected_image_path

    selected_image_path = filedialog.askopenfilename(
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png")
        ]
    )

    if selected_image_path:
        img = Image.open(selected_image_path)
        img.thumbnail((600, 400))

        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo)

        result_label.config(
            text="Image selected. Click Detect."
        )


# DETECTION FUNCTION
def detect_image():
    global photo

    if not selected_image_path:
        result_label.config(text="Please select an image first!")
        return

    image = cv2.imread(selected_image_path)

    if image is None:
        result_label.config(text="Unable to read image!")
        return

    # CONVERT IMAGE TO HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # BLUE COLOUR MASK
    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([130, 255, 255])

    blue_mask = cv2.inRange(
        hsv, lower_blue, upper_blue
    )

    # OTHER COLOUR MASK
    other_mask = cv2.inRange(
        hsv,
        np.array([0, 50, 50]),
        np.array([179, 255, 255])
    )

    other_mask = cv2.subtract(
        other_mask, blue_mask
    )

    # FIND BLUE CONTOURS
    blue_contours, _ = cv2.findContours(
        blue_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # FIND OTHER COLOUR CONTOURS
    other_contours, _ = cv2.findContours(
        other_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    blue_count = 0
    other_count = 0

    # RED RECTANGLE FOR BLUE REGIONS
    for contour in blue_contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                image,
                (x, y),
                (x+w, y+h),
                (0, 0, 255),
                2
            )

            blue_count += 1

    # BLUE RECTANGLE FOR OTHER REGIONS
    for contour in other_contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                image,
                (x, y),
                (x+w, y+h),
                (255, 0, 0),
                2
            )

            other_count += 1

    # PEOPLE DETECTION
    hog = cv2.HOGDescriptor()

    hog.setSVMDetector(
        cv2.HOGDescriptor_getDefaultPeopleDetector()
    )

    people, weights = hog.detectMultiScale(image)

    for (x, y, w, h) in people:
        cv2.rectangle(
            image,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

    # DISPLAY RESULTS ON IMAGE
    cv2.putText(
        image,
        "Blue Regions: " + str(blue_count),
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    cv2.putText(
        image,
        "Other Regions: " + str(other_count),
        (20, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.putText(
        image,
        "People: " + str(len(people)),
        (20, 105),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # UPDATE GUI PREVIEW
    result_image = cv2.cvtColor(
        image, cv2.COLOR_BGR2RGB
    )

    result_image = Image.fromarray(result_image)
    result_image.thumbnail((600, 400))

    photo = ImageTk.PhotoImage(result_image)
    image_label.config(image=photo)

    # DISPLAY COUNT
    result_label.config(
        text="Blue Regions: " + str(blue_count) +
        " | Other Regions: " + str(other_count) +
        " | People: " + str(len(people))
    )


# BROWSE BUTTON
browse_btn = Button(
    root,
    text="Browse Image",
    font=("Arial", 14, "bold"),
    bg="white",
    command=browse_image
)
browse_btn.pack(pady=10)

# DETECT BUTTON
detect_btn = Button(
    root,
    text="Detect Cars and People",
    font=("Arial", 14, "bold"),
    bg="green",
    fg="white",
    command=detect_image
)
detect_btn.pack(pady=10)

# START GUI
root.mainloop()'''

'''import cv2
import numpy as np
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

# GLOBAL VARIABLES
selected_image_path = None
photo = None

# MAIN GUI WINDOW
root = Tk()
root.title("Car Colour Detection System")
root.geometry("900x750")
root.configure(bg="lightblue")

# HEADING
heading = Label(
    root,
    text="CAR COLOUR DETECTION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="lightblue",
    fg="red"
)
heading.pack(pady=15)

# IMAGE PREVIEW
image_label = Label(root, bg="lightblue")
image_label.pack(pady=10)

# RESULT LABEL
result_label = Label(
    root,
    text="Select an image to start detection",
    font=("Arial", 14, "bold"),
    bg="lightblue",
    fg="black"
)
result_label.pack(pady=15)


# BROWSE IMAGE FUNCTION
def browse_image():
    global photo, selected_image_path

    selected_image_path = filedialog.askopenfilename(
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png")
        ]
    )

    if selected_image_path:
        img = Image.open(selected_image_path)
        img.thumbnail((600, 400))

        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo)

        result_label.config(
            text="Image selected. Click Detect."
        )


# DETECTION FUNCTION
def detect_image():
    global photo

    if not selected_image_path:
        result_label.config(text="Please select an image first!")
        return

    image = cv2.imread(selected_image_path)

    if image is None:
        result_label.config(text="Unable to read image!")
        return

    # CONVERT IMAGE TO HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # BLUE COLOUR MASK
    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([130, 255, 255])

    blue_mask = cv2.inRange(
        hsv, lower_blue, upper_blue
    )

    # OTHER COLOUR MASK
    other_mask = cv2.inRange(
        hsv,
        np.array([0, 50, 50]),
        np.array([179, 255, 255])
    )

    other_mask = cv2.subtract(
        other_mask, blue_mask
    )

    # FIND BLUE CONTOURS
    blue_contours, _ = cv2.findContours(
        blue_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # FIND OTHER COLOUR CONTOURS
    other_contours, _ = cv2.findContours(
        other_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    blue_count = 0
    other_count = 0

    # RED RECTANGLE FOR BLUE REGIONS
    for contour in blue_contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                image,
                (x, y),
                (x+w, y+h),
                (0, 0, 255),
                2
            )

            blue_count += 1

    # BLUE RECTANGLE FOR OTHER REGIONS
    for contour in other_contours:
        if cv2.contourArea(contour) > 500:
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                image,
                (x, y),
                (x+w, y+h),
                (255, 0, 0),
                2
            )

            other_count += 1

    # PEOPLE DETECTION
    hog = cv2.HOGDescriptor()

    hog.setSVMDetector(
        cv2.HOGDescriptor_getDefaultPeopleDetector()
    )

    people, weights = hog.detectMultiScale(image)

    for (x, y, w, h) in people:
        cv2.rectangle(
            image,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

    # DISPLAY RESULTS ON IMAGE
    cv2.putText(
        image,
        "Blue Regions: " + str(blue_count),
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    cv2.putText(
        image,
        "Other Regions: " + str(other_count),
        (20, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.putText(
        image,
        "People: " + str(len(people)),
        (20, 105),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # UPDATE GUI PREVIEW
    result_image = cv2.cvtColor(
        image, cv2.COLOR_BGR2RGB
    )

    result_image = Image.fromarray(result_image)
    result_image.thumbnail((600, 400))

    photo = ImageTk.PhotoImage(result_image)
    image_label.config(image=photo)

    # DISPLAY COUNT
    result_label.config(
        text="Blue Regions: " + str(blue_count) +
        " | Other Regions: " + str(other_count) +
        " | People: " + str(len(people))
    )


# BROWSE BUTTON
browse_btn = Button(
    root,
    text="Browse Image",
    font=("Arial", 14, "bold"),
    bg="white",
    command=browse_image
)
browse_btn.pack(pady=10)

# DETECT BUTTON
detect_btn = Button(
    root,
    text="Detect Cars and People",
    font=("Arial", 14, "bold"),
    bg="green",
    fg="white",
    command=detect_image
)
detect_btn.pack(pady=10)

# START GUI
root.mainloop()'''





import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

# ---------------- MODEL LOADING ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

prototxt = os.path.join(BASE_DIR, "MobileNetSSD_deploy.prototxt")
model = os.path.join(BASE_DIR, "MobileNetSSD_deploy.caffemodel")

CLASSES = [
    "background", "aeroplane", "bicycle", "bird",
    "boat", "bottle", "bus", "car", "cat",
    "chair", "cow", "diningtable", "dog",
    "horse", "motorbike", "person", "pottedplant",
    "sheep", "sofa", "train", "tvmonitor"
]

try:
    net = cv2.dnn.readNetFromCaffe(prototxt, model)
except Exception as e:
    net = None
    print("Model loading error:", e)

selected_image = None
photo = None


# ---------------- DISPLAY IMAGE ----------------

def show_image(frame):
    global photo

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    img = Image.fromarray(rgb)
    img.thumbnail((850, 480))

    photo = ImageTk.PhotoImage(img)
    image_label.config(image=photo)


# ---------------- BROWSE IMAGE ----------------

def browse_image():
    global selected_image

    path = filedialog.askopenfilename(
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png")
        ]
    )

    if path:
        selected_image = path

        image = cv2.imread(path)

        if image is None:
            messagebox.showerror("Error", "Cannot open image")
            return

        show_image(image)

        result_label.config(
            text="Image loaded. Click Detect."
        )


# ---------------- DETECT CARS AND PEOPLE ----------------

def detect_image():

    global selected_image

    if selected_image is None:
        messagebox.showwarning(
            "Warning",
            "Please select an image first"
        )
        return

    if net is None:
        messagebox.showerror(
            "Model Error",
            "Model files could not be loaded. Check the model files."
        )
        return

    image = cv2.imread(selected_image)

    if image is None:
        messagebox.showerror(
            "Error",
            "Unable to read image"
        )
        return

    height, width = image.shape[:2]

    blob = cv2.dnn.blobFromImage(
        cv2.resize(image, (300, 300)),
        0.007843,
        (300, 300),
        127.5
    )

    net.setInput(blob)

    detections = net.forward()

    car_count = 0
    people_count = 0

    for i in range(detections.shape[2]):

        confidence = detections[0, 0, i, 2]

        if confidence < 0.10:
            continue

        class_id = int(detections[0, 0, i, 1])

        if class_id >= len(CLASSES):
            continue

        label = CLASSES[class_id]

        if label not in ["car", "person"]:
            continue

        box = detections[0, 0, i, 3:7] * np.array(
            [width, height, width, height]
        )

        x1, y1, x2, y2 = box.astype("int")

        x1 = max(0, x1)
        y1 = max(0, y1)
        x2 = min(width - 1, x2)
        y2 = min(height - 1, y2)

        if x2 <= x1 or y2 <= y1:
            continue

        # -------- CAR COLOUR DETECTION --------

        if label == "car":

            car_crop = image[y1:y2, x1:x2]

            h, w = car_crop.shape[:2]

            # Focus on the middle body portion
            body = car_crop[
                int(h * 0.40):int(h * 0.85),
                int(w * 0.10):int(w * 0.90)
            ]

            if body.size == 0:
                continue

            hsv = cv2.cvtColor(
                body,
                cv2.COLOR_BGR2HSV
            )

            blue_mask = cv2.inRange(
                hsv,
                np.array([95, 100, 50]),
                np.array([130, 255, 255])
            )

            blue_pixels = cv2.countNonZero(
                blue_mask
            )

            total_pixels = body.shape[0] * body.shape[1]

            blue_ratio = blue_pixels / max(total_pixels, 1)

            car_count += 1

            if blue_ratio > 0.25:

                color = (0, 0, 255)
                color_name = "Blue Car"

            else:

                color = (255, 0, 0)
                color_name = "Other Car"

            cv2.rectangle(
                image,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            cv2.putText(
                image,
                color_name,
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )

        # -------- PEOPLE DETECTION --------

        elif label == "person":

            people_count += 1

            color = (0, 255, 0)

            cv2.rectangle(
                image,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            cv2.putText(
                image,
                "Person",
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )

    show_image(image)

    result_label.config(
        text=(
            f"Cars Detected: {car_count}   |   "
            f"People Detected: {people_count}"
        )
    )


# ---------------- GUI DESIGN ----------------

root = tk.Tk()

root.title("Car Colour Detection System")
root.geometry("1000x850")
root.configure(bg="lightblue")

heading = tk.Label(
    root,
    text="CAR COLOUR DETECTION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="lightblue"
)

heading.pack(pady=20)

image_label = tk.Label(
    root,
    bg="white"
)

image_label.pack(pady=10)

browse_button = tk.Button(
    root,
    text="Browse Image",
    command=browse_image,
    font=("Arial", 13, "bold"),
    bg="white",
    padx=15,
    pady=5
)

browse_button.pack(pady=10)

detect_button = tk.Button(
    root,
    text="Detect Cars and People",
    command=detect_image,
    font=("Arial", 13, "bold"),
    bg="lightgreen",
    padx=15,
    pady=5
)

detect_button.pack(pady=10)

result_label = tk.Label(
    root,
    text="Select an image to start",
    font=("Arial", 16, "bold"),
    bg="lightblue"
)

result_label.pack(pady=20)

root.mainloop()
