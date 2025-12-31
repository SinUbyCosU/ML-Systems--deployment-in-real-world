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
        # Draw UI
        cv2.putText(frame, f"Status: {status_text}", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, border_color, 2)
        cv2.putText(frame, f"Collected: {saved}/{count}", (10, 60), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # colored border to indicate state
        frame = cv2.copyMakeBorder(frame, 10, 10, 10, 10, cv2.BORDER_CONSTANT, value=border_color)

        cv2.imshow('Auto Data Collector', frame)
        
        # 3. Save
        if ready_to_capture and is_usable:
            filename = f"{save_dir}/{int(time.time()*1000)}.jpg"
            cv2.imwrite(filename, frame)
            saved += 1
            last_save_time = current_time
            print(f"[{saved}/{count}] Saved {filename}")

        key = cv2.waitKey(1)
        if key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print(f"Finished collecting {saved} images for {class_name}!")

if __name__ == "__main__":
    # Settings: 50 images per class, 1 photo every 0.5 seconds
    collect_images_automated("class_a", count=50, interval=0.5) 
    
    # Pause between classes so you can switch objects
    
    time.sleep(2) 
    
    collect_images_automated("class_b", count=50, interval=0.5)
    