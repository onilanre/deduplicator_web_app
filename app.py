import os
from flask import Flask, render_template, request, send_file
from werkzeug.utils import secure_filename
from docx_deduplicator import remove_duplicate_paragraphs

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        uploaded_file = request.files['file']
        if uploaded_file.filename.endswith('.docx'):
            filename = secure_filename(uploaded_file.filename)
            input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            uploaded_file.save(input_path)

            output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'cleaned_' + filename)
            remove_duplicate_paragraphs(input_path, output_path)

            return render_template('result.html', filename='cleaned_' + filename)
        else:
            return "Only .docx files are supported", 400
    return render_template('index.html')

@app.route('/download/<filename>')
def download_file(filename):
    return send_file(os.path.join(app.config['UPLOAD_FOLDER'], filename), as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
