# from ultralytics import YOLO

# # Load model once (important)
# model = YOLO("yolov8n.pt")  # lightweight model

# def detect_objects(image_path):
#     results = model(image_path, verbose=False)

#     # Count detected objects
#     boxes = results[0].boxes
#     count = len(boxes) if boxes is not None else 0

#     return count





# from ultralytics import YOLO
# model = YOLO("yolov8n.pt")

# # COCO class names (YOLO uses this internally)
# CLASS_NAMES = model.names


# def detect_objects_by_class(image_path, target_class):
#     results = model(image_path, verbose=False)

#     boxes = results[0].boxes
#     if boxes is None:
#         return 0

#     class_ids = boxes.cls.tolist()

#     count = 0
#     for cid in class_ids:
#         label = CLASS_NAMES[int(cid)]
#         if label.lower() == target_class.lower():
#             count += 1

#     return count







from ultralytics import YOLO

# Load model once
model = YOLO("yolov8n.pt")

# COCO class names
CLASS_NAMES = model.names


# 🔥 SYNONYM MAPPING (VERY IMPORTANT)
CLASS_MAPPING = {
    "people": "person",
    "person": "person",
    "humans": "person",

    "cars": "car",
    "car": "car",
    "vehicle": "car",

    "dogs": "dog",
    "dog": "dog",

    "apples": "apple",
    "apple": "apple"
}


def normalize_class(target_class):
    """Convert question word → YOLO class"""
    if target_class is None:
        return None

    target_class = target_class.lower()
    return CLASS_MAPPING.get(target_class, target_class)


# ✅ DETECT SPECIFIC OBJECT
def detect_objects_by_class(image_path, target_class, conf_threshold=0.3):
    target_class = normalize_class(target_class)

    results = model(image_path, verbose=False)

    boxes = results[0].boxes
    if boxes is None:
        return 0

    class_ids = boxes.cls.tolist()
    confidences = boxes.conf.tolist()

    count = 0

    for cid, conf in zip(class_ids, confidences):
        if conf < conf_threshold:
            continue  # ignore weak detections

        label = CLASS_NAMES[int(cid)]

        if label.lower() == target_class:
            count += 1

    return count


# ✅ DETECT ALL OBJECTS (fallback)
def detect_all_objects(image_path, conf_threshold=0.3):
    results = model(image_path, verbose=False)

    boxes = results[0].boxes
    if boxes is None:
        return 0

    confidences = boxes.conf.tolist()

    # count only confident detections
    count = sum(1 for conf in confidences if conf >= conf_threshold)

    return count