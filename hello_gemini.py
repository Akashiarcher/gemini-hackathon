from dotenv import load_dotenv
load_dotenv()

from google import genai

client = genai.Client()
resp = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Reply with a single short sentence: hello from ASCII Seed Garden."
)
print(resp.text)
