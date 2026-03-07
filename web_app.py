import gradio as gr
import torch
import re
import os
import csv
from transformers import BertTokenizer, BertForSequenceClassification

# 1. Insert your working path here!
MODEL_PATH = "C:/Users/rog/Desktop/Sarcasm_Project/sarcasm_model"

print("Initializing Neural Engine...")
tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)
model = BertForSequenceClassification.from_pretrained(MODEL_PATH)
model.eval()

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def predict_sarcasm(headline):
    if not headline.strip():
        return IDLE_HTML, {"Error": "Empty Input"}

    clean_headline = clean_text(headline)
    inputs = tokenizer(clean_headline, return_tensors="pt", max_length=64, padding="max_length", truncation=True)
    
    with torch.no_grad():
        outputs = model(**inputs)
        
    probs = torch.nn.functional.softmax(outputs.logits, dim=1)
    sarcasm_prob = float(probs[0][1]) * 100
    real_prob = float(probs[0][0]) * 100
    
    raw_dict = {"🤨 SARCASTIC": sarcasm_prob, "📰 NOT SARCASTIC": real_prob}
    
    # Clean, transparent output layout
    html_output = f"""
    <div style="height: 100%; width: 100%; display: flex; flex-direction: column; justify-content: center;">
        <div class="label-row" style="color: #ff0055;">
            <span>🤨 SARCASTIC</span> <span class="pct">{sarcasm_prob:.1f}%</span>
        </div>
        <div class="battery-casing">
            <div class="battery-fill fill-pink" style="width: {sarcasm_prob}%;"></div>
        </div>

        <div class="label-row" style="color: #00ffcc; margin-top: 25px;">
            <span>📰 NOT SARCASTIC</span> <span class="pct">{real_prob:.1f}%</span>
        </div>
        <div class="battery-casing">
            <div class="battery-fill fill-cyan" style="width: {real_prob}%;"></div>
        </div>
    </div>
    """
    return html_output, raw_dict

