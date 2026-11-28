Car Colour Detection and Counting System

##Project Description
This project detects cars and people in traffic images using Python and Computer Vision. It identifies blue cars and other-coloured cars, draws bounding boxes around detected objects, and displays the total count.

## Features
- Detects cars in traffic images.
- Identifies blue cars and other-coloured cars.
- Blue cars are marked with red rectangles.
- Other-coloured cars are marked with blue rectangles.
- Detects and counts people.
- GUI with image preview and Browse Image option.

## Technologies Used
- Python 3.13
- OpenCV
- NumPy
- Tkinter
- Pillow
- MobileNet-SSD Model

## Project Files
- `car_detection.py` – Main Python program.
- `MobileNetSSD_deploy.prototxt` – Model configuration file.
- `MobileNetSSD_deploy.caffemodel` – Pre-trained model weights.

## How to Run
1. Install the required Python libraries.
2. Keep all project files in the same folder.
3. Open `car_detection.py` in Python IDLE.
4. Run the program by pressing F5.
5. Click Browse Image and select a traffic image.
6. Click Detect Cars and People to view the results.

## Project Objective
The objective is to use computer vision to identify vehicles and people in traffic images and display their counts through a graphical user interface.

## Developed By
B.Sc. Data Science Student