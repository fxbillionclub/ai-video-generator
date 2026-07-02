#!/usr/bin/env python3
"""
🧪 Test Suite for AI Video Generator
Run with: python -m pytest tests/ -v
"""

import os
import sys
import pytest
import tempfile

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.ai_video_engine import AIVideoEngine
from src.voice_engine import VoiceEngine
from src.video_processor import VideoProcessor
from src.script_writer import ScriptWriter
from src.batch_processor import BatchProcessor
from src.config import Config

class TestAIVideoEngine:
    """Test AI Video Engine"""
    
    def setup_method(self):
        self.engine = AIVideoEngine()
    
    def test_engine_initialization(self):
        """Test engine initializes correctly"""
        assert self.engine is not None
        assert self.engine.model == 'svd'
        assert self.engine.style == 'cinematic'
    
    def test_apply_style(self):
        """Test style application to prompts"""
        prompt = "A beautiful sunset"
        styled = self.engine._apply_style(prompt, 'cinematic')
        assert 'cinematic' in styled.lower()
        assert prompt in styled
    
    def test_get_resolution(self):
        """Test resolution mapping"""
        assert self.engine._get_resolution('720p') == (1280, 720)
        assert self.engine._get_resolution('1080p') == (1920, 1080)
        assert self.engine._get_resolution('4K') == (3840, 2160)
    
    def test_get_available_models(self):
        """Test model listing"""
        models = self.engine.get_available_models()
        assert len(models) > 0
        assert any(m['id'] == 'svd' for m in models)


class TestVoiceEngine:
    """Test Voice Engine"""
    
    def setup_method(self):
        self.engine = VoiceEngine()
    
    def test_engine_initialization(self):
        """Test engine initializes correctly"""
        assert self.engine is not None
        assert self.engine.language == 'en'
    
    def test_get_supported_languages(self):
        """Test language listing"""
        languages = self.engine.get_supported_languages()
        assert len(languages) > 10
        assert any(l['code'] == 'en' for l in languages)
        assert any(l['code'] == 'hi' for l in languages)
    
    def test_lang_code_mapping(self):
        """Test language code mapping"""
        assert self.engine.lang_codes.get('en') == 'en'
        assert self.engine.lang_codes.get('zh-CN') == 'zh-CN'


class TestVideoProcessor:
    """Test Video Processor"""
    
    def setup_method(self):
        self.processor = VideoProcessor()
    
    def test_processor_initialization(self):
        """Test processor initializes correctly"""
        assert self.processor is not None
    
    def test_find_ffmpeg(self):
        """Test FFmpeg path detection"""
        ffmpeg_path = self.processor._find_ffmpeg()
        assert ffmpeg_path == 'ffmpeg' or os.path.exists(ffmpeg_path)


class TestScriptWriter:
    """Test Script Writer"""
    
    def setup_method(self):
        self.writer = ScriptWriter()
    
    def test_writer_initialization(self):
        """Test writer initializes correctly"""
        assert self.writer is not None
    
    def test_extract_keywords(self):
        """Test keyword extraction"""
        prompt = "A beautiful sunset over the ocean with dolphins"
        keywords = self.writer._extract_keywords(prompt)
        assert 'sunset' in keywords
        assert 'ocean' in keywords
        assert 'dolphins' in keywords
    
    def test_get_script_types(self):
        """Test script types listing"""
        types = self.writer.get_script_types()
        assert len(types) > 0
        assert any(t['id'] == 'narrative' for t in types)
    
    def test_generate_mood(self):
        """Test mood generation"""
        mood = self.writer._generate_mood('introduction')
        assert mood in ['curious', 'intriguing', 'engaging']
        
        mood = self.writer._generate_mood('climax')
        assert mood == 'intense'


class TestBatchProcessor:
    """Test Batch Processor"""
    
    def setup_method(self):
        self.processor = BatchProcessor()
    
    def test_processor_initialization(self):
        """Test processor initializes correctly"""
        assert self.processor is not None
        assert len(self.processor.jobs) == 0
    
    def test_add_job(self):
        """Test adding jobs to queue"""
        job_id = self.processor.add_job(
            prompt="Test video",
            style='cinematic',
            duration=5
        )
        assert job_id is not None
        assert len(self.processor.jobs) == 1
        assert self.processor.jobs[0]['status'] == 'queued'
    
    def test_remove_job(self):
        """Test removing jobs from queue"""
        job_id = self.processor.add_job(prompt="Test")
        assert len(self.processor.jobs) == 1
        
        result = self.processor.remove_job(job_id)
        assert result is True
        assert len(self.processor.jobs) == 0
    
    def test_get_queue_stats(self):
        """Test queue statistics"""
        self.processor.add_job(prompt="Test 1")
        self.processor.add_job(prompt="Test 2")
        
        stats = self.processor.get_queue_stats()
        assert stats['total'] == 2
        assert stats['queued'] == 2


class TestConfig:
    """Test Configuration"""
    
    def setup_method(self):
        # Use temp file for testing
        self.temp_config = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
        self.temp_config.close()
        self.config = Config(self.temp_config.name)
    
    def teardown_method(self):
        if os.path.exists(self.temp_config.name):
            os.remove(self.temp_config.name)
    
    def test_config_initialization(self):
        """Test config initializes correctly"""
        assert self.config is not None
    
    def test_get_set_values(self):
        """Test getting and setting values"""
        self.config.set('test.value', 'test_data')
        assert self.config.get('test.value') == 'test_data'
    
    def test_get_with_default(self):
        """Test getting with default value"""
        value = self.config.get('nonexistent.key', 'default')
        assert value == 'default'
    
    def test_api_key_management(self):
        """Test API key management"""
        self.config.set_api_key('test', 'test_key_123')
        assert self.config.get_api_key('test') == 'test_key_123'


# Integration tests
class TestIntegration:
    """Integration tests"""
    
    def test_full_pipeline_simulation(self):
        """Test full video generation pipeline (simulated)"""
        # Initialize engines
        video_engine = AIVideoEngine()
        voice_engine = VoiceEngine()
        script_writer = ScriptWriter()
        
        # Generate script
        script_result = script_writer.generate_script(
            prompt="A beautiful sunset over the ocean",
            duration=30
        )
        assert script_result['success'] is True
        assert len(script_result['scenes']) > 0
        
        # Simulate video generation
        video_result = video_engine.generate_video(
            prompt="A beautiful sunset over the ocean",
            duration=5,
            style='cinematic'
        )
        assert video_result is not None
        
        # Test voice engine
        langs = voice_engine.get_supported_languages()
        assert len(langs) > 0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
