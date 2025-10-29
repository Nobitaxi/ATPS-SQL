from openai import OpenAI
BASE_URL = ""
API_SECRET_KEY = ""
DEEPSEEK_BASE_URL = ""
DEEPSEEK_API_SECRET_KEY = ""
import anthropic


def chat_completions3(query):
    client = OpenAI(api_key=API_SECRET_KEY, base_url=BASE_URL)
    resp = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system",
             "content": "You are an AI assistant that helps people"},
            {"role": "user", "content": query}
        ]
    )
    return resp.choices[0].message.content


def chat_completions4omini(query):
    client = OpenAI(api_key=API_SECRET_KEY, base_url=BASE_URL)
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system",
             "content": "You are an AI assistant that helps people"},
            {"role": "user", "content": query}
        ],
        temperature=0
    )
    return resp.choices[0].message.content

def chat_completions4omini_T(query):
    client = OpenAI(api_key=API_SECRET_KEY, base_url=BASE_URL)
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system",
             "content": "You are an AI assistant that helps people"},
            {"role": "user", "content": query}
        ],
        temperature=1
    )
    return resp.choices[0].message.content



def chat_completions4o(query):
    client = OpenAI(api_key=API_SECRET_KEY, base_url=BASE_URL)
    resp = client.chat.completions.create(
        model="gpt-4o-2024-08-06",
        messages=[
            {"role": "system",
             "content": "You are an AI assistant that helps people"},
            {"role": "user", "content": query}
        ],
        temperature=0
    )
    return resp.choices[0].message.content


def chat_completionsdeepseek(query):
    client = OpenAI(api_key=DEEPSEEK_API_SECRET_KEY, base_url=DEEPSEEK_BASE_URL)
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system",
             "content": "You are an AI assistant that helps people"},
            {"role": "user", "content": query}
        ],
        temperature=0.0
    )
    return resp.choices[0].message.content


def chat_completionclaude(query):
    client = anthropic.Anthropic(api_key=API_SECRET_KEY, base_url=BASE_URL)
    resp = client.messages.create(
        model="claude-3-5-haiku-20241022",
        max_tokens=128,
        messages=[
            {"role": "user", "content": query}
        ]
    )
    return resp.choices[0]['message']['content']

if __name__ == '__main__':
    # pass
    res = chat_completionsdeepseek("hi")
    print(res)