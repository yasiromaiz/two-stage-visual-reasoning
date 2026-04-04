def extract_target_object(question):
    question = question.lower()

    if "people" in question or "person" in question:
        return "person"
    elif "car" in question:
        return "car"
    elif "apple" in question:
        return "apple"
    elif "object" in question:
        return None  # fallback case

    return None