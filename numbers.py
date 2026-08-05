import time

def is_even(n):

    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    return n % 2 == 0

def run_suite():
    print("--- Starting Big Program Test Suite ---")
    
    
    standard_tests = [10, 11, 0, -5, -8]
    print("\n[Standard Number Tests]")
    for val in standard_tests:
        print(f"Is {val} even? -> {is_even(val)}")
        
    print("\n[Big Number Performance Test]")
    big_even = 10**500_000  
    big_odd = big_even + 1
    
    start_time = time.time()
    even_check = is_even(big_even)
    odd_check = is_even(big_odd)
    end_time = time.time()
    
    print(f"Checked two 500,000-digit numbers.")
    print(f"Big Even Result: {even_check}")
    print(f"Big Odd Result: {odd_check}")
    print(f"Execution Time: {end_time - start_time:.6f} seconds")

    print("\n[Validation Error Test]")
    try:
        is_even("ten")
    except TypeError as e:
        print(f"Caught expected error: {e}")

if __name__ == '__main__':
    run_suite()
