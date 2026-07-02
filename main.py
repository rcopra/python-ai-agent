import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

def generate_content(client, messages):
    res = client.chat.completions.create(
    model="openrouter/free", 
    messages=messages,
    )

    if res.usage is None:
        raise RuntimeError("api request failed")

    return res

def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("API key missing, add an OPENROUTER_API_KEY var to a .env file and try again")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages=[
        {"role": "user", "content": args.user_prompt},
    ]

    res = generate_content(client, messages)


    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {res.usage.prompt_tokens}")
        print(f"Response tokens: {res.usage.completion_tokens}")
        print(res.choices[0].message.content)
    else: 
        print(res.choices[0].message.content)


if __name__ == "__main__":
    main()
