from google import genai

# Initialize the Gemini client
client = genai.Client()

# Initial conversation history
messages = [
    {
        'role': 'user',
        'content': 'Why is the sky blue?',
    },
    {
        'role': 'model',
        'content': "The sky is blue because of the way the Earth's atmosphere scatters sunlight.",
    },
    {
        'role': 'user',
        'content': 'What is the weather in Tokyo?',
    },
    {
        'role': 'model',
        'content': 'The weather in Tokyo is typically warm and humid during the summer months, with temperatures often exceeding 30°C (86°F). The city experiences a rainy season from June to September, with heavy rainfall and occasional typhoons. Winter is mild, with temperatures rarely dropping below freezing. The city is known for its high-tech and vibrant culture, with many popular tourist attractions such as the Tokyo Tower, Senso-ji Temple, and the bustling Shibuya district.',
    },
]

while True:
    user_input = input('Chat with history: ')
    
    # Create the chat history in the format Gemini expects
    history = []
    for msg in messages:
        if msg['role'] == 'user':
            history.append(msg['content'])
        else:
            history.append(msg['content'])
    
    # Add the current user input and generate response
    history.append(user_input)
    
    # Generate the response using Gemini
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=history
    )
    
    # Add the new messages to the history
    messages += [
        {'role': 'user', 'content': user_input},
        {'role': 'model', 'content': response.text},
    ]
    
    print(response.text + '\n')