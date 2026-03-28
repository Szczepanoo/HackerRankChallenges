def findNextGreaterElementsWithDistance(readings):
    output = []
    
    for a in range(len(readings)):
        offset = 0
        i = 0
        for char in readings[a:]:
            if char > readings[a]:
                output.append([char,offset])
                break
            if i == len(readings[a:]) - 1:
                output.append([-1,-1])
                break
            i += 1
            offset += 1

    return output


def run_tests():
    test_cases = [
    # --- podstawowy przykład ---
    ([2, 1, 2, 4, 3], [[4, 3], [2, 1], [4, 1], [-1, -1], [-1, -1]]),

    # --- edge cases ---
    ([], []),
    ([1], [[-1, -1]]),

    # --- rosnące ---
    ([1, 2, 3, 4, 5], [[2,1],[3,1],[4,1],[5,1],[-1,-1]]),

    # --- malejące ---
    ([5, 4, 3, 2, 1], [[-1,-1]]*5),

    # --- wszystkie równe ---
    ([2, 2, 2, 2], [[-1,-1]]*4),

    # --- duplikaty ---
    ([2, 1, 2, 1, 2], [[-1,-1],[2,1],[-1,-1],[2,1],[-1,-1]]),

    # --- losowe małe ---
    ([3, 1, 4, 2], [[4,2],[4,1],[-1,-1],[-1,-1]]),
    ([1, 3, 2, 4], [[3,1],[4,2],[4,1],[-1,-1]]),

    # --- z zerami ---
    ([0, 1, 0, 2], [[1,1],[2,2],[2,1],[-1,-1]]),

    # --- liczby ujemne ---
    ([-1, -2, -3, 0], [[0,3],[0,2],[0,1],[-1,-1]]),
    ([-3, -2, -1], [[-2,1],[-1,1],[-1,-1]]),

    # --- mieszane ---
    ([4, 5, 2, 10, 8], [[5,1],[10,2],[10,1],[-1,-1],[-1,-1]]),

    # --- duże skoki ---
    ([1, 100, 2, 99, 3, 98], [[100,1],[-1,-1],[99,1],[-1,-1],[98,1],[-1,-1]]),

    # --- tylko jeden większy na końcu ---
    ([1,1,1,1,10], [[10,4],[10,3],[10,2],[10,1],[-1,-1]]),

    # --- większy tylko na początku (brak dla reszty) ---
    ([10,1,1,1], [[-1,-1],[-1,-1],[-1,-1],[-1,-1]]),

    # --- lokalne maksima ---
    ([2,5,1,6,3,7], [[5,1],[6,2],[6,1],[7,2],[7,1],[-1,-1]]),

    # --- zig-zag ---
    ([1,3,1,3,1,3], [[3,1],[-1,-1],[3,1],[-1,-1],[3,1],[-1,-1]]),

    # --- plateau + większy ---
    ([2,2,2,3], [[3,3],[3,2],[3,1],[-1,-1]]),

    # --- większy daleko ---
    ([1,2,1,1,1,5], [[2,1],[5,4],[5,3],[5,2],[5,1],[-1,-1]]),

    # --- brak większego mimo wzrostów lokalnych ---
    ([5,1,2,3,4], [[-1,-1],[2,1],[3,1],[4,1],[-1,-1]]),

    # --- powtarzające się maksima ---
    ([3,1,3,1,3], [[-1,-1],[3,1],[-1,-1],[3,1],[-1,-1]]),

    # --- single spike ---
    ([1,1,1,10,1,1], [[10,3],[10,2],[10,1],[-1,-1],[-1,-1],[-1,-1]]),

    # --- różne długości ---
    ([2,7], [[7,1],[-1,-1]]),
    ([7,2], [[-1,-1],[-1,-1]]),

    # --- większy zaraz obok ---
    ([1,5,3], [[5,1],[-1,-1],[-1,-1]]),

    # --- większy kilka dalej ---
    ([1,2,3,1,5], [[2,1],[3,1],[5,2],[5,1],[-1,-1]]),

    # --- trudniejsze ---
    ([6,8,0,1,3], [[8,1],[-1,-1],[1,1],[3,1],[-1,-1]]),

    # --- dłuższy przypadek ---
    ([1,3,2,5,4,7,6,9], [[3,1],[5,2],[5,1],[7,2],[7,1],[9,2],[9,1],[-1,-1]]),
    ]


    passed = 0
    failed = 0

    for i, (input_arr, expected) in enumerate(test_cases, 1):
        result = findNextGreaterElementsWithDistance(input_arr)

        if result == expected:
            print(f"✅ Test {i}: PASS | input={input_arr}")
            passed += 1
        else:
            print(f"❌ Test {i}: FAIL")
            print(f"   input:    {input_arr}")
            print(f"   expected: {expected}")
            print(f"   got:      {result}")
            failed += 1

    print("\n--- SUMMARY ---")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")

run_tests()

print(findNextGreaterElementsWithDistance([2,2,3]))