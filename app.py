import gradio as gr

with gr.Blocks(fill_height=True) as demo:
    with gr.Sidebar():
        gr.Markdown("# Inference Provider")
        gr.Markdown("This Space showcases the Qwen/Qwen3-8B model, served by the featherless-ai API. Sign in with your Hugging Face account to use this API.")
        button = gr.LoginButton("Sign in")
    gr.load("models/Qwen/Qwen3-8B", accept_token=button, provider="featherless-ai")
    
demo.launch()