from flask import Flask, render_template, request, Response
from openai import OpenAI
import json

app = Flask(__name__)

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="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"
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_awareness', methods=['POST'])
def get_awareness():
    data = request.get_json()
    city = data.get('city')

    def generate():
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

        for chunk in completion:
            if chunk.choices[0].delta.content is not None:
                yield chunk.choices[0].delta.content

    return Response(generate(), mimetype='text/plain')

if __name__ == '__main__':
    app.run(debug=True)