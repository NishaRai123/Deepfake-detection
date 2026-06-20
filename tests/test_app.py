import os
import sys
import pytest

# Append project root to sys.path so tests can find app
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.model import predict_media

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    with app.test_client() as client:
        yield client

def test_home_route(client):
    """Test that the homepage loads successfully."""
    response = client.get('/')
    assert response.status_code == 200
    assert b'Verify Media' in response.data
    assert b'Deepfake Detector' in response.data

def test_upload_route_get(client):
    """Test that the upload page loads successfully."""
    response = client.get('/upload')
    assert response.status_code == 200
    assert b'Media Authenticity Analyzer' in response.data

def test_demo_route(client):
    """Test that the demo gallery loads successfully."""
    response = client.get('/demo')
    assert response.status_code == 200
    assert b'Sample Media Laboratory' in response.data

def test_prediction_logic():
    """Test that our predict_media logic runs and returns correct structures on static files."""
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    sample_img_path = os.path.join(base_dir, 'app', 'static', 'samples', 'images', 'real_face_1.jpg')
    
    # Check that the test file exists
    assert os.path.exists(sample_img_path), f"Test image not found at {sample_img_path}"
    
    # Run prediction
    result = predict_media(sample_img_path, is_video=False)
    
    # Assert return structure
    assert result['status'] == 'success'
    assert 'is_fake' in result
    assert 'confidence' in result
    assert 'frame_count' in result
    assert 'frame_predictions' in result
    assert result['frame_count'] == 1
    assert 'spectral_anomaly' in result['frame_predictions'][0]['details']
