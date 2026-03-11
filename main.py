from supervisor import Supervisor

user_prompt = "Write python code to add two numbers"

supervisor = Supervisor()

final_code = supervisor.handle_request(user_prompt)

print("\nFinal Code:\n")
print(final_code)