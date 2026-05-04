import cv2
import time

video = cv2.VideoCapture(0)
time.sleep(1)

first_frame = None

while True:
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
		cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

	cv2.imshow('Video', frame)
	key = cv2.waitKey(1)

	if key == ord('q'): #assigns the letter q for quiting
		break

video.release()

