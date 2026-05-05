import cv2
import time
import glob
import os
from emailing import send_email
from threading import Thread

video = cv2.VideoCapture(0)
time.sleep(1)

first_frame = None

status_list = []
count = 1

# function to clean the folder
def clean_folder():
	print("cleaning folder started")

	images = glob.glob("images/*.png")
	for image in images:
		os.remove(image)
	print("cleaning folder finished")

while True:
	status = 0
	check, frame = video.read()


	# Preprocessing of frames
	gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # turn all the frames to gray
	gray_frame_gau = cv2.GaussianBlur(gray_frame, (9, 9), 0) # turn all the frames to Gaussian blur


	# here you capture the first frame, by assigning a var outside, to None, then on first iter it will replace
	# the None with the first frame. but on 2nd run it won't change the first frame.
	if first_frame is None:
		first_frame = gray_frame_gau

	delta_frame = cv2.absdiff(first_frame, gray_frame_gau)


	# classification of pixels to white above the threshold
	# is supplied as a list, and want to extract the 2nd value
	thresh_frame = cv2.threshold(delta_frame, 80, 255, cv2.THRESH_BINARY)[1]
	dil_frame = cv2.dilate(thresh_frame, None, iterations=2)

	# cv2.imshow('MyVideo', dil_frame)

	# to find contours
	contours, check = cv2.findContours(dil_frame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

	# iterate over the contours to find any contour less than x pixels, will be a false positive
	for contour in contours:
		if cv2.contourArea(contour) < 3000:
			continue
		x, y, w, h = cv2.boundingRect(contour)
		rectangle = cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

		if rectangle.any():
			status = 1
			cv2.imwrite(f"images/{count}.png", frame)
			count = count + 1
			all_images = glob.glob("images/*.png")
			index = int(len(all_images)/2)
			image_with_object = all_images[index]


	status_list.append(status)
	status_list = status_list[-2:]

	if status_list[0] == 1 and status_list[1] == 0:
		email_thread = Thread(target=send_email, args=(image_with_object,))
		email_thread.daemon = True
		clean_thread = Thread(target=clean_folder)
		clean_thread.daemon = True

		email_thread.start()



	print(status_list)

	cv2.imshow('Video', frame)
	key = cv2.waitKey(1)

	if key == ord('q'): #assigns the letter q for quiting
		break

clean_thread.start()

video.release()