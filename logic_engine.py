# def logic_count_check(answer, detected_objects):
#     if "1" in answer or "one" in answer.lower():
#         if detected_objects > 1:
#             return str(detected_objects)
#     return answer


def logic_count_check(answer, detected_objects):
    try:
        # Extract number from model answer
        predicted_number = int(answer)

        # If mismatch → correct it
        if predicted_number != detected_objects:
            return f"{detected_objects} (corrected)"

    except:
        pass  # if answer is not numeric

    return answer


def logic_consistency_check(answer):
    if "impossible" in answer.lower():
        return "Invalid scene detected"
    return answer


def apply_logic(answer, detected_objects):
    answer = logic_count_check(answer, detected_objects)
    answer = logic_consistency_check(answer)
    return answer