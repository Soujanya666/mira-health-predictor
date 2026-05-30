import requests

def fetch_health_api(disease):

    try:

        url = f"https://api.fda.gov/drug/event.json?limit=1"

        response = requests.get(url)

        if response.status_code == 200:

            return f"AI Prediction: {disease}"

        else:

            return disease

    except:

        return disease