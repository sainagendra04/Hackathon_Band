from openai import OpenAI

client = OpenAI(
    base_url="https://api.featherless.ai/v1",
    api_key="rc_e684245a6c6c470213adcd15fba36d5a29946775a6ac7c90c79c5584891d4a01",
)

response = client.chat.completions.create(
    model="Pclanglais/Brahe",
    max_tokens=4096,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the fastest way to get to the airport?"},
    ],
)

print(response.choices[0].message.content)