import pywhatkit as kit
import datetime

# Step 1: Set the recipient's phone number (with country code)
phone_number = "+212776655443"  # Replace with the actual number

# Step 2: Type your message
message = "Good Luck!"

# Step 3: Set the time to send the message (24-hour format)
now = datetime.datetime.now()
hour = now.hour
minute = now.minute + 1  # Send 2 minutes from now
 
# Step 4: Send the message
kit.sendwhatmsg(phone_number, message, hour, minute)
