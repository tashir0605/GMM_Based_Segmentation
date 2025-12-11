# import os
# import cv2
# import numpy as np
# from flask import Flask, render_template, request, redirect, url_for, send_from_directory
# from werkzeug.utils import secure_filename
# from utils import createData, train, test, segmented

# # Initialize Flask App
# app = Flask(__name__)

# # Configuration
# UPLOAD_FOLDER = 'static/uploads'
# RESULT_FOLDER = 'static/results'
# ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.config['RESULT_FOLDER'] = RESULT_FOLDER

# # Ensure directories exist
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# os.makedirs(RESULT_FOLDER, exist_ok=True)

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# def process_image(filepath, filename):
#     # 1. Load Image
#     img_src = cv2.imread(filepath)
    
#     # Resize if image is too large (optional, but good for web speed)
#     # img_src = cv2.resize(img_src, (0,0), fx=0.5, fy=0.5) 

#     w, h, d = img_src.shape
    
#     # Create a copy for segmentation so we don't overwrite the original view
#     img_for_seg = img_src.copy()

#     # 2. Prepare Data (Logic from your main.py)
#     n_samples = w * h
#     num_patches = 100 # Keep your original parameter
    
#     print("Creating Data...")
#     samples, imtest = createData(img_src, n_samples)
    
#     print("Training GMM...")
#     gmm, dpgmm = train(num_patches, samples, n_samples, w, h)
    
#     print("Testing/Predicting...")
#     lab1, lab2 = test(samples, gmm, dpgmm)
    
#     print("Segmenting...")
#     # Using lab1 (GMM) for the output, you can switch to lab2 if preferred
#     seg_result = segmented(img_for_seg, samples, lab1, 7, w, h)
    
#     # 3. Save Output
#     output_filename = f"seg_{filename}"
#     output_path = os.path.join(app.config['RESULT_FOLDER'], output_filename)
#     cv2.imwrite(output_path, seg_result)
    
#     return output_filename

# @app.route('/', methods=['GET', 'POST'])
# def index():
#     if request.method == 'POST':
#         # Check if the post request has the file part
#         if 'file' not in request.files:
#             return redirect(request.url)
        
#         file = request.files['file']
        
#         if file.filename == '':
#             return redirect(request.url)
        
#         if file and allowed_file(file.filename):
#             filename = secure_filename(file.filename)
#             filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#             file.save(filepath)
            
#             # Run the segmentation logic
#             result_filename = process_image(filepath, filename)
            
#             return render_template('index.html', 
#                                    original_image=filename, 
#                                    segmented_image=result_filename)

#     return render_template('index.html')

# if __name__ == '__main__':
#     app.run(debug=True, port=5000)


# import os
# import cv2
# import numpy as np
# from flask import Flask, render_template, request, redirect, url_for
# from werkzeug.utils import secure_filename
# from utils import createData, train, test, segmented

# # Initialize Flask App
# app = Flask(__name__)

# # Configuration
# UPLOAD_FOLDER = 'static/uploads'
# RESULT_FOLDER = 'static/results'
# ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.config['RESULT_FOLDER'] = RESULT_FOLDER

# # Ensure directories exist
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# os.makedirs(RESULT_FOLDER, exist_ok=True)

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# def process_image(filepath, filename):
#     # 1. Load Image
#     img_src = cv2.imread(filepath)
    
#     # Resize for speed (Optional: Remove if you want full resolution)
#     # img_src = cv2.resize(img_src, (0,0), fx=0.5, fy=0.5) 

#     w, h, d = img_src.shape
#     img_for_seg = img_src.copy()

#     # 2. Prepare Data
#     n_samples = w * h
#     num_patches = 100 
    
#     # Logic from main.py
#     samples, imtest = createData(img_src, n_samples)
#     gmm, dpgmm = train(num_patches, samples, n_samples, w, h)
#     lab1, lab2 = test(samples, gmm, dpgmm)
    
#     # Segmenting
#     seg_result = segmented(img_for_seg, samples, lab1, 7, w, h)
    
