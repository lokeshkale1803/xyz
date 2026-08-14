from flask import Flask, render_template, request, redirect, url_for
import os
from ela_logic import analyze_ela

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return redirect(request.url)
    
    file = request.files['file']
    if file.filename == '':
        return redirect(request.url)

    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        
        # Analyze the image
        output_filename = "ela_" + file.filename
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        analyze_ela(filepath, output_path)
        
        return render_template('index.html', 
                               original=file.filename, 
                               ela=output_filename)

if __name__ == '__main__':
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    app.run(debug=True)