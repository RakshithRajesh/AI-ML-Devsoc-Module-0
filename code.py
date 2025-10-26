from openai import OpenAI
from tqdm import tqdm
import json
import os


def get_openai_client():
    api_key = os.getenv("OPENAI_API_KEY")
    return OpenAI(api_key=api_key)


def get_openai_response(messages, client, model="gpt-5-mini"):
    if isinstance(messages, str):
        messages = [{"role": "user", "content": messages}]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )

    return response.choices[0].message.content


with open("text.txt", "r") as file:
    text = file.read()

client = get_openai_client()
questions = text.split("\n")
response = {}

for question in tqdm(questions):
    response[question] = get_openai_response(question, client)

with open("response.json", "w") as file:
    json.dump(response, file)
