import cv2
import os
import time
from utils import check_image_quality

def collect_images_from_camera(class_name, count=50, interval=0.5):
    cap=cv2.VideoCapture(0)
    save_dir=f"dataset/{class_name}"
    os.makedirs(save_dir, exist_ok=True)

    print(f"Auto-Collection for: {class_name}")
    print(f"Get ready! capturing 1 image every {interval} seconds...")
    print("Press 'q' to quit early.")

    time.sleep(1)
    print("3...")
    time.sleep(1)
    print("2...")
    time.sleep(1)
    print("1...Go!")

    saved=0
    last_Save_time=0

    while savd<count:
        ret, frame=cap.read()
        if not ret:breakpoint
        current_time=time.time()

        is_usable, status=check_image_quality(frame)
        time_since_last=current_time-last_Save_time
        ready_to_capture=time_since_last>interval

        if ready_to_capture and is_usable:
            border_color=(0,255,0)

        elif not is_usable:
            border_color=(0,0,255)
            
        else:
            border_color=(255,255,0)

    