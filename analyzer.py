import ast

def analyze_code(code: str):
    result = []
    issues = []

    # --- Loop detection ---
    loop_count = code.count("for") + code.count("while")
    if loop_count == 1:
        result.append("Single loop detected → O(n)")
    elif loop_count >= 2:
        result.append("Multiple loops detected → possible O(n²) or worse")
        issues.append("Consider using hashmaps or sets to reduce nested loop complexity")

    # --- Recursion detection ---
    if "def" in code:
        try:
            lines = code.strip().split("\n")
            for line in lines:
                if line.strip().startswith("def "):
                    func_name = line.strip().split("def ")[1].split("(")[0].strip()
                    # Check if function calls itself
                    body = code.split(line)[-1]
                    if func_name in body:
                        result.append(f"Recursion detected in '{func_name}'")
                        issues.append("Recursion can cause stack overflow on large inputs — consider iterative approach or memoization")
        except:
            pass

    # --- Sorting detection ---
    if ".sort(" in code or "sorted(" in code:
        result.append("Sorting operation detected → O(n log n)")

    # --- Large data structure patterns ---
    if "range(len(" in code:
        issues.append("Use 'enumerate()' instead of 'range(len(...))' — more Pythonic")

    if "append" in code and "for" in code:
        issues.append("Consider list comprehension instead of appending in a loop")

    # --- Global variable smell ---
    if "global " in code:
        issues.append("Avoid global variables — prefer passing parameters explicitly")

    return {
        "findings": result,
        "suggestions": issues
    }