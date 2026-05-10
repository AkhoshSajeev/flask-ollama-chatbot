from flask import Flask, render_template, request, jsonify
import ollama

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('chat.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message')
    history = data.get('history', [])

    messages = [
        {'role': 'system', 'content': 'You are a helpful AI assistant.'}
    ] + history + [
        {'role': 'user', 'content': message}
    ]

    response = ollama.chat(
        model='llama3.2',
        messages=messages
    )

    return jsonify({
        'response': response['message']['content']
    })

if __name__ == '__main__':
    print("🚀 Starting AI Chat...")
    print("🌐 Open: http://localhost:5000")
    app.run(debug=True)
