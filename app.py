import os
import gradio as gr
from google import genai

# Get Gemini API key from environment variable
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)


def translate_text(text, source_language, target_language):

    if not text.strip():
        return "Please enter some text to translate."

    prompt = f"""
You are a professional language translator.

Translate the following text from {source_language}
to {target_language}.

Text:
{text}

Instructions:
- Preserve the original meaning.
- Use natural and grammatically correct language.
- Do not add explanations.
- Return only the translated text.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"Error: {str(e)}"


with gr.Blocks(title="Language Translator Assistant") as app:

    gr.Markdown(
        """
        # 🌐 Language Translator Assistant

        Translate text between different languages using AI.
        """
    )

    input_text = gr.Textbox(
        label="Enter Text",
        placeholder="Type or paste your text here...",
        lines=6
    )

    with gr.Row():

        source_language = gr.Dropdown(
            choices=[
                "English",
                "Telugu",
                "Hindi",
                "Tamil",
                "Kannada",
                "Malayalam",
                "French",
                "Spanish",
                "German",
                "Japanese",
                "Chinese"
            ],
            value="English",
            label="Source Language"
        )

        target_language = gr.Dropdown(
            choices=[
                "English",
                "Telugu",
                "Hindi",
                "Tamil",
                "Kannada",
                "Malayalam",
                "French",
                "Spanish",
                "German",
                "Japanese",
                "Chinese"
            ],
            value="Telugu",
            label="Target Language"
        )

    with gr.Row():

        translate_button = gr.Button(
            "🔄 Translate",
            variant="primary"
        )

        clear_button = gr.Button(
            "🗑️ Clear"
        )

    output_text = gr.Textbox(
        label="Translated Text",
        lines=6,
        interactive=False
    )

    translate_button.click(
        fn=translate_text,
        inputs=[
            input_text,
            source_language,
            target_language
        ],
        outputs=output_text
    )

    clear_button.click(
        fn=lambda: ("", ""),
        inputs=[],
        outputs=[
            input_text,
            output_text
        ]
    )


app.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
