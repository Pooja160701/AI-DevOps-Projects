import json


def parse_ai_response(response):

    try:
        return json.loads(response)

    except Exception as e:

        print(f"JSON Parse Error: {e}")

        return {
            "root_cause": "Unable to parse AI response",
            "confidence": 0,
            "recommendation": "",
            "prevention": "",
        }