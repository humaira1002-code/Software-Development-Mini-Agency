from coder import Coder
from reviewer import Reviewer

class Supervisor:

    def __init__(self):
        self.coder = Coder()
        self.reviewer = Reviewer()

    def handle_request(self, prompt):

        print("Supervisor: Sending task to Coder")

        code = self.coder.write_code(prompt)

        print("\nSupervisor: Sending code to Reviewer")

        review = self.reviewer.review_code(code)

        if review == "issue":
            print("Reviewer found issue. Sending back to coder")
            code = self.coder.fix_code(code)

        return code