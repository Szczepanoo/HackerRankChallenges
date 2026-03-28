def isNonTrivialRotation(s1, s2):
    
    if (s1 == s2):
        return 0
        
    
    for _ in range(len(s1)):
        
        temp = ""
        temp += s1[1:] + s1[0]
        s1 = temp
        
        if (s1 == s2):
            return 1

    return 0

def run_tests_isNonTrivialRotation():
    test_cases = [
        # Minimalne
        ("a", "a", 0),
        ("a", "b", 0),
        ("z", "z", 0),
        ("z", "a", 0),

        # Proste rotacje
        ("ab", "ba", 1),
        ("abc", "bca", 1),
        ("abc", "cab", 1),
        ("abcd", "bcda", 1),
        ("abcd", "cdab", 1),
        ("abcd", "dabc", 1),
        ("abcde", "cdeab", 1),
        ("abcde", "eabcd", 1),

        # Identyczne
        ("ab", "ab", 0),
        ("abc", "abc", 0),
        ("aaaa", "aaaa", 0),
        ("zzzzzz", "zzzzzz", 0),
        ("abcde", "abcde", 0),

        # Nie rotacje
        ("ab", "ac", 0),
        ("abc", "acb", 0),
        ("abcd", "abdc", 0),
        ("abcde", "abced", 0),
        ("abcde", "aecdb", 0),

        # Powtarzające się znaki
        ("aaab", "aaba", 1),
        ("aaab", "abaa", 1),
        ("aaab", "baaa", 1),
        ("aaaa", "aaaa", 0),
        ("abab", "baba", 1),
        ("abab", "abab", 0),
        ("aaaaab", "aabaaa", 1),
        ("aaaaab", "baaaaa", 1),

        # Prawie rotacje
        ("abcde", "abced", 0),
        ("abcde", "acdeb", 0),
        ("abcde", "baced", 0),
        ("abcdef", "abcfed", 0),

        # Dłuższe
        ("abcdefg", "defgabc", 1),
        ("abcdefg", "efgabcd", 1),
        ("abcdefg", "gabcdef", 1),
        ("abcdefg", "abcdefg", 0),
        ("abcdefg", "abcdgef", 0),

        # Rotacje o 1
        ("abcde", "bcdea", 1),
        ("abcde", "eabcd", 1),
        ("aaaaa", "aaaaa", 0),

        # Dużo powtórzeń
        ("aaaaabaaaa", "aaaabaaaaa", 1),
        ("aaaaabaaaa", "aaaaabaaaa", 0),
        ("bbbbba", "abbbbb", 1),
        ("bbbbba", "bbbbba", 0),

        # Tricky
        ("abcabc", "bcabca", 1),
        ("abcabc", "cabcab", 1),
        ("abcabc", "abcabc", 0),
        ("abcabc", "acbabc", 0),

        # Rotacja o n-1
        ("abcdef", "fabcde", 1),
        ("abcdef", "efabcd", 1),
        ("abcdef", "abcdef", 0),

        # Losowe
        ("qwerty", "ertyqw", 1),
        ("qwerty", "tyqwer", 1),
        ("qwerty", "qwerty", 0),
        ("qwerty", "qwetry", 0),
    ]

    passed = 0
    failed = 0

    for i, (s1, s2, expected) in enumerate(test_cases, 1):
        try:
            result = isNonTrivialRotation(s1, s2)
        except Exception as e:
            print(f"⚠️ [ERROR] Test {i}: ({s1}, {s2}) → wyjątek: {e}")
            failed += 1
            continue

        if result == expected:
            print(f"✅ [OK]    Test {i}: ({s1}, {s2}) → {result}")
            passed += 1
        else:
            print(f"❌ [FAIL]  Test {i}: ({s1}, {s2}) → {result}, expected: {expected}")
            failed += 1

    print("\n--- PODSUMOWANIE ---")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Total:  {len(test_cases)}")


run_tests_isNonTrivialRotation()
