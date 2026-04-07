from flask import Flask, render_template, request
import pdfplumber
from deep_translator import GoogleTranslator
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Extract text from PDF
def extract_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text()
    return text

@app.route('/', methods=['GET', 'POST'])
def index():
    translated_text = ""
    original_text = ""

    if request.method == 'POST':
        file = request.files['pdf_file']
        target_lang = request.form['language']

        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)

            # Extract text
            original_text = extract_text(filepath)

            # Translate text
            translated_text = GoogleTranslator(source='auto', target=target_lang).translate(original_text)

    return render_template('index.html', original=original_text, translated=translated_text)

if __name__ == '__main__':
    app.run(debug=True)
