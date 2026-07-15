import os
import gradio as gr
from google import genai
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

# Create the Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Function to generate a story
def story_generator(prompt):
    story_prompt = f"""
    You are a creative AI story writer.

    Write a short, engaging story (150-200 words) based on the following prompt.

    Prompt:
    {prompt}

    The story should include:
    - A title
    - A beginning
    - A conflict
    - A satisfying ending
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=story_prompt
    )

    return response.text

# Gradio interface
demo = gr.Interface(
    fn=story_generator,
    inputs=gr.Textbox(
        label="Enter Story Prompt",
        placeholder="Example: A lonely astronaut discovers a hidden city on the Moon."
    ),
    outputs=gr.Textbox(
        label="Generated Story",
        lines=15
    ),
    title="📖 AI Story Generator",
    description="Enter a prompt and let AI create a short story."
)

demo.launch()