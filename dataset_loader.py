# from datasets import load_dataset
# import os

# def load_vqa_dataset(limit=30):
#     dataset = load_dataset("HuggingFaceM4/VQAv2", split=f"validation[:{limit}]")

#     os.makedirs("test_images", exist_ok=True)

#     processed_data = []

#     for i, data in enumerate(dataset):
#         question = data["question"]

#         # Only keep counting questions
#         if "how many" not in question.lower():
#             continue

#         image = data["image"]
#         answer = data["answers"][0]["answer"]

#         image_path = f"test_images/img_{i}.jpg"
#         image.save(image_path)

#         processed_data.append({
#             "image": image_path,
#             "question": question,
#             "answer": answer
#         })

#     return processed_data





# from datasets import load_dataset
# import os

# def load_vqa_dataset(limit=30):
#     dataset = load_dataset("ok_vqa", split=f"validation[:{limit}]")

#     os.makedirs("test_images", exist_ok=True)

#     processed_data = []

#     for i, data in enumerate(dataset):
#         question = data["question"]

#         # Filter counting questions
#         if "how many" not in question.lower():
#             continue

#         image = data["image"]
#         answers = data["answers"]

#         # Take most common answer
#         answer = answers[0]

#         image_path = f"test_images/img_{i}.jpg"
#         image.save(image_path)

#         processed_data.append({
#             "image": image_path,
#             "question": question,
#             "answer": answer
#         })

#     return processed_data





# from datasets import load_dataset
# import os

# def load_vqa_dataset(limit=20):
#     # dataset = load_dataset("beans", split=f"train[:{limit}]")  # ✅ always works

#     dataset = load_dataset("detection-datasets/coco", split="train[:20]")

#     os.makedirs("test_images", exist_ok=True)

#     processed_data = []

#     for i, data in enumerate(dataset):
#         image = data["image"]

#         image_path = f"test_images/img_{i}.jpg"
#         image.save(image_path)

#         # Controlled question
#         question = "How many objects are in the image?"

#         # Simulated ground truth
#         ground_truth = 1  # simple baseline

#         processed_data.append({
#             "image": image_path,
#             "question": question,
#             "answer": ground_truth
#         })

#     return processed_data





# from datasets import load_dataset
# import os

# def load_vqa_dataset(limit=10):
#     os.makedirs("test_images", exist_ok=True)

#     processed_data = []

#     # ✅ SMALL HF DATASET (SAFE)
#     dataset = load_dataset("beans", split=f"train[:{limit}]")

#     for i, data in enumerate(dataset):
#         image = data["image"]

#         image_path = f"test_images/hf_{i}.jpg"
#         image.save(image_path)

#         processed_data.append({
#             "image": image_path,
#             "question": "How many objects are in the image?",
#             "answer": 1
#         })

#     # 🔥 ADD YOUR OWN HARD IMAGES
#     illusion_images = [
#         "test_images/illusion_1.jpg",
#         "test_images/illusion_2.jpg",
#         "test_images/illusion_3.jpg"
#     ]

#     for img in illusion_images:
#         if os.path.exists(img):
#             processed_data.append({
#                 "image": img,
#                 "question": "How many people are in the image?",
#                 "answer": 2
#             })

#     return processed_data



import os

def generate_question(image_name):
    name = image_name.lower()

    if "car" in name:
        return "How many cars are in the image?"
    elif "illusion" in name:
        return "How many people are in the image?"
    elif "counting" in name:
        return "How many objects are in the image?"

    return "What is in the image?"


def load_vqa_dataset():
    folder = "test_images"
    dataset = []

    for file in os.listdir(folder):
        if file.endswith(".jpg"):
            image_path = os.path.join(folder, file)

            question = generate_question(file)

            dataset.append({
                "image": image_path,
                "question": question,
                "answer": None  # no manual GT
            })

    return dataset

