from dotenv import load_dotenv
from google import genai
import sys

load_dotenv()


def main():
    if len(sys.argv) < 2:
        print(f"Usage: uv run {__name__} \"your prompt here\"")
        sys.exit(1)

    prompt = sys.argv[1]

    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    print(response.text)


if __name__ == "__main__":
    main()
