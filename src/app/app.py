import requests


def print_response(response):
    print("Status Code:", response.status_code)
    print("Response:")

    try:
        data = response.json()
    except ValueError:
        print(response.text or "<empty response>")
    else:
        print(data)


url = "http://localhost:4000/api/whatsapp/send-message"

payload = {
    "phone": "917276127139",
    "message": "Welcome Bitspire Techify 🚀"
}

response = requests.post(url, json=payload)
print_response(response)
