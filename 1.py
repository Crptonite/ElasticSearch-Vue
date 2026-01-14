# Using OpenAI's Python Library
from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
  model="gpt-4o", # Or another model
  messages=[
    {"role": "system", "content": "You are a creative storyteller who writes very short, magical bedtime stories."},
    {"role": "user", "content": "Write a one-sentence bedtime story about a shy unicorn."}
  ],
  max_tokens=50,
  temperature=0.7
)
print(response.choices[0].message.content)
