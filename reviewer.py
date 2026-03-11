class Reviewer:

    def review_code(self, code):
        print("Reviewer: Reviewing code...")

        if "input(" in code:
            print("Security issue detected")
            return "issue"

        print("No issues found")
        return "ok"