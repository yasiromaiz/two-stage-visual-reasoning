from vqa_model import get_initial_answer
from logic_engine import apply_logic
from utils import dummy_object_counter


def two_stage_system(image_path, question):
    print("\n🚀 Running Two-Stage Visual Reasoning System...\n")

    # Stage 1: Intuition (Model)
    initial_answer = get_initial_answer(image_path, question)

    # Stage 2: Logic Reasoning
    detected_objects = dummy_object_counter(image_path)
    final_answer = apply_logic(initial_answer, detected_objects)

    # Clean Output Display
    print("========== RESULTS ==========")
    print(f"🖼️ Image: {image_path}")
    print(f"❓ Question: {question}")
    print("-----------------------------")
    print(f"🤖 Initial Answer (Model): {initial_answer}")
    print(f"🧠 Final Answer (After Logic): {final_answer}")
    print("================================\n")

    return initial_answer, final_answer



if __name__ == "__main__":
    # 🔁 Test multiple images (you can add more)
    test_cases = [
        {
            "image": "test_images/Baby_Feet_illusion.jpg",
            "question": "How many people are in the image?"
        },
        {
            "image": "test_images/Two_people_standing_together.jpg",
            "question": "How many people are in the image?"
        },
        {
            "image": "test_images/Multi_apples_on_table.jpg",
            "question": "How many objects are in the image?"
        }
    ]

    for test in test_cases:
        two_stage_system(test["image"], test["question"])