
from dataclasses import dataclass
from typing import List


@dataclass
class Attempt:
    topic: str
    is_correct: bool
    attempts: int
    hints_used: int


class MasteryTracker:

    def calculate_mastery(
        self,
        attempts: List[Attempt]
    ) -> dict:

        if not attempts:
            return {
                "mastery_score": 0,
                "status": "Not Started"
            }

        total = len(attempts)

        # Calculate correctness percentage
        correct = sum(
            1 for a in attempts if a.is_correct
        )

        accuracy = (correct / total) * 100

        # Calculate first-attempt success
        first_try = sum(
            1 for a in attempts
            if a.is_correct and a.attempts == 1
        )

        consistency = (first_try / total) * 100

        # Calculate independent solving ability
        independent = sum(
            1 for a in attempts
            if a.hints_used == 0
        )

        independence = (independent / total) * 100

        # Weighted mastery score
        mastery = (
            accuracy * 0.60 +
            consistency * 0.20 +
            independence * 0.20
        )

        mastery = round(mastery, 2)

        if mastery >= 80:
            status = "Advanced"
        elif mastery >= 60:
            status = "Intermediate"
        elif mastery >= 40:
            status = "Beginner"
        else:
            status = "Needs Improvement"

        return {
            "mastery_score": mastery,
            "accuracy": round(accuracy, 2),
            "consistency": round(consistency, 2),
            "independence": round(independence, 2),
            "status": status
        }


# Example execution
if __name__ == "__main__":

    tracker = MasteryTracker()

    student_attempts = [
        Attempt("Arrays", True, 1, 0),
        Attempt("Arrays", True, 2, 1),
        Attempt("Arrays", False, 2, 2),
        Attempt("Arrays", True, 1, 0),
        Attempt("Arrays", True, 1, 0)
    ]

    result = tracker.calculate_mastery(
        student_attempts
    )

    print("DSA Mastery Report")
    print("------------------")

    for key, value in result.items():
        print(f"{key}: {value}")
