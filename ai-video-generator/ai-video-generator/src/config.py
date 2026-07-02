#!/usr/bin/env python3
"""
⚙️ Configuration Module
Central configuration and settings management.
"""

import os
import json
from typing import Dict, Any

class Config:
    """Configuration manager for AI Video Generator"""
    
    DEFAULT_CONFIG = {
        # API Keys
        'api_keys': {
            'replicate': '',
            'elevenlabs': '',
            'stability': '',
            'openai': '',
            'anthropic': ''
        },
        
        # Video Defaults
        'video': {
            'model': 'svd',
            'style': 'cinematic',
            'quality': '1080p',
            'duration': 5,
            'fps': 24,
            'aspect_ratio': '16:9',
            'motion_strength': 0.5,
            'guidance_scale': 7.5,
            'negative_prompt': 'blurry, low quality, distorted, deformed'
        },
        
        # Voice Defaults
        'voice': {
            'enabled': True,
            'provider': 'gtts',
            'language': 'en',
            'speed': 1.0,
            'pitch': 1.0,
            'volume': 1.0,
            'gender': 'female'
        },
        
        # Background Music
        'music': {
            'enabled': False,
            'type': 'ambient',
            'volume': 0.3
        },
        
        # Effects
        'effects': {
            'enabled': True,
            'transition': 'fade',
            'filter': 'none',
            'color_grading': 'cinematic',
            'film_grain': False,
            'lens_flare': False,
            'vignette': True
        },
        
        # Export
        'export': {
            'format': 'mp4',
            'quality': 'high',
            'resolution': '1080p',
            'fps': 24,
            'output_dir': './output'
        },
        
        # UI Settings
        'ui': {
            'theme': 'dark',
            'accent_color': 'purple',
            'language': 'en'
        },
        
        # Paths
        'paths': {
            'output_dir': './output',
            'projects_dir': './projects',
            'temp_dir': './temp',
            'cache_dir': './cache'
        }
    }
    
    def __init__(self, config_file: str = 'config.json'):
        self.config_file = config_file
        self.config = self._load_config()
        
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file or create default"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading config: {e}")
                return self.DEFAULT_CONFIG.copy()
        else:
            return self.DEFAULT_CONFIG.copy()
    
    def save(self):
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any):
        """Set configuration value"""
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
    
    def reset(self):
        """Reset to default configuration"""
        self.config = self.DEFAULT_CONFIG.copy()
        self.save()
    
    def get_api_key(self, provider: str) -> str:
        """Get API key for provider"""
        return self.config.get('api_keys', {}).get(provider, '')
    
    def set_api_key(self, provider: str, key: str):
        """Set API key for provider"""
        if 'api_keys' not in self.config:
            self.config['api_keys'] = {}
        self.config['api_keys'][provider] = key
        self.save()
    
    def get_video_settings(self) -> Dict[str, Any]:
        """Get video generation settings"""
        return self.config.get('video', {})
    
    def get_voice_settings(self) -> Dict[str, Any]:
        """Get voice synthesis settings"""
        return self.config.get('voice', {})
    
    def get_export_settings(self) -> Dict[str, Any]:
        """Get export settings"""
        return self.config.get('export', {})
    
    def get_path(self, name: str) -> str:
        """Get path from config"""
        path = self.config.get('paths', {}).get(name, '')
        if path and not os.path.isabs(path):
            # Make relative paths relative to config file location
            base_dir = os.path.dirname(os.path.abspath(self.config_file))
            path = os.path.join(base_dir, path)
        return path
    
    def ensure_directories(self):
        """Create all required directories"""
        dirs = [
            self.get_path('output_dir'),
            self.get_path('projects_dir'),
            self.get_path('temp_dir'),
            self.get_path('cache_dir')
        ]
        
        for dir_path in dirs:
            if dir_path:
                os.makedirs(dir_path, exist_ok=True)


# Global config instance
_config = None

def get_config() -> Config:
    """Get global config instance"""
    global _config
    if _config is None:
        _config = Config()
    return _config

def reset_config():
    """Reset global config"""
    global _config
    if _config:
        _config.reset()
    _config = Config()


if __name__ == "__main__":
    # Test config
    config = Config()
    
    # Set an API key
    config.set_api_key('replicate', 'test_key_123')
    
    # Get settings
    print("Video Settings:", config.get_video_settings())
    print("Voice Settings:", config.get_voice_settings())
    
    # Ensure directories
    config.ensure_directories()
    
    print("Config test complete!")
