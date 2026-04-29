# ============================================
# Project 3: AI Chat App with Gradio UI
# Built with: Python, Groq API, Gradio
# Author: Anoop Kumar
# ============================================

# Step 1: Install required libraries
# Run this in terminal or Colab: pip install groq gradio

from groq import Groq
from google.colab import userdata
import gradio as gr

# Setup Groq client
client = Groq(api_key=userdata.get('GROQ_KEY'))

def chat(user_message, history):
    """Chat function with full conversation history"""
    # Build conversation history
    conversation = [
        {"role": "system", "content": "You are a helpful friendly assistant."}
    ]

    # Add past messages
    for human, ai in history:
        conversation.append({"role": "user", "content": human})
        conversation.append({"role": "assistant", "content": ai})

    # Add new message
    conversation.append({"role": "user", "content": user_message})

    # Get AI response
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation
    )

    return response.choices[0].message.content

# Launch the UI
demo = gr.ChatInterface(
    fn=chat,
    title="My AI Assistant 🤖",
    description="Ask me anything!",
    theme="soft"
)

demo.launch(share=True)
