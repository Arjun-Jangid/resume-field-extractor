
import json
from config import GROUND_TRUTH_PATH, PREDICTIONS_PATH


def normalize_text(value):
    if value is None:
        return ""

    return str(value).strip().lower()


def evaluate_name(ground_truth, prediction):
    return normalize_text(ground_truth) == normalize_text(prediction)


def evaluate_email(ground_truth, prediction):
    return normalize_text(ground_truth) == normalize_text(prediction)


def evaluate_experience(ground_truth, prediction, difference=0.1):

    if ground_truth is None and prediction is None:
        return True

    if ground_truth is None or prediction is None:
        return False

    return abs(float(ground_truth) - float(prediction)) <= difference


def evaluate_skills(ground_truth, prediction):

    actual = {
        normalize_text(skill) for skill in ground_truth
    }

    predicted = {
        normalize_text(skill) for skill in prediction
    }

    if not actual and not predicted:
        return 1.0, 1.0, 1.0

    if not actual or not predicted:
        return 0.0, 0.0, 0.0

    true_positive = len(actual & predicted)

    precision = true_positive / len(predicted)
    recall = true_positive / len(actual)

    if precision + recall == 0:
        f1 = 0.0
    else:
        f1 = 2 * precision * recall / (precision + recall)

    return precision, recall, f1


def main():

    with open(GROUND_TRUTH_PATH, "r") as f:
        ground_truth = json.load(f)

    with open(PREDICTIONS_PATH, "r") as f:
        predictions = json.load(f)

    total = len(ground_truth)

    name_correct = 0
    email_correct = 0
    experience_correct = 0

    skill_precision = []
    skill_recall = []
    skill_f1 = []

    failures = []


    for actual in ground_truth:

        resume_id = actual["resume_id"]

        predicted = predictions.get(resume_id)

        if predicted is None:
            failures.append(resume_id)
            continue

        name_match = evaluate_name(
            actual.get("name"),
            predicted.get("name")
        )

        email_match = evaluate_email(
            actual.get("email"),
            predicted.get("email")
        )

        experience_match = evaluate_experience(
            actual.get("total_experience"),
            predicted.get("total_experience")
        )

        precision, recall, f1 = evaluate_skills(
            actual.get("skills", []),
            predicted.get("skills", [])
        )

        name_correct += name_match
        email_correct += email_match
        experience_correct += experience_match

        skill_precision.append(precision)
        skill_recall.append(recall)
        skill_f1.append(f1)

        if not name_match or not email_match or not experience_match or f1 < 1:
            failures.append(resume_id)

    evaluated = sum(
        1 for actual in ground_truth
        if actual["resume_id"] in predictions
    )

    if evaluated == 0:
        print("No resumes were evaluated.")
        return

    print("\nEVALUATION RESULTS-")

    print(f"Total resumes: {total}")
    print(f"Successfully evaluated: {evaluated}")

    print("\nField Accuracy:")

    print(
        f"Name accuracy: "
        f"{name_correct / evaluated * 100:.2f}%"
    )

    print(
        f"Email accuracy: "
        f"{email_correct / evaluated * 100:.2f}%"
    )

    print(
        f"Experience accuracy: "
        f"{experience_correct / evaluated * 100:.2f}%"
    )

    print("\nSkills Metrics (Macro Average):")

    print(
        f"Precision: "
        f"{sum(skill_precision) / len(skill_precision) * 100:.2f}%"
    )

    print(
        f"Recall: "
        f"{sum(skill_recall) / len(skill_recall) * 100:.2f}%"
    )

    print(
        f"F1 Score: "
        f"{sum(skill_f1) / len(skill_f1) * 100:.2f}%"
    )

    print("\nResumes with failures:")
    print(failures)



main()
