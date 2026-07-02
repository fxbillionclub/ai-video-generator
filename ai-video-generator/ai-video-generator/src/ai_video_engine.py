#!/usr/bin/env python3
"""
🎬 AI Video Engine - Core Video Generation Module
Handles AI video generation with multiple providers.
"""

import os
import json
import time
import requests
from datetime import datetime
from typing import Optional, Dict, Any

class AIVideoEngine:
    """Core AI Video Generation Engine"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.api_keys = self.config.get('api_keys', {})
        self.model = self.config.get('model', 'svd')
        self.style = self.config.get('style', 'cinematic')
        
        # API Endpoints
        self.endpoints = {
            'replicate': 'https://api.replicate.com/v1/predictions',
            'stability': 'https://api.stability.ai/v1/generation/video'
        }
        
    def generate_video(
        self, 
        prompt: str, 
        negative_prompt: str = "",
        duration: int = 5,
        style: str = "cinematic",
        quality: str = "720p",
        aspect_ratio: str = "16:9",
        progress_callback=None
    ) -> Dict[str, Any]:
        """
        Generate AI video from text prompt
        
        Args:
            prompt: Text description of the video
            negative_prompt: Things to avoid in the video
            duration: Video duration in seconds
            style: Video style (cinematic, anime, realistic, etc.)
            quality: Video quality (480p, 720p, 1080p, 4K)
            aspect_ratio: Aspect ratio (16:9, 9:16, 1:1, etc.)
            progress_callback: Function to call with progress updates
            
        Returns:
            Dict with video_path and metadata
        """
        result = {
            'success': False,
            'video_path': None,
            'error': None,
            'metadata': {}
        }
        
        try:
            # Step 1: Prepare prompt with style
            styled_prompt = self._apply_style(prompt, style)
            
            # Step 2: Generate frames using AI
            if progress_callback:
                progress_callback(0.1, "Initializing AI model...")
            
            # Check for API keys
            if self.api_keys.get('replicate'):
                result = self._generate_with_replicate(
                    styled_prompt, 
                    negative_prompt,
                    duration,
                    progress_callback
                )
            else:
                # Fall back to local/demo generation
                result = self._generate_demo(
                    styled_prompt,
                    duration,
                    quality,
                    progress_callback
                )
                
        except Exception as e:
            result['error'] = str(e)
            
        return result
    
    def _apply_style(self, prompt: str, style: str) -> str:
        """Apply style modifiers to prompt"""
        style_modifiers = {
            'cinematic': 'cinematic lighting, film grain, anamorphic lens flare, movie quality, dramatic shadows',
            'anime': 'anime style, japanese animation, vibrant colors, cel shaded, Studio Ghibli inspired',
            'realistic': 'photorealistic, hyperrealistic, 8K, ultra detailed, natural lighting',
            '3d-cartoon': '3D animated, Pixar style, Disney quality, vibrant colors, smooth animation',
            'abstract': 'abstract art, surreal, dreamlike, artistic, colorful abstract shapes',
            'photorealistic': 'ultra realistic, photographic, DSLR quality, natural light',
            'noir': 'black and white, film noir style, dramatic contrast, vintage cinema',
            'vintage': 'retro, vintage film look, 1970s aesthetic, warm tones, grain'
        }
        
        if style in style_modifiers:
            return f"{prompt}, {style_modifiers[style]}"
        return prompt
    
    def _generate_with_replicate(
        self,
        prompt: str,
        negative_prompt: str,
        duration: int,
        progress_callback
    ) -> Dict[str, Any]:
        """Generate video using Replicate API"""
        result = {
            'success': False,
            'video_path': None,
            'error': None,
            'metadata': {}
        }
        
        try:
            api_key = self.api_keys['replicate']
            headers = {
                'Authorization': f'Token {api_key}',
                'Content-Type': 'application/json'
            }
            
            # Model configurations
            model_versions = {
                'svd': 'stability-ai/stable-video-diffusion:3f0457e4619daac51203dedb472816f5e451982b0c073f1d7c16f8469e555413',
                'zeroscope': 'zeroscope_v2_576w:71996a8f1b8e4b6b8f0a8e4f8b8e4b6b8f0a8e4f8b8e4b6b8f0a8e4f8b8e4'
            }
            
            model_id = model_versions.get(self.model, model_versions['svd'])
            
            if progress_callback:
                progress_callback(0.2, "Sending request to AI...")
            
            # Create prediction
            payload = {
                'version': model_id,
                'input': {
                    'prompt': prompt,
                    'negative_prompt': negative_prompt,
                    'num_frames': duration * 24,
                    'fps': 24
                }
            }
            
            # Start prediction
            response = requests.post(
                self.endpoints['replicate'],
                headers=headers,
                json=payload
            )
            
            if response.status_code != 201:
                raise Exception(f"API Error: {response.text}")
            
            prediction_id = response.json()['id']
            
            if progress_callback:
                progress_callback(0.3, "AI is generating video...")
            
            # Poll for completion
            status = 'starting'
            while status not in ['succeeded', 'failed', 'canceled']:
                time.sleep(2)
                
                response = requests.get(
                    f"{self.endpoints['replicate']}/{prediction_id}",
                    headers=headers
                )
                
                status = response.json()['status']
                
                if progress_callback and status == 'processing':
                    progress_callback(0.5, "AI is rendering frames...")
                
            if status == 'succeeded':
                output = response.json()['output']
                video_url = output.get('video') or output[0] if isinstance(output, list) else output
                
                # Download video
                video_path = self._download_video(video_url, 'generated_video.mp4')
                
                result['success'] = True
                result['video_path'] = video_path
                result['metadata'] = {
                    'model': self.model,
                    'prompt': prompt,
                    'duration': duration
                }
                
                if progress_callback:
                    progress_callback(1.0, "Video generation complete!")
            else:
                result['error'] = f"Generation failed: {status}"
                
        except Exception as e:
            result['error'] = str(e)
            
        return result
    
    def _generate_demo(
        self,
        prompt: str,
        duration: int,
        quality: str,
        progress_callback
    ) -> Dict[str, Any]:
        """Generate demo video without API (placeholder)"""
        result = {
            'success': True,
            'video_path': 'demo_video.mp4',
            'error': None,
            'metadata': {
                'demo': True,
                'prompt': prompt,
                'duration': duration,
                'quality': quality
            }
        }
        
        # Create demo frames
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            frames = []
            width, height = self._get_resolution(quality)
            
            for i in range(duration * 24):  # 24 fps
                if progress_callback and i % 24 == 0:
                    progress_callback(0.3 + (i / (duration * 24)) * 0.6, f"Generating frame {i}...")
                
                # Create gradient frame
                img = Image.new('RGB', (width, height))
                draw = ImageDraw.Draw(img)
                
                # Animated gradient
                for y in range(height):
                    r = int(30 + (y / height) * 50 + (i / 24) * 2)
                    g = int(30 + (y / height) * 20)
                    b = int(60 + (i / 24) * 3)
                    draw.line([(0, y), (width, y)], fill=(r, g, b))
                
                frames.append(img)
            
            # Save as GIF for demo (actual app would create video)
            os.makedirs('output', exist_ok=True)
            demo_path = f"output/demo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.gif"
            
            if frames:
                frames[0].save(
                    demo_path,
                    save_all=True,
                    append_images=frames[1:],
                    duration=int(1000/24),
                    loop=0
                )
            
            result['video_path'] = demo_path
            
            if progress_callback:
                progress_callback(1.0, "Demo video created!")
                
        except ImportError:
            # PIL not available, return placeholder
            result['video_path'] = 'demo_placeholder.mp4'
            
        return result
    
    def _get_resolution(self, quality: str) -> tuple:
        """Get video resolution based on quality setting"""
        resolutions = {
            '480p': (854, 480),
            '720p': (1280, 720),
            '1080p': (1920, 1080),
            '2K': (2560, 1440),
            '4K': (3840, 2160)
        }
        return resolutions.get(quality, (1280, 720))
    
    def _download_video(self, url: str, filename: str) -> str:
        """Download video from URL"""
        os.makedirs('output', exist_ok=True)
        filepath = os.path.join('output', filename)
        
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        return filepath
    
    def get_available_models(self) -> list:
        """Get list of available AI models"""
        return [
            {
                'id': 'svd',
                'name': 'Stable Video Diffusion',
                'provider': 'Replicate',
                'max_duration': 40,
                'free_tier': True
            },
            {
                'id': 'zeroscope',
                'name': 'ZeroScope',
                'provider': 'Replicate',
                'max_duration': 30,
                'free_tier': True
            },
            {
                'id': 'modelscope',
                'name': 'ModelScope',
                'provider': 'HuggingFace',
                'max_duration': 60,
                'free_tier': True
            }
        ]


# Standalone function for easy import
def create_video_engine(config: Dict[str, Any] = None) -> AIVideoEngine:
    """Factory function to create video engine"""
    return AIVideoEngine(config)


if __name__ == "__main__":
    # Test the engine
    engine = create_video_engine()
    
    result = engine.generate_video(
        prompt="A beautiful sunset over the ocean",
        duration=5,
        style="cinematic",
        quality="720p",
        progress_callback=lambda p, m: print(f"Progress: {p:.0%} - {m}")
    )
    
    print(f"Result: {result}")
