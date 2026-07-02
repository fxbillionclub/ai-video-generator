#!/usr/bin/env python3
"""
🌐 AI Video Generator - Web Version
Flask web application for AI video generation.
"""

import os
import sys
import json
import base64
import threading
from datetime import datetime
from io import BytesIO

from flask import Flask, render_template, request, jsonify, send_file, Response
from werkzeug.utils import secure_filename

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.ai_video_engine import create_video_engine
from src.voice_engine import create_voice_engine
from src.video_processor import create_video_processor
from src.script_writer import create_script_writer
from src.batch_processor import create_batch_processor

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'output'
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max

# Create folders
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# Initialize engines
video_engine = create_video_engine()
voice_engine = create_voice_engine()
video_processor = create_video_processor()
script_writer = create_script_writer()
batch_processor = create_batch_processor()

# Store active generations
active_generations = {}

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate_video():
    """Generate video from prompt"""
    data = request.get_json()
    
    if not data or 'prompt' not in data:
        return jsonify({'error': 'Prompt is required'}), 400
    
    prompt = data['prompt']
    style = data.get('style', 'cinematic')
    quality = data.get('quality', '720p')
    duration = data.get('duration', 5)
    voice_enabled = data.get('voice_enabled', True)
    voice_language = data.get('voice_language', 'en')
    
    # Generate ID
    gen_id = f"gen_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    # Store generation info
    active_generations[gen_id] = {
        'status': 'processing',
        'progress': 0,
        'prompt': prompt
    }
    
    # Start generation in background
    def generate():
        try:
            # Generate video
            active_generations[gen_id]['progress'] = 10
            video_result = video_engine.generate_video(
                prompt=prompt,
                style=style,
                quality=quality,
                duration=duration,
                progress_callback=lambda p, m: update_progress(gen_id, p, m)
            )
            
            # Generate voice if enabled
            if voice_enabled and video_result.get('success'):
                active_generations[gen_id]['progress'] = 70
                voice_result = voice_engine.generate_speech(
                    text=prompt[:500],
                    language=voice_language
                )
                
                # Combine video and audio
                if voice_result.get('success'):
                    active_generations[gen_id]['progress'] = 90
                    combined = video_processor.combine_audio_video(
                        video_path=video_result['video_path'],
                        audio_path=voice_result['audio_path']
                    )
            
            active_generations[gen_id]['progress'] = 100
            active_generations[gen_id]['status'] = 'completed'
            active_generations[gen_id]['result'] = video_result
            
        except Exception as e:
            active_generations[gen_id]['status'] = 'failed'
            active_generations[gen_id]['error'] = str(e)
    
    thread = threading.Thread(target=generate)
    thread.daemon = True
    thread.start()
    
    return jsonify({
        'generation_id': gen_id,
        'status': 'started'
    })

@app.route('/api/status/<gen_id>')
def get_status(gen_id):
    """Get generation status"""
    if gen_id not in active_generations:
        return jsonify({'error': 'Generation not found'}), 404
    
    return jsonify(active_generations[gen_id])

@app.route('/api/result/<gen_id>')
def get_result(gen_id):
    """Get generation result"""
    if gen_id not in active_generations:
        return jsonify({'error': 'Generation not found'}), 404
    
    gen = active_generations[gen_id]
    
    if gen['status'] != 'completed':
        return jsonify({'error': 'Generation not complete'}), 400
    
    return jsonify(gen['result'])

@app.route('/api/script/generate', methods=['POST'])
def generate_script():
    """Generate script from prompt"""
    data = request.get_json()
    
    if not data or 'prompt' not in data:
        return jsonify({'error': 'Prompt is required'}), 400
    
    result = script_writer.generate_script(
        prompt=data['prompt'],
        script_type=data.get('type', 'narrative'),
        tone=data.get('tone', 'professional'),
        duration=data.get('duration', 60)
    )
    
    return jsonify(result)

@app.route('/api/batch/add', methods=['POST'])
def batch_add():
    """Add job to batch queue"""
    data = request.get_json()
    
    if not data or 'prompt' not in data:
        return jsonify({'error': 'Prompt is required'}), 400
    
    job_id = batch_processor.add_job(
        prompt=data['prompt'],
        style=data.get('style', 'cinematic'),
        quality=data.get('quality', '720p'),
        duration=data.get('duration', 5),
        voice_enabled=data.get('voice_enabled', True)
    )
    
    return jsonify({'job_id': job_id, 'status': 'added'})

@app.route('/api/batch/status')
def batch_status():
    """Get batch queue status"""
    return jsonify(batch_processor.get_queue_stats())

@app.route('/api/batch/jobs')
def batch_jobs():
    """Get all batch jobs"""
    return jsonify(batch_processor.get_all_jobs())

@app.route('/api/batch/start', methods=['POST'])
def batch_start():
    """Start batch processing"""
    data = request.get_json() or {}
    max_concurrent = data.get('max_concurrent', 1)
    
    batch_processor.start_processing(max_concurrent=max_concurrent)
    
    return jsonify({'status': 'started'})

@app.route('/api/batch/stop', methods=['POST'])
def batch_stop():
    """Stop batch processing"""
    batch_processor.stop()
    return jsonify({'status': 'stopped'})

@app.route('/api/models')
def get_models():
    """Get available AI models"""
    return jsonify(video_engine.get_available_models())

@app.route('/api/voices')
def get_voices():
    """Get available voices"""
    return jsonify(voice_engine.get_available_voices())

@app.route('/api/languages')
def get_languages():
    """Get supported languages"""
    return jsonify(voice_engine.get_supported_languages())

@app.route('/api/styles')
def get_styles():
    """Get video styles"""
    styles = [
        {'id': 'cinematic', 'name': 'Cinematic', 'desc': 'Movie-quality with film grain'},
        {'id': 'realistic', 'name': 'Realistic', 'desc': 'Photorealistic scenes'},
        {'id': 'anime', 'name': 'Anime', 'desc': 'Japanese animation style'},
        {'id': '3d-cartoon', 'name': '3D Cartoon', 'desc': 'Pixar/Disney style'},
        {'id': 'abstract', 'name': 'Abstract', 'desc': 'Artistic abstract visuals'},
        {'id': 'photorealistic', 'name': 'Photorealistic', 'desc': 'Ultra realistic'},
        {'id': 'noir', 'name': 'Noir', 'desc': 'Black and white film'},
        {'id': 'vintage', 'name': 'Vintage', 'desc': 'Retro 70s aesthetic'}
    ]
    return jsonify(styles)

def update_progress(gen_id, progress, message):
    """Update generation progress"""
    if gen_id in active_generations:
        active_generations[gen_id]['progress'] = progress
        active_generations[gen_id]['message'] = message

# Error handlers
@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({'error': 'Server error'}), 500

# Start server
if __name__ == '__main__':
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║      🌐 AI VIDEO GENERATOR - WEB EDITION                    ║
    ║                                                              ║
    ║      Starting web server...                                  ║
    ║                                                              ║
    ║      Local:    http://localhost:5000                        ║
    ║      Network:  http://0.0.0.0:5000                          ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
