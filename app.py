import os
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv

load_dotenv()

try:
    from openai import OpenAI
except Exception:
    OpenAI = None

app = Flask(__name__)

TEMPLATES = {
    'email': 'Write a professional email based on the request.',
    'resume': 'Turn the request into achievement-focused resume bullets.',
    'product': 'Write a clear and persuasive product description based on the request.'
}


def get_client():
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key or OpenAI is None:
        return None
    return OpenAI(api_key=api_key)


@app.route('/')
def index():
    return render_template('index.html', templates=sorted(TEMPLATES.keys()))


@app.route('/api/generate', methods=['POST'])
def generate():
    payload = request.get_json(force=True)
    use_case = payload.get('use_case', 'email')
    tone = payload.get('tone', 'professional')
    user_input = (payload.get('user_input') or '').strip()

    if not user_input:
        return jsonify({'error': 'Please enter a request.'}), 400

    instruction = TEMPLATES.get(use_case, TEMPLATES['email'])
    prompt = (
        f'{instruction} Use a {tone} tone. First create a draft, then refine it for clarity, '\
        'and return only the final version.'
        f'\n\nUser request:\n{user_input}'
    )

    client = get_client()
    if client is None:
        if use_case == "email":
            output = f"""Subject: Follow-up Regarding Your Inquiry

            Dear [Recipient],

            Thank you for your message regarding "{user_input}".

            I appreciate the opportunity to follow up and provide clarity. Based on your request, I recommend reviewing the details carefully and taking the next appropriate steps.

            Please feel free to reach out if you need further assistance.

            Best regards,
            Michael Linn
            """

        elif use_case == "resume":
            output = f"""• Developed solutions related to {user_input}, improving efficiency and performance.
            • Collaborated with teams to implement structured workflows and deliver consistent results.
            • Demonstrated strong problem-solving skills in handling real-world scenarios.
            """

        elif use_case == "product":
            output = f"""{user_input}

            This product is designed to deliver exceptional value and performance. Built with quality and usability in mind, it offers a reliable solution for everyday needs.

            Experience the difference with a product crafted for both functionality and style.
            """

        else:
            output = f"Demo response for: {user_input}"
        
    else:
        response = client.chat.completions.create(
            model=os.getenv('OPENAI_MODEL', 'gpt-4o-mini'),
            messages=[
                {'role': 'system', 'content': 'You improve AI-generated content through multi-step refinement.'},
                {'role': 'user', 'content': prompt},
            ],
            temperature=0.6,
        )
        output = response.choices[0].message.content.strip()

    return jsonify({'output': output})


if __name__ == '__main__':
    app.run(debug=True)
