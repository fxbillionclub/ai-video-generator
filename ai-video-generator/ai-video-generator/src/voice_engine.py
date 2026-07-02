#!/usr/bin/env python3
"""
🎤 Voice Engine - Text-to-Speech Module
Handles voice synthesis with multiple providers.
"""

import os
import json
import base64
import time
import requests
from datetime import datetime
from typing import Optional, Dict, Any

class VoiceEngine:
    """Voice Synthesis Engine with multiple providers"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.api_keys = self.config.get('api_keys', {})
        self.provider = self.config.get('voice_provider', 'gtts')
        self.language = self.config.get('language', 'en')
        self.speed = self.config.get('speed', 1.0)
        self.pitch = self.config.get('pitch', 1.0)
        self.volume = self.config.get('volume', 1.0)
        
        # Language code mappings
        self.lang_codes = {
            'en': 'en', 'hi': 'hi', 'es': 'es', 'fr': 'fr', 'de': 'de',
            'ja': 'ja', 'ko': 'ko', 'zh-CN': 'zh-CN', 'zh': 'zh-CN',
            'pt': 'pt', 'it': 'it', 'ru': 'ru', 'ar': 'ar',
            'nl': 'nl', 'pl': 'pl', 'tr': 'tr', 'sv': 'sv',
            'da': 'da', 'no': 'no', 'fi': 'fi', 'id': 'id'
        }
        
    def generate_speech(
        self,
        text: str,
        language: str = None,
        speed: float = None,
        output_path: str = None,
        voice_type: str = "female",
        progress_callback=None
    ) -> Dict[str, Any]:
        """
        Generate speech from text
        
        Args:
            text: Text to convert to speech
            language: Language code (en, hi, es, etc.)
            speed: Speech speed (0.5 to 2.0)
            output_path: Path to save audio file
            voice_type: Voice type (female, male, child)
            progress_callback: Progress callback function
            
        Returns:
            Dict with audio_path and metadata
        """
        result = {
            'success': False,
            'audio_path': None,
            'error': None,
            'metadata': {}
        }
        
        try:
            lang = language or self.language
            spd = speed or self.speed
            
            # Create output path if not provided
            if not output_path:
                os.makedirs('output', exist_ok=True)
                output_path = f"output/voice_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"
            
            if progress_callback:
                progress_callback(0.1, "Preparing text...")
            
            # Choose provider
            if self.api_keys.get('elevenlabs') and self.provider == 'elevenlabs':
                result = self._generate_elevenlabs(text, lang, spd, output_path, voice_type, progress_callback)
            elif self.api_keys.get('azure'):
                result = self._generate_azure(text, lang, spd, output_path, voice_type, progress_callback)
            else:
                # Use free gTTS
                result = self._generate_gtts(text, lang, spd, output_path, progress_callback)
                
        except Exception as e:
            result['error'] = str(e)
            
        return result
    
    def _generate_gtts(
        self,
        text: str,
        language: str,
        speed: float,
        output_path: str,
        progress_callback
    ) -> Dict[str, Any]:
        """Generate speech using gTTS (Free)"""
        result = {
            'success': False,
            'audio_path': None,
            'error': None,
            'metadata': {'provider': 'gTTS', 'language': language}
        }
        
        try:
            if progress_callback:
                progress_callback(0.3, "Converting text to speech...")
            
            from gtts import gTTS
            
            # Map language code
            lang_code = self.lang_codes.get(language, language)
            
            # gTTS doesn't support speed directly, use slow for slower speeds
            tts = gTTS(
                text=text[:500],  # gTTS limit
                lang=lang_code,
                slow=speed < 0.8
            )
            
            if progress_callback:
                progress_callback(0.7, "Saving audio file...")
            
            tts.save(output_path)
            
            result['success'] = True
            result['audio_path'] = output_path
            
            if progress_callback:
                progress_callback(1.0, "Speech generation complete!")
                
        except Exception as e:
            result['error'] = f"gTTS Error: {str(e)}"
            
        return result
    
    def _generate_elevenlabs(
        self,
        text: str,
        language: str,
        speed: float,
        output_path: str,
        voice_type: str,
        progress_callback
    ) -> Dict[str, Any]:
        """Generate speech using ElevenLabs API"""
        result = {
            'success': False,
            'audio_path': None,
            'error': None,
            'metadata': {'provider': 'ElevenLabs', 'language': language}
        }
        
        try:
            api_key = self.api_keys['elevenlabs']
            
            if progress_callback:
                progress_callback(0.2, "Connecting to ElevenLabs...")
            
            # Get voice ID based on type
            voice_ids = {
                'female': 'EXAVITQu4vr4xnSDxMaL',  # Bella
                'male': 'VR6AewLTigWG4xSOukaG',    # Arnold
                'child': 'pFZP5JQG7iBojDFBj11a'     # Nicole
            }
            
            voice_id = voice_ids.get(voice_type, voice_ids['female'])
            
            # API request
            headers = {
                'xi-api-key': api_key,
                'Content-Type': 'application/json'
            }
            
            payload = {
                'text': text[:5000],
                'voice_id': voice_id,
                'speed': speed
            }
            
            if progress_callback:
                progress_callback(0.5, "Generating speech...")
            
            response = requests.post(
                f'https://api.elevenlabs.io/v1/text-to-speech/{voice_id}',
                headers=headers,
                json=payload
            )
            
            if response.status_code != 200:
                raise Exception(f"ElevenLabs API Error: {response.text}")
            
            if progress_callback:
                progress_callback(0.8, "Saving audio file...")
            
            # Save audio
            with open(output_path, 'wb') as f:
                f.write(response.content)
            
            result['success'] = True
            result['audio_path'] = output_path
            
            if progress_callback:
                progress_callback(1.0, "Speech generation complete!")
                
        except Exception as e:
            result['error'] = str(e)
            
        return result
    
    def _generate_azure(
        self,
        text: str,
        language: str,
        speed: float,
        output_path: str,
        voice_type: str,
        progress_callback
    ) -> Dict[str, Any]:
        """Generate speech using Azure Speech API"""
        result = {
            'success': False,
            'audio_path': None,
            'error': None,
            'metadata': {'provider': 'Azure', 'language': language}
        }
        
        # Azure TTS implementation placeholder
        # Would require azure-cognitiveservices-speech package
        result['error'] = "Azure TTS not configured"
        return result
    
    def get_available_voices(self, language: str = 'en') -> list:
        """Get list of available voices for a language"""
        # Basic voices from gTTS
        basic_voices = [
            {'id': 'default', 'name': 'Default Voice', 'gender': 'female', 'provider': 'gTTS'}
        ]
        
        # ElevenLabs voices (if API key available)
        if self.api_keys.get('elevenlabs'):
            elevenlabs_voices = [
                {'id': 'EXAVITQu4vr4xnSDxMaL', 'name': 'Bella', 'gender': 'female', 'provider': 'ElevenLabs'},
                {'id': 'VR6AewLTigWG4xSOukaG', 'name': 'Arnold', 'gender': 'male', 'provider': 'ElevenLabs'},
                {'id': 'pFZP5JQG7iBojDFBj11a', 'name': 'Nicole', 'gender': 'child', 'provider': 'ElevenLabs'},
                {'id': 'TX3LPaxmHKxFdv7VOQHJ', 'name': 'Daniel', 'gender': 'male', 'provider': 'ElevenLabs'},
                {'id': 'bIHbis24WcYHy5TMbjLr', 'name': 'Lily', 'gender': 'female', 'provider': 'ElevenLabs'}
            ]
            basic_voices.extend(elevenlabs_voices)
        
        return basic_voices
    
    def get_supported_languages(self) -> list:
        """Get list of supported languages"""
        return [
            {'code': 'en', 'name': 'English', 'flag': '🇺🇸'},
            {'code': 'hi', 'name': 'Hindi', 'flag': '🇮🇳'},
            {'code': 'es', 'name': 'Spanish', 'flag': '🇪🇸'},
            {'code': 'fr', 'name': 'French', 'flag': '🇫🇷'},
            {'code': 'de', 'name': 'German', 'flag': '🇩🇪'},
            {'code': 'ja', 'name': 'Japanese', 'flag': '🇯🇵'},
            {'code': 'ko', 'name': 'Korean', 'flag': '🇰🇷'},
            {'code': 'zh-CN', 'name': 'Chinese', 'flag': '🇨🇳'},
            {'code': 'pt', 'name': 'Portuguese', 'flag': '🇵🇹'},
            {'code': 'it', 'name': 'Italian', 'flag': '🇮🇹'},
            {'code': 'ru', 'name': 'Russian', 'flag': '🇷🇺'},
            {'code': 'ar', 'name': 'Arabic', 'flag': '🇸🇦'},
            {'code': 'nl', 'name': 'Dutch', 'flag': '🇳🇱'},
            {'code': 'pl', 'name': 'Polish', 'flag': '🇵🇱'},
            {'code': 'tr', 'name': 'Turkish', 'flag': '🇹🇷'},
            {'code': 'sv', 'name': 'Swedish', 'flag': '🇸🇪'},
            {'code': 'da', 'name': 'Danish', 'flag': '🇩🇰'},
            {'code': 'no', 'name': 'Norwegian', 'flag': '🇳🇴'},
            {'code': 'fi', 'name': 'Finnish', 'flag': '🇫🇮'},
            {'code': 'id', 'name': 'Indonesian', 'flag': '🇮🇩'}
        ]


# Standalone function for easy import
def create_voice_engine(config: Dict[str, Any] = None) -> VoiceEngine:
    """Factory function to create voice engine"""
    return VoiceEngine(config)


if __name__ == "__main__":
    # Test the engine
    engine = create_voice_engine()
    
    result = engine.generate_speech(
        text="Hello, this is a test of the voice synthesis system.",
        language="en",
        speed=1.0,
        progress_callback=lambda p, m: print(f"Progress: {p:.0%} - {m}")
    )
    
    print(f"Result: {result}")
