import os
import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

response = client.messages.create(
    model="claude-3-7-sonnet-20250219",
    max_tokens=1000,
    system="You are a helpful AI assistant specializing in Thai law.",
    messages=[
        {"role": "user", "content": "การทำพินัยกรรมต้องทำอย่างไร"}
    ]
)

print(response.content[0].text)