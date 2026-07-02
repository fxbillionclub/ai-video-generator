#!/usr/bin/env python3
"""
🎬 Video Processor - Video Editing & Effects Module
Handles video composition, effects, transitions, and export.
"""

import os
import json
import subprocess
from datetime import datetime
from typing import Optional, Dict, Any, List

class VideoProcessor:
    """Video Processing Engine with effects and transitions"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.ffmpeg_path = self._find_ffmpeg()
        
    def _find_ffmpeg(self) -> str:
        """Find FFmpeg executable"""
        try:
            result = subprocess.run(['which', 'ffmpeg'], capture_output=True, text=True)
            if result.returncode == 0:
                return result.stdout.strip()
        except:
            pass
        return 'ffmpeg'  # Default to system PATH
    
    def combine_audio_video(
        self,
        video_path: str,
        audio_path: str,
        output_path: str = None,
        volume: float = 1.0,
        fade_out: int = 0,
        progress_callback=None
    ) -> Dict[str, Any]:
        """
        Combine video with audio track
        
        Args:
            video_path: Path to video file
            audio_path: Path to audio file
            output_path: Output path (auto-generated if None)
            volume: Audio volume (0.0 to 2.0)
            fade_out: Fade out duration in seconds
            progress_callback: Progress callback
            
        Returns:
            Dict with output_path and metadata
        """
        result = {
            'success': False,
            'output_path': None,
            'error': None
        }
        
        try:
            if not os.path.exists(video_path):
                result['error'] = f"Video file not found: {video_path}"
                return result
            
            if not os.path.exists(audio_path):
                result['error'] = f"Audio file not found: {audio_path}"
                return result
            
            if not output_path:
                os.makedirs('output', exist_ok=True)
                output_path = f"output/combined_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
            
            if progress_callback:
                progress_callback(0.3, "Preparing video and audio...")
            
            # FFmpeg command to combine video and audio
            cmd = [
                self.ffmpeg_path,
                '-y',  # Overwrite output
                '-i', video_path,
                '-i', audio_path,
                '-c:v', 'copy',  # Copy video codec
                '-c:a', 'aac',   # Audio codec
                '-b:a', '192k',  # Audio bitrate
                '-vol', str(int(volume * 256)),  # Volume adjustment
            ]
            
            if fade_out > 0:
                cmd.extend(['-af', f'afade=t=out:st=0:d={fade_out}'])
            
            cmd.append(output_path)
            
            if progress_callback:
                progress_callback(0.6, "Merging audio and video...")
            
            # Run FFmpeg
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            stdout, stderr = process.communicate()
            
            if process.returncode == 0:
                result['success'] = True
                result['output_path'] = output_path
                if progress_callback:
                    progress_callback(1.0, "Audio merged successfully!")
            else:
                result['error'] = stderr.decode('utf-8', errors='ignore')
                
        except Exception as e:
            result['error'] = str(e)
            
        return result
    
    def apply_filter(
        self,
        video_path: str,
        filter_name: str,
        output_path: str = None,
        progress_callback=None
    ) -> Dict[str, Any]:
        """
        Apply visual filter to video
        
        Args:
            video_path: Input video path
            filter_name: Filter name (vintage, noir, warm, cool, etc.)
            output_path: Output path
            progress_callback: Progress callback
            
        Returns:
            Dict with output_path
        """
        result = {
            'success': False,
            'output_path': None,
            'error': None
        }
        
        if not output_path:
            os.makedirs('output', exist_ok=True)
            output_path = f"output/filtered_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
        
        # Filter definitions
        filters = {
            'vintage': 'curves=all=0.15/0.05:0.85/0.9, hue=s=0.7, colorbalance=bs=0.2',
            'noir': 'hue=s=0, curves=master='0/0 .5/0.5 1/1', contrast=1.3',
            'warm': 'colorbalance=rs=0.2:gs=0.1:bs=-0.2',
            'cool': 'colorbalance=rs=-0.2:gs=-0.1:bs=0.2',
            'dramatic': 'contrast=1.4:saturation=1.3:vibrance=0.5',
            'vivid': 'saturation=1.5:contrast=1.2',
            'muted': 'saturation=0.7:contrast=0.9'
        }
        
        if filter_name not in filters:
            filter_name = 'none'
        
        try:
            if progress_callback:
                progress_callback(0.2, f"Applying {filter_name} filter...")
            
            if filter_name == 'none':
                # Just copy the video
                cmd = [
                    self.ffmpeg_path, '-y',
                    '-i', video_path,
                    '-c', 'copy',
                    output_path
                ]
            else:
                cmd = [
                    self.ffmpeg_path, '-y',
                    '-i', video_path,
                    '-vf', filters[filter_name],
                    '-c:a', 'copy',
                    output_path
                ]
            
            if progress_callback:
                progress_callback(0.6, "Processing video...")
            
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            stdout, stderr = process.communicate()
            
            if process.returncode == 0:
                result['success'] = True
                result['output_path'] = output_path
                if progress_callback:
                    progress_callback(1.0, "Filter applied!")
            else:
                result['error'] = stderr.decode('utf-8', errors='ignore')
                
        except Exception as e:
            result['error'] = str(e)
            
        return result
    
    def apply_transition(
        self,
        video1_path: str,
        video2_path: str,
        transition: str = 'fade',
        duration: float = 1.0,
        output_path: str = None,
        progress_callback=None
    ) -> Dict[str, Any]:
        """
        Apply transition between two videos
        
        Args:
            video1_path: First video path
            video2_path: Second video path
            transition: Transition type (fade, dissolve, wipe, etc.)
            duration: Transition duration in seconds
            output_path: Output path
            progress_callback: Progress callback
            
        Returns:
            Dict with output_path
        """
        result = {
            'success': False,
            'output_path': None,
            'error': None
        }
        
        if not output_path:
            os.makedirs('output', exist_ok=True)
            output_path = f"output/transitioned_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
        
        # Transition filters
        transitions = {
            'fade': f'crossfade=d={duration}',
            'dissolve': f'blend=all_mode=averaging:d={duration}',
            'wipe_left': f'overlay=x=min(t*{WIDTH}/{duration}\,0):enable=lt(t\,{duration})',
            'wipe_right': f'overlay=x=max(W-t*{WIDTH}/{duration}\,W):enable=lt(t\,{duration})'
        }
        
        try:
            if progress_callback:
                progress_callback(0.2, f"Applying {transition} transition...")
            
            # Simple concatenation with fade
            if transition == 'fade':
                cmd = [
                    self.ffmpeg_path, '-y',
                    '-i', video1_path,
                    '-i', video2_path,
                    '-filter_complex',
                    f'[0:v][1:v]xfade=transition=fade:duration={duration}:offset={duration}[outv]',
                    '-map', '[outv]',
                    '-c:v', 'libx264',
                    '-preset', 'fast',
                    output_path
                ]
            else:
                # Default to concatenation
                cmd = [
                    self.ffmpeg_path, '-y',
                    '-i', 'concat:' + video1_path + '|' + video2_path,
                    '-c', 'copy',
                    output_path
                ]
            
            if progress_callback:
                progress_callback(0.6, "Processing transition...")
            
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            stdout, stderr = process.communicate()
            
            if process.returncode == 0:
                result['success'] = True
                result['output_path'] = output_path
                if progress_callback:
                    progress_callback(1.0, "Transition applied!")
            else:
                result['error'] = stderr.decode('utf-8', errors='ignore')
                
        except Exception as e:
            result['error'] = str(e)
            
        return result
    
    def apply_color_grading(
        self,
        video_path: str,
        preset: str = 'cinematic',
        output_path: str = None,
        progress_callback=None
    ) -> Dict[str, Any]:
        """
        Apply color grading preset
        
        Args:
            video_path: Input video
            preset: Color grading preset
            output_path: Output path
            progress_callback: Progress callback
            
        Returns:
            Dict with output_path
        """
        result = {
            'success': False,
            'output_path': None,
            'error': None
        }
        
        if not output_path:
            os.makedirs('output', exist_ok=True)
            output_path = f"output/graded_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
        
        # Color grading presets
        presets = {
            'none': '',
            'cinematic': 'curves=all=0.15/0.05:0.85/0.9, contrast=1.2, saturation=0.9, vibrance=0.3',
            'teal-orange': 'colorbalance=rs=0.1:gs=0:bs=0.2, eq=contrast=1.1',
            'golden': 'colorbalance=rs=0.3:gs=0.2:bs=-0.1, hue=s=0.9',
            'desaturated': 'saturation=0.5:contrast=1.1',
            'high-contrast': 'contrast=1.5:brightness=0.05:saturation=1.2',
            'filmic': 'curves=all=0.1/0.05:0.5/0.5:0.9/0.95, contrast=1.1'
        }
        
        preset_filter = presets.get(preset, presets['cinematic'])
        
        try:
            if progress_callback:
                progress_callback(0.2, f"Applying {preset} color grading...")
            
            if not preset_filter:
                # No grading, just copy
                cmd = [
                    self.ffmpeg_path, '-y',
                    '-i', video_path,
                    '-c', 'copy',
                    output_path
                ]
            else:
                cmd = [
                    self.ffmpeg_path, '-y',
                    '-i', video_path,
                    '-vf', preset_filter,
                    '-c:a', 'copy',
                    output_path
                ]
            
            if progress_callback:
                progress_callback(0.6, "Processing color grading...")
            
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            stdout, stderr = process.communicate()
            
            if process.returncode == 0:
                result['success'] = True
                result['output_path'] = output_path
                if progress_callback:
                    progress_callback(1.0, "Color grading applied!")
            else:
                result['error'] = stderr.decode('utf-8', errors='ignore')
                
        except Exception as e:
            result['error'] = str(e)
            
        return result
    
    def export_video(
        self,
        video_path: str,
        output_path: str = None,
        format: str = 'mp4',
        quality: str = 'high',
        resolution: str = '1080p',
        fps: int = 24,
        progress_callback=None
    ) -> Dict[str, Any]:
        """
        Export video with specified settings
        
        Args:
            video_path: Input video
            output_path: Output path
            format: Output format (mp4, webm, mov, avi)
            quality: Quality preset (low, medium, high, ultra)
            resolution: Resolution (480p, 720p, 1080p, 2k, 4k)
            fps: Frames per second
            progress_callback: Progress callback
            
        Returns:
            Dict with output_path
        """
        result = {
            'success': False,
            'output_path': None,
            'error': None
        }
        
        if not output_path:
            os.makedirs('output', exist_ok=True)
            output_path = f"output/export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{format}"
        
        # Resolution mapping
        resolutions = {
            '480p': '854:480',
            '720p': '1280:720',
            '1080p': '1920:1080',
            '2k': '2560:1440',
            '4k': '3840:2160'
        }
        
        # Quality presets (CRF values - lower is better quality)
        quality_presets = {
            'low': {'crf': 28, 'preset': 'veryfast'},
            'medium': {'crf': 23, 'preset': 'medium'},
            'high': {'crf': 18, 'preset': 'slow'},
            'ultra': {'crf': 15, 'preset': 'veryslow'}
        }
        
        quality_settings = quality_presets.get(quality, quality_presets['high'])
        
        try:
            if progress_callback:
                progress_callback(0.2, f"Exporting to {format.upper()}...")
            
            scale_filter = ''
            if resolution != 'original':
                scale_filter = f',scale={resolutions.get(resolution, "1920:1080")}'
            
            cmd = [
                self.ffmpeg_path, '-y',
                '-i', video_path,
                '-vf', f'fps={fps}{scale_filter}',
                '-c:v', 'libx264',
                '-preset', quality_settings['preset'],
                '-crf', str(quality_settings['crf']),
            ]
            
            # Audio settings
            if format == 'mp4':
                cmd.extend(['-c:a', 'aac', '-b:a', '192k'])
            elif format == 'webm':
                cmd.extend(['-c:a', 'libopus', '-b:a', '128k'])
            
            cmd.append(output_path)
            
            if progress_callback:
                progress_callback(0.5, "Encoding video...")
            
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            stdout, stderr = process.communicate()
            
            if process.returncode == 0:
                result['success'] = True
                result['output_path'] = output_path
                if progress_callback:
                    progress_callback(1.0, "Export complete!")
            else:
                result['error'] = stderr.decode('utf-8', errors='ignore')
                
        except Exception as e:
            result['error'] = str(e)
            
        return result
    
    def get_video_info(self, video_path: str) -> Dict[str, Any]:
        """Get video file information"""
        info = {
            'exists': False,
            'path': video_path,
            'duration': 0,
            'resolution': None,
            'fps': 0,
            'size': 0,
            'format': None
        }
        
        if not os.path.exists(video_path):
            return info
        
        info['exists'] = True
        info['size'] = os.path.getsize(video_path)
        info['format'] = os.path.splitext(video_path)[1].lower()
        
        try:
            cmd = [self.ffmpeg_path, '-i', video_path]
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True
            )
            
            output = result.stderr
            # Parse FFmpeg output for info
            # This is simplified - real implementation would use ffprobe
            
        except:
            pass
        
        return info


# Helper for WIDTH constant
WIDTH = 1920


def create_video_processor(config: Dict[str, Any] = None) -> VideoProcessor:
    """Factory function to create video processor"""
    return VideoProcessor(config)


if __name__ == "__main__":
    # Test the processor
    processor = create_video_processor()
    
    # Get video info
    info = processor.get_video_info("test.mp4")
    print(f"Video Info: {info}")
