def binarySearch(nums, target):
    
    low = 0
    high = len(nums) - 1
    
    
    while low <= high:
        mid = (low + high) // 2
        
        if target == nums[mid]:
            return mid
    
        if target < nums[mid]:
            high = mid - 1
            
        if nums[mid] < target:
            low = mid + 1 
            
    return -1  


def run_tests_binarySearch():
    test_cases = [
    # --- edge cases ---
    ([], 5, -1),
    ([1], 1, 0),
    ([1], 2, -1),

    # --- small arrays ---
    ([1, 2], 1, 0),
    ([1, 2], 2, 1),
    ([1, 2], 3, -1),

    ([1, 3, 5], 1, 0),
    ([1, 3, 5], 3, 1),
    ([1, 3, 5], 5, 2),
    ([1, 3, 5], 4, -1),

    # --- typical cases ---
    ([1, 2, 3, 4, 5], 3, 2),
    ([1, 2, 3, 4, 5], 1, 0),
    ([1, 2, 3, 4, 5], 5, 4),
    ([1, 2, 3, 4, 5], 6, -1),

    # --- negatives ---
    ([-5, -3, -1, 0, 2], -3, 1),
    ([-5, -3, -1, 0, 2], 0, 3),
    ([-5, -3, -1, 0, 2], 1, -1),

    # --- larger gaps ---
    ([10, 20, 30, 40, 50], 30, 2),
    ([10, 20, 30, 40, 50], 35, -1),

    # --- duplicates ---
    ([1, 2, 2, 2, 3], 2, 1),  # akceptujemy dowolny indeks 1-3
    ([2, 2, 2, 2, 2], 2, 0),  # dowolny indeks 0-4
    ([2, 2, 2, 2, 2], 3, -1),

    # --- boundaries ---
    ([1, 2, 3, 4, 5, 6, 7], 1, 0),
    ([1, 2, 3, 4, 5, 6, 7], 7, 6),

    # --- even/odd length ---
    ([1, 2, 3, 4], 3, 2),
    ([1, 2, 3, 4, 5, 6], 4, 3),

    # --- single gap ---
    ([1, 3], 2, -1),

    # --- big numbers ---
    ([1000, 2000, 3000, 4000], 3000, 2),
    ([1000, 2000, 3000, 4000], 3500, -1),

    # --- stress style ---
    (list(range(0, 100, 2)), 42, 21),
    (list(range(0, 100, 2)), 43, -1),
    ]

    passed = 0
    failed = 0

    for i, (nums, target, expected) in enumerate(test_cases, 1):
        result = binarySearch(nums, target)

        # walidacja dla duplikatów
        if expected != -1 and nums:
            valid = (
                result != -1 and
                0 <= result < len(nums) and
                nums[result] == target
            )
        else:
            valid = (result == expected)

        if valid:
            print(f"✅ Test {i}: PASS | nums={nums}, target={target}, result={result}")
            passed += 1
        else:
            print(f"❌ Test {i}: FAIL | nums={nums}, target={target}, expected={expected}, got={result}")
            failed += 1

    print("\n--- SUMMARY ---")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")

run_tests_binarySearch()
