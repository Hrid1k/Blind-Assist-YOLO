from ultralytics import YOLO


class Detector:
    def __init__(self):
        # Load the pretrained YOLOv8 Nano model
        self.model = YOLO("yolov8n.pt")

    def detect(self, frame):
        # Run object detection on a single frame
        results = self.model.predict(
            source=frame,
            verbose=False
        )

        return results

    def filter_danger_objects(self, results, danger_objects):
        filtered = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                class_name = self.model.names[class_id]

                if class_name in danger_objects:
                    filtered.append({
                        "name": class_name,
                        "priority": danger_objects[class_name]
                    })

        return filtered