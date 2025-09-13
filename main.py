import os
import uuid
import requests
from dotenv import load_dotenv

load_dotenv()

def main():
    """
    Main function to run the USSD simulator.
    """


    url = os.getenv("URL")
    phone_number = os.getenv("PHONENUMBER")
    service_code = os.getenv("SERVICECODE")

    if not url:
        url = input("Please enter the URL: ")
    if not phone_number:
        phone_number = input("Please enter the phone number: ")
    if not service_code:
        service_code = input("Please enter the service code: ")


    while True:
        session_id = str(uuid.uuid4())
        text = ""

        print("\nNew session started. Session ID:", session_id)
        print(f"Phone Number: {phone_number}")
        print(f"Service Code: {service_code}")
        print(f"URL: {url}")

        print("----- USSD START -----")
        while True:
            response = make_request(url, session_id, phone_number, service_code, text)

            if response.startswith("CON"):
                response_text = response[4:]
                print(response_text)
                user_input = input("User input > ")
                if text:
                    text += "*" + user_input
                else:
                    text = user_input
            elif response.startswith("END"):
                response_text = response[4:]
                print(response_text)
                print("----- USSD END -----")
                break
            else:
                print("Invalid response from server:", response)
                break

        choice = input("Start a new session? (r/q): ")
        if choice.lower() == "q":
            break

def make_request(url, session_id, phone_number, service_code, text):
    """
    Makes a POST request to the USSD gateway.
    """
    data = {
        "sessionId": session_id,
        "phoneNumber": phone_number,
        "serviceCode": service_code,
        "text": text,
    }
    try:
        response = requests.post(url, data=data)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        return f"END Error: {e}"

if __name__ == "__main__":
    main()