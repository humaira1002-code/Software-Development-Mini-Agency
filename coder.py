class Coder:

    def write_code(self, prompt):
        print("Coder: Writing Python code...")

        code = """
def add_numbers(a, b):
    return a + b

print(add_numbers(5,3))
"""
        return code


    def fix_code(self, code):
        print("Coder: Fixing code...")

        fixed_code = """
def add_numbers(a, b):
    if not isinstance(a,int) or not isinstance(b,int):
        return "Invalid Input"
    return a + b

print(add_numbers(5,3))
"""
        return fixed_code