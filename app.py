from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Constants
API_URL = "https://communication.onyxplatform.com/api/v1/external/organizations/1337/sources/200/utilization"
API_KEY = "comm_HVgg6JgcpH39_H7N7yiq44l6vwFVA-__E8Sp52fonqw"

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None

    if request.method == 'POST':
        # Retrieve form inputs
        lead_phone_number = request.form.get('lead_phone_number')
        state = request.form.get('state')
        zip_code = request.form.get('zip_code')
        external_id = request.form.get('external_id')  # Hidden field

        # Prepare headers and payload
        headers = {
            'Authorization': API_KEY,
            'Content-Type': 'application/json'
        }

        payload = {
            "lead_phone_number": lead_phone_number,
            "state": state,
            "zip_code": zip_code,
            "external_id": external_id
        }

        try:
            # Send POST request to Utilization API
            response = requests.post(API_URL, json=payload, headers=headers)
            response.raise_for_status()  # Raise error for bad status
            result = response.json()
        except requests.exceptions.RequestException as e:
            error = f"API request failed: {str(e)}"
        except ValueError:
            error = "Failed to parse JSON response from the API."

    return render_template('form.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)
