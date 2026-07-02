import os
from dotenv import load_dotenv
from openai import OpenAI

def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("API key missing, add an OPENROUTER_API_KEY var to a .env file and try again")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    res = client.chat.completions.create(
        model="openrouter/free", 
        messages=[
            {
                "role": "user",
                "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
            }
        ]
    )
    
    if res.usage is None:
        raise RuntimeError("api request failed")

    print(f"Prompt tokens: {res.usage.prompt_tokens}")
    print(f"Response tokens: {res.usage.completion_tokens}")
    print(res.choices[0].message.content)

if __name__ == "__main__":
    main()
