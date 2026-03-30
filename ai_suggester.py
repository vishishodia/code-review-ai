import requests

def get_ai_suggestion(code: str):
    prompt = f"""
    You are a senior software engineer.

    Analyze the following code:
    - Identify inefficiencies
    - Suggest better algorithms
    - Suggest optimized code improvements
    - Explain briefly

    Code:
    {code}
    """

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]

    except Exception as e:
        return f"AI service not available: {str(e)}"