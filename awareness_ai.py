import os
from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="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"
)

while True:
    city = input("Enter a city name (or type 'stop' to exit): ").strip()
    if city.lower() == "stop":
        print("Exiting... stay safe and healthy!")
        break

    completion = client.chat.completions.create(
        model="nvidia/llama-3.1-nemotron-70b-instruct",
        messages=[{
            "role": "user",
            "content": f"Provide awareness about the major diseases commonly found in {city}."
        }],
        temperature=0.5,
        top_p=1,
        max_tokens=1024,
        stream=True
    )

    print(f"\n--- Disease Awareness for {city} ---\n")
    for chunk in completion:
        if chunk.choices[0].delta.content is not None:
            print(chunk.choices[0].delta.content, end="")
    print("\n" + "-" * 50 + "\n")
