import time

# Start measuring time
start_time = time.perf_counter()

# Code block to measure
# Example operation: summing numbers from 1 to 1,000,000
result = sum(range(1, 1000001))

# End measuring time
end_time = time.perf_counter()

# Calculate execution time in milliseconds
execution_time_ms = (end_time - start_time) * 1000

print(f"Execution result: {result}")
print(f"Execution time: {execution_time_ms:.2f} milliseconds")