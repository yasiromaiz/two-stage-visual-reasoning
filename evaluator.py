def evaluate_results(results):
    correct_initial = 0
    correct_final = 0

    for r in results:
        gt = r["ground_truth"]

        try:
            initial = int(r["initial"])
        except:
            initial = -1

        try:
            final = int(str(r["final"]).split()[0])
        except:
            final = -1

        if initial == gt:
            correct_initial += 1

        if final == gt:
            correct_final += 1

    total = len(results)

    print("\n===== FINAL METRICS =====")
    print(f"Initial Accuracy: {correct_initial}/{total}")
    print(f"Final Accuracy: {correct_final}/{total}")