def areBracketsProperlyMatched(code_snippet):
    
    bracket_list = []
    open_list = ["[","{","("]
    close_list = ["]","}",")"]

    for c in code_snippet:
        if c in open_list:
           bracket_list.append(c)
        
        elif c in close_list:
            if len(bracket_list) > 0:
                if bracket_list[-1] == open_list[(close_list.index(c))]:
                    bracket_list.pop()
                else:
                    return 0
            else:
                return 0
        else:
            continue
    
    return 1 if len(bracket_list) == 0 else 0
    

def run_tests():
    test_cases = [
    # --- podstawowe ---
    ("", 1),
    ("()", 1),
    ("[]", 1),
    ("{}", 1),

    # --- pojedyncze błędy ---
    ("(", 0),
    (")", 0),
    ("[", 0),
    ("]", 0),
    ("{", 0),
    ("}", 0),

    # --- proste kombinacje ---
    ("()[]{}", 1),
    ("([{}])", 1),
    ("({[]})", 1),

    # --- złe parowanie ---
    ("(]", 0),
    ("[}", 0),
    ("{)", 0),

    # --- złe nesting ---
    ("([)]", 0),
    ("{[}]", 0),
    ("((])", 0),

    # --- brak domknięcia ---
    ("(()", 0),
    ("[[]", 0),
    ("{{}", 0),

    # --- nadmiar zamknięć ---
    ("())", 0),
    ("[]]", 0),
    ("{}}", 0),

    # --- dłuższe poprawne ---
    ("(((())))", 1),
    ("[[[[]]]]", 1),
    ("{{{{}}}}", 1),

    # --- mieszane poprawne ---
    ("([]){}", 1),
    ("{([][])}", 1),
    ("[{()}([])]", 1),

    # --- mieszane błędne ---
    ("[(])", 0),
    ("{[(])}", 0),
    ("([{})]", 0),

    # --- z tekstem ---
    ("if (a > b) return a;", 1),
    ("if (a > b return a;", 0),
    ("arr[0] = (x + y);", 1),
    ("arr[0 = (x + y);", 0),

    # --- bardziej realistyczne ---
    ("if (a[0] > b[1]) { doSomething(); }", 1),
    ("if (a[0] > b[1]) { doSomething(); ", 0),
    ("function(x) { return [1,2,3]; }", 1),
    ("function(x { return [1,2,3]; }", 0),

    # --- zagnieżdżenia deep ---
    ("(((((((((())))))))))", 1),
    ("(((((((()))))))", 0),

    # --- tylko tekst ---
    ("hello world", 1),
    ("no brackets here!", 1),

    # --- edge tricky ---
    ("][" , 0),
    ("}{", 0),
    (")(", 0),

    # --- interleaving ---
    ("()()()()", 1),
    ("(()()())", 1),
    ("(()()()", 0),

    # --- mieszane + tekst ---
    ("for(i=0; i<n; i++) { arr[i] = (i+1); }", 1),
    ("for(i=0; i<n; i++) { arr[i] = (i+1; }", 0),

    # --- dziwne ale poprawne ---
    ("{[()]}[({})]", 1),

    # --- dziwne ale błędne ---
    ("{[()]}[({})", 0),
    ("{[()]}}", 0),
    ]

    passed = 0
    failed = 0

    for i, (input_str, expected) in enumerate(test_cases, 1):
        result = areBracketsProperlyMatched(input_str)

        if result == expected:
            print(f"✅ Test {i}: PASS | input='{input_str}' -> {result}")
            passed += 1
        else:
            print(f"❌ Test {i}: FAIL | input='{input_str}' | expected={expected}, got={result}")
            failed += 1

    print("\n--- SUMMARY ---")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")

run_tests()
