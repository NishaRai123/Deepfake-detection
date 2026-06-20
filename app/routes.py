import os
from flask import Blueprint, render_template, request, redirect, url_for, current_app, jsonify, flash
from werkzeug.utils import secure_filename
from app.utils import allowed_file
from app.model import predict_media

bp = Blueprint('main', __name__)

@bp.route('/')
def home():
    return render_template('home.html')

@bp.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        # Check if the post request has the file part
        if 'file' not in request.files:
            flash('No file part')
            return redirect(request.url)
        
        file = request.files['file']
        
        # If the user does not select a file, the browser submits an
        # empty file without a filename.
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
            
        if file and allowed_file(file.filename, current_app.config['ALLOWED_EXTENSIONS']):
            filename = secure_filename(file.filename)
            upload_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(upload_path)
            
            # Check if it's a video based on extension
            is_video = filename.rsplit('.', 1)[1].lower() == 'mp4'
            
            # Redirect to results page
            return redirect(url_for('main.results', filename=filename, is_video=is_video))
        else:
            flash('Invalid file format. Please upload JPG, PNG, or MP4.')
            return redirect(request.url)
            
    return render_template('upload.html')

@bp.route('/results/<filename>')
def results(filename):
    upload_folder = current_app.config['UPLOAD_FOLDER']
    file_path = os.path.join(upload_folder, filename)
    
    if not os.path.exists(file_path):
        flash('File not found.')
        return redirect(url_for('main.upload'))
        
    is_video = filename.rsplit('.', 1)[1].lower() == 'mp4'
    
    # Run the predictor
    model_path = current_app.config['MODEL_PATH']
    prediction = predict_media(file_path, is_video=is_video, model_path=model_path)
    
    # Generate static upload URL path for frontend rendering
    media_url = url_for('static', filename=f'uploads/{filename}')
    
    return render_template(
        'results.html', 
        filename=filename, 
        prediction=prediction, 
        media_url=media_url,
        is_video=is_video
    )

@bp.route('/demo')
def demo():
    # We define standard sample items that will display in the gallery.
    # Note that these will map to files in the static folder or samples directory.
    # To simplify, we will put the demo samples in `app/static/samples` so they can be loaded easily.
    # Let's list these samples here.
    samples = [
        {
            'id': 'real_face_1',
            'title': 'Original Portrait (Female)',
            'type': 'image',
            'filename': 'real_face_1.jpg',
            'description': 'High-resolution professional camera capture of a human face.',
            'category': 'REAL',
            'path': 'images/real_face_1.jpg'
        },
        {
            'id': 'fake_face_1',
            'title': 'Spliced Profile (Male)',
            'type': 'image',
            'filename': 'deepfake_face_1.jpg',
            'description': 'AI-generated face superimposed on a real background image.',
            'category': 'FAKE',
            'path': 'images/deepfake_face_1.jpg'
        },
        {
            'id': 'real_face_2',
            'title': 'Outdoor Casual Shot (Male)',
            'type': 'image',
            'filename': 'real_face_2.jpg',
            'description': 'Standard phone camera photograph with typical outdoor lighting.',
            'category': 'REAL',
            'path': 'images/real_face_2.jpg'
        },
        {
            'id': 'fake_face_2',
            'title': 'Generative GAN Portrait',
            'type': 'image',
            'filename': 'deepfake_face_2.jpg',
            'description': 'Fully synthetic portrait generated using a StyleGAN network.',
            'category': 'FAKE',
            'path': 'images/deepfake_face_2.jpg'
        },
        {
            'id': 'real_video_1',
            'title': 'Interview Snippet',
            'type': 'video',
            'filename': 'real_video_1.mp4',
            'description': 'Authentic video clip recording a speaking subject.',
            'category': 'REAL',
            'path': 'videos/real_video_1.mp4'
        },
        {
            'id': 'fake_video_1',
            'title': 'AI Lip-Sync Forgery',
            'type': 'video',
            'filename': 'deepfake_video_1.mp4',
            'description': 'Video altered using audio-driven facial reenactment.',
            'category': 'FAKE',
            'path': 'videos/deepfake_video_1.mp4'
        }
    ]
    return render_template('demo.html', samples=samples)

@bp.route('/api/detect', methods=['POST'])
def api_detect():
    """API endpoint for one-click demo testing and custom AJAX detection calls."""
    data = request.get_json() or {}
    sample_path = data.get('path')
    is_video = data.get('is_video', False)
    
    if not sample_path:
        return jsonify({'status': 'error', 'message': 'No path provided'}), 400
        
    # Build complete path to the sample file
    # We will copy sample files to `app/static/samples` so they are publicly queryable,
    # and we can run predictions on them.
    base_dir = current_app.config['BASE_DIR']
    full_path = os.path.join(base_dir, 'app', 'static', 'samples', sample_path)
    
    if not os.path.exists(full_path):
        # Fallback to general samples folder if not in static
        full_path = os.path.join(base_dir, 'samples', sample_path)
        
    if not os.path.exists(full_path):
        return jsonify({
            'status': 'error', 
            'message': f'Sample file not found: {sample_path}'
        }), 404
        
    model_path = current_app.config['MODEL_PATH']
    prediction = predict_media(full_path, is_video=is_video, model_path=model_path)
    
    # Return verification details
    return jsonify(prediction)
