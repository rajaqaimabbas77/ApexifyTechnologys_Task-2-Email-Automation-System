#!/usr/bin/env python
# coding: utf-8

# In[3]:


# Task 2: Email Automation System 

# 20 predefined email addresses
emails = [
     "member1@gmail.com", "member2@gmail.com", "member3@gmail.com",
     "member4@gmail.com", "member5@gmail.com", "member6@gmail.com",
     "member7@gmail.com", "member8@gmail.com", "member9@gmail.com",
     "member10@gmail.com", "member11@gmail.com", "member12@gmail.com",
     "member13@gmail.com", "member14@gmail.com", "member15@gmail.com",
     "member16@gmail.com", "member17@gmail.com", "member18@gmail.com",
     "member19@gmail.com", "member20@gmail.com"

]

# Message to send
message = """Hello Everyone, 
This is an automated test message sent using Python.
The same message is being sent to all recipients.
"""

print("Starting Email Automation...\n")

# Loop through all emails and "send" the message
for email in emails:
    print(f"Email sent to {email}: {message}")

print("All emails processed successfully!")


# In[ ]:




