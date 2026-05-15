import requests

BASE_URL = "http://localhost:8000"


def start_workflow(payload):

    try:

        response = requests.post(
            f"{BASE_URL}/workflow/start",
            json=payload
        )

        print("STATUS CODE:", response.status_code)
        print("RAW RESPONSE:")
        print(response.text)

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "error": str(e),
            "raw_response": response.text if 'response' in locals() else "No Response"
        }


def get_status(task_id):

    try:

        response = requests.get(
            f"{BASE_URL}/workflow/status/{task_id}"
        )

        print("STATUS CODE:", response.status_code)
        print("RAW RESPONSE:")
        print(response.text)

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "error": str(e),
            "raw_response": response.text if 'response' in locals() else "No Response"
        }