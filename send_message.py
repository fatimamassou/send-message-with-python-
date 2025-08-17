import pywhatkit as kit

# Phone number (with country code)
phone_number = "+212766263995"  # replace with the real number

# Your message
message = "Hello 👋 this is a test message sent right now with Python!"

# Send instantly
kit.sendwhatmsg_instantly(phone_number, message)

print("Message sent!")
