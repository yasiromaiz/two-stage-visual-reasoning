def dummy_object_counter(image_path):
    if "apples" in image_path.lower():
        return 5   # correct count of apples
    elif "people" in image_path.lower():
        return 2
    else:
        return 2