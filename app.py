from flask import Flask, render_template, request, url_for
import os
import cv2
import random

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = 'static/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Create folder if not exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route('/', methods=['GET', 'POST'])
def home():
    uploaded_image = None
    processed_image = None
    prediction = None

    if request.method == 'POST':
        file = request.files['file']

        if file and file.filename != "":
            # Save uploaded file
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)

            # Read image
            img = cv2.imread(filepath)

            # Convert to grayscale
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            # Edge detection
            edges = cv2.Canny(gray, 100, 200)

            # Save processed image
            processed_path = os.path.join(app.config['UPLOAD_FOLDER'], 'processed.png')
            cv2.imwrite(processed_path, edges)

            # URLs for display
            uploaded_image = url_for('static', filename='uploads/' + file.filename)
            processed_image = url_for('static', filename='uploads/processed.png')

            # Fake AI prediction
            if edges.mean() > 50:
                 prediction = "Abnormal"
            else:
                 prediction = "Normal"

    return render_template('index.html',
                           uploaded_image=uploaded_image,
                           processed_image=processed_image,
                           prediction=prediction)


if __name__ == '__main__':
    app.run(debug=True)