#     # 3. Save Output
#     output_filename = f"seg_{filename}"
#     output_path = os.path.join(app.config['RESULT_FOLDER'], output_filename)
#     cv2.imwrite(output_path, seg_result)
    
#     return output_filename

# @app.route('/', methods=['GET', 'POST'])
# def index():
#     if request.method == 'POST':
#         # CHECK 1: Look for 'image' (matches your HTML name="image")
#         if 'image' not in request.files:
#             return render_template('index.html', error_message="No file part found.")
        
#         file = request.files['image']
        
#         if file.filename == '':
#             return render_template('index.html', error_message="No selected file.")
        
#         if file and allowed_file(file.filename):
#             filename = secure_filename(file.filename)
#             filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#             file.save(filepath)
            
#             try:
#                 # Run the segmentation logic
#                 result_filename = process_image(filepath, filename)
                
#                 # CHECK 2: Generate full URLs for the template
#                 org_url = url_for('static', filename='uploads/' + filename)
#                 seg_url = url_for('static', filename='results/' + result_filename)
                
#                 return render_template('index.html', 
#                                        original_image=org_url, 
#                                        segmented_image=seg_url)
#             except Exception as e:
#                  return render_template('index.html', error_message=f"Error processing image: {str(e)}")

#         else:
#             return render_template('index.html', error_message="File type not allowed. Please upload PNG, JPG, or JPEG.")

#     return render_template('index.html')

# if __name__ == '__main__':
#     app.run(debug=True, port=5000)

import os
import cv2
import numpy as np
import requests
from flask import Flask, render_template, request, url_for
from werkzeug.utils import secure_filename
from utils import createData, train, test, segmented

# Initialize Flask App
app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'static/uploads'
RESULT_FOLDER = 'static/results'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['RESULT_FOLDER'] = RESULT_FOLDER

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def download_image_from_url(url):
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        # Extract filename or create a generic one
        filename = secure_filename(url.split("/")[-1])
        if not allowed_file(filename):
            filename = "downloaded_image.jpg"
            
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        return filepath, filename
    except Exception as e:
        return None, None

def process_image(filepath, filename):
    # 1. Load Image
    img_src = cv2.imread(filepath)
    if img_src is None:
        raise ValueError("Could not load image.")

    # Resize for speed if image is too large (Optional optimization)
    if img_src.shape[0] > 1000 or img_src.shape[1] > 1000:
        img_src = cv2.resize(img_src, (0,0), fx=0.5, fy=0.5)

    w, h, d = img_src.shape
    img_for_seg = img_src.copy()

    # 2. Prepare Data
    n_samples = w * h
    num_patches = 100 
    
    # Logic from utils.py
    samples, imtest = createData(img_src, n_samples)
    gmm, dpgmm = train(num_patches, samples, n_samples, w, h)
    lab1, lab2 = test(samples, gmm, dpgmm)
    
    # Segmenting
    seg_result = segmented(img_for_seg, samples, lab1, 7, w, h)
    
    # 3. Save Output
    output_filename = f"seg_{filename}"
    output_path = os.path.join(app.config['RESULT_FOLDER'], output_filename)
    cv2.imwrite(output_path, seg_result)
    
    return output_filename

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        filepath = None
        filename = None
        error = None

        # CHECK 1: File Upload
        if 'image' in request.files and request.files['image'].filename != '':
            file = request.files['image']
            if allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
            else:
                error = "File type not allowed. Please upload PNG, JPG, or JPEG."

        # CHECK 2: URL Upload (if no file)
        elif 'image_url' in request.form and request.form['image_url']:
            url = request.form['image_url']
            filepath, filename = download_image_from_url(url)
            if not filepath:
                error = "Could not download image from the provided URL."

        else:
            error = "No file or URL provided."

        if filepath and not error:
            try:
                result_filename = process_image(filepath, filename)
                
                org_url = url_for('static', filename='uploads/' + filename)
                seg_url = url_for('static', filename='results/' + result_filename)
                
                return render_template('index.html', 
                                       original_image=org_url, 
                                       segmented_image=seg_url,
                                       result_filename=result_filename)
            except Exception as e:
                 error = f"Error processing image: {str(e)}"
        
        return render_template('index.html', error_message=error)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)