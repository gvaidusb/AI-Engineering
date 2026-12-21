import os 
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq 

load_dotenv()

my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("No API Key Found")

client=Groq(api_key=my_api_key)
model="openai/gpt-oss-20b"
role="user"
content="What should be my foods brand name?"

message_system={
    "role": "system",
    "content": "You are my brand manager for my food company?"
}

message={
    "role": role,
    "content": content
}

messages=[message_system, message]

response=client.chat.completions.create(model=model, messages=messages, temperature=2)
# print(response)

print("####################################################")

answer=response.choices[0].message.content
print(answer)