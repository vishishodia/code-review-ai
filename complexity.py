def estimate_complexity(code: str):
    for_count = code.count("for")
    while_count = code.count("while")
    total_loops = for_count + while_count

    has_recursion = False
    if "def" in code:
        try:
            lines = code.strip().split("\n")
            for line in lines:
                if line.strip().startswith("def "):
                    func_name = line.strip().split("def ")[1].split("(")[0].strip()
                    body = code.split(line)[-1]
                    if func_name in body:
                        has_recursion = True
        except:
            pass

    has_sort = ".sort(" in code or "sorted(" in code

    if total_loops == 0 and not has_recursion:
        complexity = "O(1)"
        explanation = "No loops or recursion — constant time"
    elif total_loops == 1 and not has_recursion:
        complexity = "O(n)"
        explanation = "Single loop — linear time"
    elif total_loops == 2:
        complexity = "O(n²)"
        explanation = "Two loops — likely quadratic time (nested or sequential)"
    elif total_loops >= 3:
        complexity = "O(n³) or worse"
        explanation = "Three or more loops — cubic or worse"
    elif has_recursion and not has_sort:
        complexity = "O(2ⁿ) worst case"
        explanation = "Recursion without memoization can be exponential"
    elif has_sort:
        complexity = "O(n log n)"
        explanation = "Sorting dominates — linearithmic time"
    else:
        complexity = "Unable to determine"
        explanation = "Complex pattern — manual review recommended"

    return {
        "complexity": complexity,
        "explanation": explanation
    }