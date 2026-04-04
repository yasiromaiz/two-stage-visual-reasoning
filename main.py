# from vqa_model import get_initial_answer
# from logic_engine import apply_logic
# from utils import dummy_object_counter


# def two_stage_system(image_path, question):
#     print("\n🚀 Running Two-Stage Visual Reasoning System...\n")

#     # Stage 1: Intuition (Model)
#     initial_answer = get_initial_answer(image_path, question)

#     # Stage 2: Logic Reasoning
#     detected_objects = dummy_object_counter(image_path)
#     final_answer = apply_logic(initial_answer, detected_objects)

#     # Clean Output Display
#     print("========== RESULTS ==========")
#     print(f"🖼️ Image: {image_path}")
#     print(f"❓ Question: {question}")
#     print("-----------------------------")
#     print(f"🤖 Initial Answer (Model): {initial_answer}")
#     print(f"🧠 Final Answer (After Logic): {final_answer}")
#     print("================================\n")

#     return initial_answer, final_answer



# if __name__ == "__main__":
#     # 🔁 Test multiple images (you can add more)
#     test_cases = [
#         {
#             "image": "test_images/Baby_Feet_illusion.jpg",
#             "question": "How many people are in the image?"
#         },
#         {
#             "image": "test_images/Two_people_standing_together.jpg",
#             "question": "How many people are in the image?"
#         },
#         {
#             "image": "test_images/Multi_apples_on_table.jpg",
#             "question": "How many objects are in the image?"
#         }
#     ]

#     for test in test_cases:
#         two_stage_system(test["image"], test["question"])






# from vqa_model import get_initial_answer
# from logic_engine import apply_logic
# from utils import detect_objects
# from dataset_loader import load_vqa_dataset
# from evaluator import evaluate_results



# def run_system():
#     dataset = load_vqa_dataset(limit=30)

#     results = []

#     for data in dataset:
#         image = data["image"]
#         question = data["question"]
#         ground_truth = data["answer"]

#         print("\n🚀 Running Sample")

#         initial_answer = get_initial_answer(image, question)
#         detected_objects = detect_objects(image)
#         final_answer = apply_logic(initial_answer, detected_objects)

#         print("\n==============================")
#         print(f"🖼️ Image Path: {image}")
#         print(f"❓ Question: {question}")

#         # print(f"Q: {question}")
#         print(f"GT: {ground_truth}")
#         print(f"Initial: {initial_answer}")
#         print(f"Final: {final_answer}")
#         print(f"🔍 Detected Objects (YOLO): {detected_objects}")

#         results.append({
#             "initial": initial_answer,
#             "final": final_answer,
#             "ground_truth": ground_truth
#         })

#     evaluate_results(results)


# if __name__ == "__main__":
#     run_system()





# from vqa_model import get_initial_answer
# from logic_engine import apply_logic
# from dataset_loader import load_vqa_dataset
# from evaluator import evaluate_results
# from utils import detect_objects_by_class
# from question_parser import extract_target_object


# def run_system():
#     dataset = load_vqa_dataset(limit=30)

#     results = []

#     for idx, data in enumerate(dataset):
#         image = data["image"]
#         question = data["question"]
#         ground_truth = data.get("answer", None)

#         print("\n🚀 Running Sample:", idx + 1)

#         # Step 1: Model (Intuition)
#         initial_answer = get_initial_answer(image, question)

#         # Step 2: Extract target object
#         target = extract_target_object(question)

#         # Step 3: Object Detection
#         if target:
#             detected_objects = detect_objects_by_class(image, target)
#         else:
#             detected_objects = None

#         # Step 4: Logic Layer (only if detection exists)
#         if detected_objects is not None:
#             final_answer = apply_logic(initial_answer, detected_objects)
#         else:
#             final_answer = initial_answer  # fallback

#         # Step 5: Debug Output
#         print("\n==============================")
#         print(f"🖼️ Image Path       : {image}")
#         print(f"❓ Question          : {question}")
#         print(f"🎯 Target Object    : {target}")
#         print(f"🔍 YOLO Count       : {detected_objects}")
#         print(f"🤖 Initial Answer   : {initial_answer}")
#         print(f"🧠 Final Answer     : {final_answer}")

#         if ground_truth is not None:
#             print(f"✅ Ground Truth     : {ground_truth}")

#         print("==============================\n")

#         results.append({
#             "initial": initial_answer,
#             "final": final_answer,
#             "ground_truth": ground_truth
#         })

#     # Step 6: Evaluation
#     evaluate_results(results)


# if __name__ == "__main__":
#     run_system()









from vqa_model import get_initial_answer
from logic_engine import apply_logic
from dataset_loader import load_vqa_dataset
from evaluator import evaluate_results
from utils import detect_objects_by_class, detect_all_objects
from question_parser import extract_target_object


def run_system():
    # 🔥 Load dataset (no manual answers required)
    dataset = load_vqa_dataset()

    results = []

    print("\n🚀 STARTING TWO-STAGE VQA SYSTEM\n")

    for idx, data in enumerate(dataset):
        image = data["image"]
        question = data["question"]
        ground_truth = data.get("answer", None)

        print(f"\n🚀 Running Sample {idx + 1}/{len(dataset)}")

        try:
            # ==============================
            # STEP 1: VQA MODEL (INTUITION)
            # ==============================
            initial_answer = get_initial_answer(image, question)

            # ==============================
            # STEP 2: QUESTION PARSING
            # ==============================
            target = extract_target_object(question)

            # ==============================
            # STEP 3: OBJECT DETECTION (YOLO)
            # ==============================
            if target:
                detected_objects = detect_objects_by_class(image, target)
            else:
                detected_objects = detect_all_objects(image)

            # ==============================
            # STEP 4: LOGIC CORRECTION
            # ==============================
            final_answer = apply_logic(initial_answer, detected_objects)

        except Exception as e:
            print(f"❌ Error processing image: {image}")
            print(f"⚠️ {e}")
            continue

        # ==============================
        # STEP 5: DEBUG OUTPUT
        # ==============================
        print("\n==============================")
        print(f"🖼️ Image Path       : {image}")
        print(f"❓ Question          : {question}")
        print(f"🎯 Target Object    : {target}")
        print(f"🔍 YOLO Count       : {detected_objects}")
        print(f"🤖 Initial Answer   : {initial_answer}")
        print(f"🧠 Final Answer     : {final_answer}")

        if ground_truth is not None:
            print(f"✅ Ground Truth     : {ground_truth}")

        print("==============================\n")

        results.append({
            "initial": initial_answer,
            "final": final_answer,
            "ground_truth": ground_truth
        })

    # ==============================
    # STEP 6: EVALUATION
    # ==============================
    print("\n📊 FINAL EVALUATION\n")
    evaluate_results(results)


if __name__ == "__main__":
    run_system()