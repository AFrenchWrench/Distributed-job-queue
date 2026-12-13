from registry import TaskRegistry
from functions import fib, factorial

math_registry = TaskRegistry()
math_registry.add_task("fib", fib)
math_registry.add_task("factorial", factorial)

print(math_registry.get_task("fib")(9))