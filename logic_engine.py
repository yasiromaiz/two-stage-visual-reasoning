# def extract_number(text):
#     try:
#         return int(text.strip().split()[0])
#     except:
#         return None


# def logic_count_check(answer, detected_objects):
#     predicted_number = extract_number(answer)

#     if predicted_number is not None and predicted_number != detected_objects:
#         return f"{detected_objects} (corrected)"

#     return answer


# def logic_consistency_check(answer):
#     if isinstance(answer, str) and "impossible" in answer.lower():
#         return "Invalid scene detected"
#     return answer


# def apply_logic(answer, detected_objects):
#     answer = logic_count_check(answer, detected_objects)
#     answer = logic_consistency_check(answer)
#     return answer





import re
from word2number import w2n


def extract_number(text):
    """
    Extract number from text using:
    1. Direct digits
    2. Word numbers (e.g., 'two', 'twenty one')
    3. Mixed sentences (e.g., 'there are 5 cars')
    """

    if not isinstance(text, str):
        return None

    text = text.lower().strip()

    # 1️⃣ Try extracting digits (fast path)
    numbers = re.findall(r'\d+', text)
    if numbers:
        return int(numbers[0])

    # 2️⃣ Try word-based numbers
    try:
        return w2n.word_to_num(text)
    except:
        pass

    # 3️⃣ Try partial word extraction (advanced)
    words = text.split()
    for i in range(len(words)):
        try:
            phrase = " ".join(words[i:])
            return w2n.word_to_num(phrase)
        except:
            continue

    return None


def logic_count_check(answer, detected_objects):
    predicted_number = extract_number(answer)

    # If we cannot extract number → do nothing
    if predicted_number is None:
        return answer

    # If mismatch → correct using detection
    if detected_objects is not None and predicted_number != detected_objects:
        return f"{detected_objects} (corrected)"

    return answer


def logic_consistency_check(answer):
    if isinstance(answer, str) and "impossible" in answer.lower():
        return "Invalid scene detected"
    return answer


def apply_logic(answer, detected_objects):
    answer = logic_count_check(answer, detected_objects)
    answer = logic_consistency_check(answer)
    return answer