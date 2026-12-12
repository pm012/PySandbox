# Write simple sync decorator with parameter, which will catch exceptions and retry function execution n times. If all attempts fail, raise the last exception.

import functools
from typing import Callable, Any


attempts_counter = 0  # Global counter to track attempts for the synchronous function

def re_try(n: int = 3):
    if n < 1:
        raise ValueError("n must be greater than 0")
    
    def decorator(func: Callable[..., Any])-> Callable[..., Any]:
        @functools.wraps(func)
        def sync_wrapper(*args: Any, **kwargs: Any)-> Any:            
            for i in range(n):
                try:
                    return func(*args, **kwargs)
                except Exception as e:                    
                    print(f"[SYNC] Attempt {i + 1} failed: {e}")
                    if i == n - 1:
                        raise
        return sync_wrapper
    return decorator

@re_try(3)
def sync_flaky_task(x: int)-> str:
    global attempts_counter
    attempts_counter += 1
    # Imitattion of failing on the first two attempts
    if attempts_counter < 3:
        raise ConnectionError("Temporary network failure")
    return f"Success on attempt {attempts_counter}! Result: {x}"


def main():
    print("---Test1: Synchronous function with success on the 3rd attempt---")
    re_sync = sync_flaky_task(42)
    print("Result: ", re_sync, "\n")

    

if __name__ == "__main__":    
    main()