# Name: <Your Name> | Roll No: <Your Roll No> | Unit 2 | Q2.3
# Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def calculate(op, a, b=None):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b
    if op == "pow": return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log(a)
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation")


unary = {"sqrt", "log", "sin", "cos", "tan"}
print("Operations: + - * / pow sqrt log sin cos tan (angles in degrees) | 'q' to quit")

while True:
    op = input("\nOperation: ").strip().lower()
    if op == "q":
        break
    try:
        a = float(input("First number: "))
        b = None if op in unary else float(input("Second number: "))
        result = calculate(op, a, b)
    except NegativeSqrtError as e:
        print("Custom error:", e)
    except ZeroDivisionError:
        print("Error: division by zero")
    except OverflowError:
        print("Error: result too large")
    except ValueError as e:
        print("Value error:", e)
    else:
        print("Result:", result)
        history.append({"op": op, "a": a, "b": b, "result": result})
    finally:
        print(f"[Audit] Valid calculations so far: {len(history)}")

print("\n--- History ---")
for i, h in enumerate(history, 1):
    print(i, h)
