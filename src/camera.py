import cv2
from src.detector import Detector
from src.config_loader import load_danger_objects


class Camera:
    def __init__(self):
        # Open the default camera
        self.cap = cv2.VideoCapture(0)

        # Check if the camera opened successfully
        if not self.cap.isOpened():
            raise RuntimeError("Could not open camera.")

        # Create the YOLO detector
        self.detector = Detector()

        # Load the danger object configuration
        self.danger_objects = load_danger_objects()

    def start(self):
        while True:
            # Read a frame from the camera
            ret, frame = self.cap.read()

            if not ret:
                print("Failed to grab frame.")
                break

            # Run YOLO detection
            results = self.detector.detect(frame)

            # Filter only danger objects
            filtered_objects = self.detector.filter_danger_objects(
                results,
                self.danger_objects
            )

            # Print detected danger objects
            for obj in filtered_objects:
                print(f"{obj['name']} ({obj['priority']})")

            # Draw bounding boxes on the frame
            annotated_frame = results[0].plot()

            # Display the result
            cv2.imshow("Blind Assist Camera", annotated_frame)

            # Exit when 'q' is pressed
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        # Clean up
        self.cap.release()
        cv2.destroyAllWindows()