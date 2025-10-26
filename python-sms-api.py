import os
from twilio.rest import Client

# --- Your Account Credentials ---
# Best practice is to store these as environment variables,
# not hard-code them in your script.
#
# DO NOT post your real SID and Token to GitHub.
account_sid = "ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"  # From your Twilio dashboard
auth_token = "your_auth_token_xxxxxxxxxxxxxxxx"      # From your Twilio dashboard
twilio_phone_number = "+15551234567"               # Your virtual number from Twilio
your_verified_number = "+15557654321"              # Your personal, verified phone

# --- Create the API Client ---
try:
    client = Client(account_sid, auth_token)
except Exception as e:
    print(f"Error initializing Twilio client: {e}")
    exit()

# --- Send the Message ---
try:
    message = client.messages.create(
        body="Hello from my API! This is a test message. 👋", # The text you want to send
        from_=twilio_phone_number,                           # Your Twilio number
        to=your_verified_number                              # The recipient's number
    )

    print(f"Message sent successfully!")
    print(f"Message SID: {message.sid}") # The unique ID for the message

except Exception as e:
    print(f"Error sending message: {e}")
