import time

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

start = time.perf_counter()
result = a * b
elapsed_ms = (time.perf_counter() - start) * 1000

print(f"{a} * {b} = {result}")
print(f"Took {elapsed_ms:.6f} ms")
