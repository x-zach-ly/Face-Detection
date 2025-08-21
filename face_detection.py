import cv2
#import matplotlib.pyplot as plt

stream = cv2.VideoCapture(0)    #parameter is path for video file, or 0 for system cam

if not stream.isOpened():
    print("Video access failed")
    exit()

First = True
while(True):
    ret, frame = stream.read()
    if not ret:
        print("Video access ended")
        break
    
    cv2.imwrite("last_frame.jpg", frame)
    if First:
        First = False
        continue

    last_frame = cv2.cvtColor(cv2.imread("last_frame.jpg"), cv2.COLOR_BGR2GRAY)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    grayscale_diff = cv2.subtract(frame, last_frame)
    #grayscale_diff = cv2.medianBlur(grayscale_diff, 3)
    #mask = cv2.adaptiveThreshold(grayscale_diff,)

    cv2.imshow("Camera", grayscale_diff*50)

    """
    fig, ax = plt.subplots(1, 3, figsize=(25, 25))
    ax[0].imshow(last_frame)
    ax[0].set_title('Last Frame')
    ax[1].imshow(frame)
    ax[1].set_title('Current Frame')
    ax[2].imshow(grayscale_diff * 50)
    ax[2].set_title('Frame Difference')
    """
    
    if cv2.waitKey(1) == ord('q'):
        break


stream.release()
cv2.destroyAllWindows()