def flag_result(headline, raw_data):
    if not headline.strip() or not raw_data or "Error" in raw_data:
        return "<span style='color: #ff0055; font-weight: bold; text-shadow: 0 0 8px rgba(255,0,85,0.6);'>⚠️ Sequence Empty!</span>"
    
    os.makedirs("flagged", exist_ok=True)
    file_path = "flagged/log.csv"
    file_exists = os.path.isfile(file_path)
    
    with open(file_path, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Headline", "Prediction_Data"])
        writer.writerow([headline, str(raw_data)])
        
    return "<span style='color: #00ffcc; font-weight: bold; text-shadow: 0 0 8px rgba(0,255,204,0.6);'>✅ Data logged to Neural Network!</span>"

# The Initial HTML state
IDLE_HTML = """
<div style="height: 100%; width: 100%; display: flex; flex-direction: column; justify-content: center; align-items: center; position: relative;">
    <div class="scanning-laser"></div>
    <div class="idle-text">AWAITING DATA SEQUENCE...</div>
</div>
"""

# 2. THE CSS OVERRIDE
custom_css = """
/* Full Screen Cyber-Grid Background */
body, gradio-app {
    background-color: #030014 !important;
    background-image: 
        linear-gradient(rgba(0, 255, 204, 0.05) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 255, 204, 0.05) 1px, transparent 1px) !important;
    background-size: 40px 40px !important;
    animation: gridMove 15s linear infinite !important;
    min-height: 100vh !important;
    background-attachment: fixed !important;
    margin: 0 !important;
}
@keyframes gridMove { 0% { background-position: 0 0; } 100% { background-position: -40px -40px; } }

/* === THE GLASS SEPARATOR (RESTORED PREMIUM FEEL) === */
.glass-container {
    background: rgba(10, 10, 20, 0.75) !important;
    backdrop-filter: blur(24px) !important;
    border: 1px solid rgba(0, 255, 204, 0.25) !important;
    border-radius: 24px !important;
    padding: 40px !important;
    box-shadow: 0 0 40px rgba(0, 0, 0, 0.6), inset 0 0 20px rgba(0, 255, 204, 0.05) !important;
    margin-top: 5vh !important;
    margin-bottom: 5vh !important;
    animation: containerPulse 4s infinite alternate !important;
}
@keyframes containerPulse {
    0% { border-color: rgba(0, 255, 204, 0.2); box-shadow: 0 0 40px rgba(0,0,0,0.6), inset 0 0 20px rgba(0, 255, 204, 0.05); }
    100% { border-color: rgba(255, 0, 128, 0.3); box-shadow: 0 0 50px rgba(0,0,0,0.8), inset 0 0 30px rgba(255, 0, 128, 0.1); }
}

/* Hologram Title Text */
.hologram-text {
    background: linear-gradient(to right, #00ffcc, #00bfff, #ff00ff, #00ffcc);
    background-size: 200% auto;
    color: #fff;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: textFlow 3s linear infinite;
    font-size: 3.5em; font-weight: 900; text-align: center; margin-bottom: 0;
}
@keyframes textFlow { to { background-position: 200% center; } }

/* === THE HEADERS === */
.box-header {
    color: #00ffcc; font-family: 'Courier New', Courier, monospace; font-size: 1.1em; font-weight: bold;
    text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px; padding-left: 8px;
    border-left: 3px solid #00ffcc; text-shadow: 0 0 8px rgba(0, 255, 204, 0.5);
}

/* === LEFT SIDE: INPUT BOX FIX === */
.cyber-input {
    background: rgba(15, 5, 20, 0.8) !important;
    border: 1px solid rgba(0, 255, 204, 0.5) !important;
    border-radius: 12px !important;
    box-shadow: 0 0 25px rgba(0, 255, 204, 0.2), inset 0 0 15px rgba(0, 255, 204, 0.1) !important;
    height: 220px !important;
    padding: 0 !important;
    overflow: hidden !important;
    margin-bottom: 15px !important;
}
.cyber-input > div, .cyber-input .container { background: transparent !important; border: none !important; box-shadow: none !important; }
.cyber-input textarea {
    background: transparent !important; border: none !important; color: #00ffcc !important;
    font-family: 'Courier New', Courier, monospace !important; font-size: 1.1em !important;
    height: 220px !important; padding: 20px !important; resize: none !important; box-shadow: none !important;
}
.cyber-input textarea:focus { background: rgba(0, 255, 204, 0.05) !important; outline: none !important; }

/* === RIGHT SIDE: OUTPUT BOX FIX === */
.cyber-output {
    background: rgba(15, 5, 20, 0.8) !important;
    border: 1px solid rgba(0, 255, 204, 0.5) !important;
    border-radius: 12px !important;
    box-shadow: 0 0 25px rgba(0, 255, 204, 0.2), inset 0 0 15px rgba(0, 255, 204, 0.1) !important;
    height: 220px !important;
    padding: 20px !important;
    box-sizing: border-box !important;
    position: relative !important;
    overflow: hidden !important;
    margin-bottom: 15px !important;
}
.cyber-output > div, .cyber-output > div > div { background: transparent !important; border: none !important; box-shadow: none !important; height: 100% !important; }

/* === OUTPUT ANIMATIONS & BARS === */
.idle-text { color: #00ffcc; font-family: monospace; font-size: 1.2em; font-weight: bold; opacity: 0.6; animation: textPulse 1.5s infinite alternate; }
.scanning-laser { position: absolute; top: -10%; left: 0; width: 100%; height: 3px; background: #00ffcc; box-shadow: 0 0 20px 5px #00ffcc; animation: scanLine 2.5s ease-in-out infinite; z-index: 50; pointer-events: none; }
@keyframes scanLine { 0% { top: -10%; opacity: 0; } 15% { opacity: 1; } 85% { opacity: 1; } 100% { top: 110%; opacity: 0; } }

.label-row { display: flex; justify-content: space-between; font-weight: 900; font-size: 1.2em; margin-bottom: 8px; animation: textPulse 1.5s infinite alternate; }
@keyframes textPulse { 0% { text-shadow: 0 0 5px currentColor; } 100% { text-shadow: 0 0 20px currentColor; } }

.battery-casing { width: 100%; height: 25px; background: rgba(0,0,0,0.8); border: 2px solid #333; border-radius: 4px; overflow: hidden; position: relative; }
.battery-fill { height: 100%; transition: width 1s cubic-bezier(0.25, 0.8, 0.25, 1); background-image: repeating-linear-gradient(90deg, transparent, transparent 15px, rgba(0, 0, 0, 0.85) 15px, rgba(0, 0, 0, 0.85) 20px); }
.fill-pink { background-color: #ff0055; box-shadow: 0 0 20px #ff0055; }
.fill-cyan { background-color: #00ffcc; box-shadow: 0 0 20px #00ffcc; }

/* === BUTTONS ALIGNMENT & BORDER RADIUS === */
.action-btn { 
    height: 50px !important; 
    margin: 0 !important; 
    width: 100% !important; 
    border-radius: 12px !important; /* PERFECT BORDER RADIUS MATCH */
}
button.primary { background: linear-gradient(90deg, #00ffcc, #0088ff) !important; color: #000 !important; font-weight: 900 !important; text-transform: uppercase; letter-spacing: 2px; }
button.primary:hover { transform: scale(1.02) !important; box-shadow: 0 0 35px rgba(0, 255, 204, 0.8) !important; filter: brightness(1.2) !important; }
button.secondary { border: 2px solid #ff0055 !important; color: #ff0055 !important; background: transparent !important; font-weight: 800 !important; text-transform: uppercase; }
button.secondary:hover { background: rgba(255, 0, 85, 0.2) !important; box-shadow: 0 0 25px rgba(255, 0, 85, 0.6) !important; text-shadow: 0 0 8px #ff0055; color: #fff !important; }

/* General Styles */
h3, p, span, label { color: #e2e8f0 !important; }
.gr-samples .gr-sample { background: rgba(5, 5, 15, 0.6) !important; border: 1px solid rgba(0, 255, 204, 0.3) !important; color: #00ffcc !important; border-radius: 8px !important; transition: all 0.2s ease !important; }
.gr-samples .gr-sample:hover { background: rgba(0, 255, 204, 0.1) !important; border-color: #00ffcc !important; box-shadow: 0 0 10px rgba(0, 255, 204, 0.3) !important; }
"""

# 3. Build the UI
custom_theme = gr.themes.Monochrome(font=[gr.themes.GoogleFont("Inter"), "sans-serif"])

with gr.Blocks(theme=custom_theme, css=custom_css) as demo:
    raw_prediction_state = gr.State({})

    # Wrap the entire UI in our explicit Glass Container to guarantee the separator exists
    with gr.Column(elem_classes="glass-container"):
        gr.Markdown(
            """
            <div style="text-align: center; margin-bottom: 30px;">
                <h1 class="hologram-text">Sarcasm Detection AI</h1>
                <h3 style="color: #00ffcc !important; font-weight: 600; margin-top: 5px; text-transform: uppercase; letter-spacing: 2px; font-size: 0.9em;">Powered by Fine-Tuned BERT Architecture</h3>
                <p style="font-size: 1.1em; color: #94a3b8 !important; margin-top: 15px; max-width: 600px; margin-left: auto; margin-right: auto;">Enter a news headline below. The neural network will analyze the semantic context to determine if it is legitimate reporting or satire.</p>
            </div>
            """
        )
        
        with gr.Row():
            # LEFT COLUMN
            with gr.Column(scale=1):
                gr.HTML("<div class='box-header'>📝 Headline Input Data</div>")
                user_input = gr.Textbox(lines=6, placeholder="Initialize text sequence...", show_label=False, elem_classes="cyber-input", container=False)
                analyze_btn = gr.Button("Analyze Headline ⚡", variant="primary", elem_classes="action-btn")
                
                gr.Examples(
                    examples=[
                        "Federal Reserve announces half-point interest rate cut.",
                        "Local man bravely admits he couldn't care less about sports.",
                        "Study finds 85% of meetings could have been an email."
                    ],
                    inputs=user_input
                )
                
            # RIGHT COLUMN
            with gr.Column(scale=1):
                gr.HTML("<div class='box-header'>📊 AI Confidence Matrix</div>")
                output_display = gr.HTML(value=IDLE_HTML, elem_classes="cyber-output")
                flag_btn = gr.Button("Flag Anomaly 🚩", variant="secondary", elem_classes="action-btn")
                flag_status = gr.Markdown("") 

        gr.Markdown(
            """
            <hr style="border-color: rgba(255,255,255,0.1); margin-top: 30px;">
            <div style="text-align: center; color: #475569; font-size: 0.9em; font-weight: 500; text-transform: uppercase; letter-spacing: 1px;">
                System Architects: <span style="color: #00ffcc;">[User 1]</span> | <span style="color: #00ffcc;">[User 2]</span> | <span style="color: #00ffcc;">[User 3]</span> <br>
                Machine Learning Final Project • Version 1.0 • 2026
            </div>
            """
        )

    # Wire up the new flow
    analyze_btn.click(fn=predict_sarcasm, inputs=user_input, outputs=[output_display, raw_prediction_state])
    flag_btn.click(fn=flag_result, inputs=[user_input, raw_prediction_state], outputs=flag_status)

if __name__ == "__main__":
    print("Launching Mathematically Symmetrical Dashboard...")
    demo.launch()