#!/usr/bin/env python3
"""
📝 Script Writer - AI Script Generation Module
Automatically generates video scripts from prompts.
"""

import os
import json
import random
from typing import Dict, Any, List, Optional
from datetime import datetime

class ScriptWriter:
    """AI-powered script generator for videos"""
    
    # Script templates by type
    SCRIPT_TEMPLATES = {
        'narrative': {
            'structure': ['introduction', 'conflict', 'resolution', 'conclusion'],
            'tone_keywords': ['compelling', 'engaging', 'dramatic', 'emotional']
        },
        'dialogue': {
            'structure': ['scene_setting', 'dialogue_1', 'dialogue_2', 'climax', 'ending'],
            'tone_keywords': ['conversational', 'natural', 'dynamic', 'intense']
        },
        'voiceover': {
            'structure': ['hook', 'main_point', 'supporting_detail', 'call_to_action'],
            'tone_keywords': ['professional', 'clear', 'persuasive', 'confident']
        },
        'story': {
            'structure': ['setup', 'rising_action', 'climax', 'falling_action', 'resolution'],
            'tone_keywords': ['captivating', 'immersive', 'emotional', 'memorable']
        },
        'commercial': {
            'structure': ['hook', 'problem', 'solution', 'benefits', 'cta'],
            'tone_keywords': ['persuasive', 'exciting', 'urgency', 'confidence']
        },
        'tutorial': {
            'structure': ['intro', 'prerequisites', 'step_1', 'step_2', 'conclusion'],
            'tone_keywords': ['clear', 'educational', 'patient', 'helpful']
        }
    }
    
    # Opening hooks
    OPENING_HOOKS = [
        "What if I told you",
        "Imagine this",
        "Picture this",
        "Here's the thing",
        "Let me show you",
        "Today, we're going to",
        "In this video, you'll discover",
        "The secret to",
        "Why I believe",
        "The truth about"
    ]
    
    # Transition phrases
    TRANSITIONS = [
        "Moving on to",
        "Now let's talk about",
        "Here's the thing about",
        "What's interesting is",
        "But here's the catch",
        "On the other hand",
        "Let's break it down",
        "In contrast",
        "Similarly,",
        "However,"
    ]
    
    # Call to actions
    CALL_TO_ACTIONS = [
        "Don't forget to like and subscribe!",
        "Let us know in the comments below!",
        "Share this with your friends!",
        "Follow us for more content!",
        "Check the link in the description!",
        "Stay tuned for more!",
        "Thanks for watching!"
    ]
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.api_keys = self.config.get('api_keys', {})
        
    def generate_script(
        self,
        prompt: str,
        script_type: str = 'narrative',
        tone: str = 'professional',
        duration: int = 60,
        language: str = 'en',
        video_type: str = 'promo',
        progress_callback=None
    ) -> Dict[str, Any]:
        """
        Generate a complete script from prompt
        
        Args:
            prompt: Original prompt/idea
            script_type: Type of script (narrative, dialogue, etc.)
            tone: Tone of voice (professional, casual, etc.)
            duration: Expected duration in seconds
            language: Language code
            video_type: Type of video (promo, tutorial, etc.)
            progress_callback: Progress callback
            
        Returns:
            Dict with script and metadata
        """
        result = {
            'success': False,
            'script': '',
            'scenes': [],
            'metadata': {}
        }
        
        try:
            if progress_callback:
                progress_callback(0.1, "Analyzing prompt...")
            
            # Analyze prompt
            keywords = self._extract_keywords(prompt)
            
            if progress_callback:
                progress_callback(0.2, "Generating script structure...")
            
            # Generate structure
            structure = self.SCRIPT_TEMPLATES.get(script_type, self.SCRIPT_TEMPLATES['narrative'])
            
            if progress_callback:
                progress_callback(0.3, "Creating scenes...")
            
            # Generate scenes
            scenes = self._generate_scenes(prompt, keywords, structure, duration)
            
            if progress_callback:
                progress_callback(0.6, "Writing narration...")
            
            # Generate narration
            narration = self._generate_narration(scenes, tone, language)
            
            if progress_callback:
                progress_callback(0.8, "Finalizing script...")
            
            # Combine into full script
            full_script = self._combine_script(narration, scenes, prompt)
            
            result['success'] = True
            result['script'] = full_script
            result['scenes'] = scenes
            result['metadata'] = {
                'prompt': prompt,
                'script_type': script_type,
                'tone': tone,
                'duration': duration,
                'language': language,
                'scene_count': len(scenes),
                'word_count': len(full_script.split())
            }
            
            if progress_callback:
                progress_callback(1.0, "Script generation complete!")
                
        except Exception as e:
            result['error'] = str(e)
            
        return result
    
    def _extract_keywords(self, prompt: str) -> List[str]:
        """Extract keywords from prompt"""
        # Simple keyword extraction
        words = prompt.lower().replace(',', ' ').replace('.', ' ').split()
        
        # Filter common words
        stop_words = {'a', 'an', 'the', 'is', 'are', 'was', 'were', 'with', 'and', 'or', 'in', 'on', 'at', 'to', 'for'}
        keywords = [w for w in words if len(w) > 3 and w not in stop_words]
        
        return list(set(keywords))[:10]
    
    def _generate_scenes(
        self,
        prompt: str,
        keywords: List[str],
        structure: Dict,
        duration: int
    ) -> List[Dict[str, Any]]:
        """Generate scene breakdown"""
        scenes = []
        scene_count = len(structure['structure'])
        duration_per_scene = duration / scene_count
        
        for i, scene_type in enumerate(structure['structure']):
            scene = {
                'number': i + 1,
                'type': scene_type,
                'duration': round(duration_per_scene, 1),
                'description': self._generate_scene_description(prompt, keywords, scene_type),
                'visuals': self._generate_visual_description(prompt, keywords, scene_type),
                'mood': self._generate_mood(scene_type)
            }
            scenes.append(scene)
        
        return scenes
    
    def _generate_scene_description(
        self,
        prompt: str,
        keywords: List[str],
        scene_type: str
    ) -> str:
        """Generate scene description"""
        templates = {
            'introduction': "Open with {keyword} in a {mood} setting. Establish the atmosphere.",
            'conflict': "Introduce tension around {keywords} with dramatic {mood}.",
            'resolution': "Begin to resolve the {keywords} with {mood} energy.",
            'conclusion': "Wrap up the {keywords} with a memorable {mood} finale.",
            'scene_setting': "Set the scene with {keywords} in {mood} environment.",
            'dialogue_1': "First character introduces {keywords} with {mood} tone.",
            'dialogue_2': "Second character responds to {keywords} with {mood} reaction.",
            'climax': "Peak moment with {keywords} at maximum {mood} intensity.",
            'ending': "Final scene with {keywords} delivering {mood} conclusion.",
            'hook': "Capture attention with {keywords} in {mood} style.",
            'main_point': "Present core {keywords} with {mood} clarity.",
            'supporting_detail': "Expand on {keywords} with {mood} depth.",
            'call_to_action': "Drive action with {keywords} and {mood} urgency.",
            'setup': "Introduce the world of {keywords}.",
            'rising_action': "Build tension with {keywords} escalating.",
            'falling_action': "Release tension as {keywords} resolve.",
            'prerequisites': "Context for understanding {keywords}.",
            'step_1': "First step focusing on {keywords}.",
            'step_2': "Second step expanding on {keywords}."
        }
        
        template = templates.get(scene_type, "Scene featuring {keywords} with {mood} atmosphere.")
        keyword_str = ', '.join(keywords[:3])
        
        return template.format(keywords=keyword_str, mood=self._get_mood_word(scene_type))
    
    def _generate_visual_description(
        self,
        prompt: str,
        keywords: List[str],
        scene_type: str
    ) -> str:
        """Generate visual/shot description"""
        shots = [
            f"Wide shot establishing {keywords[0] if keywords else 'scene'}",
            f"Medium shot focusing on key element",
            f"Close-up capturing details",
            f"Tracking shot following action",
            f"Aerial view revealing landscape"
        ]
        
        visual = f"{random.choice(shots)}. {random.choice(['Cinematic lighting', 'Natural light', 'Dramatic shadows', 'Soft glow'])}."
        
        return visual
    
    def _generate_mood(self, scene_type: str) -> str:
        """Generate mood for scene"""
        moods = {
            'introduction': 'curious',
            'conflict': 'tense',
            'resolution': 'hopeful',
            'conclusion': 'satisfying',
            'scene_setting': 'immersive',
            'dialogue_1': 'engaging',
            'dialogue_2': 'reactive',
            'climax': 'intense',
            'ending': 'memorable',
            'hook': 'attention-grabbing',
            'main_point': 'informative',
            'supporting_detail': 'clarifying',
            'call_to_action': 'urgent',
            'setup': 'intriguing',
            'rising_action': 'building',
            'falling_action': 'releasing',
            'prerequisites': 'preparatory',
            'step_1': 'educational',
            'step_2': 'continuing'
        }
        return moods.get(scene_type, 'neutral')
    
    def _get_mood_word(self, scene_type: str) -> str:
        """Get mood adjective"""
        mood_words = {
            'introduction': 'intriguing',
            'conflict': 'dramatic',
            'climax': 'thrilling',
            'conclusion': 'satisfying',
            'hook': 'captivating'
        }
        return mood_words.get(scene_type, 'engaging')
    
    def _generate_narration(
        self,
        scenes: List[Dict],
        tone: str,
        language: str
    ) -> List[str]:
        """Generate narration for each scene"""
        narrations = []
        
        for i, scene in enumerate(scenes):
            # Opening for first scene
            if i == 0:
                opening = random.choice(self.OPENING_HOOKS)
                narration = f"{opening}... {scene['description']}"
            else:
                transition = random.choice(self.TRANSITIONS)
                narration = f"{transition}... {scene['description']}"
            
            # Add CTA at end
            if i == len(scenes) - 1:
                cta = random.choice(self.CALL_TO_ACTIONS)
                narration += f" {cta}"
            
            narrations.append(narration)
        
        return narrations
    
    def _combine_script(
        self,
        narrations: List[str],
        scenes: List[Dict],
        original_prompt: str
    ) -> str:
        """Combine all parts into full script"""
        script_lines = []
        
        # Header
        script_lines.append("=" * 50)
        script_lines.append("VIDEO SCRIPT")
        script_lines.append("=" * 50)
        script_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        script_lines.append(f"Prompt: {original_prompt}")
        script_lines.append("=" * 50)
        script_lines.append("")
        
        # Scenes
        for i, (scene, narration) in enumerate(zip(scenes, narrations)):
            script_lines.append(f"\n{'─' * 40}")
            script_lines.append(f"SCENE {scene['number']}: {scene['type'].upper()}")
            script_lines.append(f"{'─' * 40}")
            script_lines.append(f"Duration: {scene['duration']}s")
            script_lines.append(f"Mood: {scene['mood']}")
            script_lines.append(f"\nVisual: {scene['visuals']}")
            script_lines.append(f"\nNarration:\n{narration}")
        
        # Footer
        script_lines.append("\n" + "=" * 50)
        script_lines.append("END OF SCRIPT")
        script_lines.append("=" * 50)
        
        return "\n".join(script_lines)
    
    def get_script_types(self) -> List[Dict[str, str]]:
        """Get available script types"""
        return [
            {'id': 'narrative', 'name': 'Narrative', 'desc': 'Story-driven script'},
            {'id': 'dialogue', 'name': 'Dialogue', 'desc': 'Conversation-based'},
            {'id': 'voiceover', 'name': 'Voice Over', 'desc': 'Narration style'},
            {'id': 'story', 'name': 'Story', 'desc': 'Full story arc'},
            {'id': 'commercial', 'name': 'Commercial', 'desc': 'Promotional content'},
            {'id': 'tutorial', 'name': 'Tutorial', 'desc': 'Educational content'}
        ]
    
    def get_tones(self) -> List[str]:
        """Get available tones"""
        return [
            'professional', 'casual', 'dramatic', 'humorous',
            'inspiring', 'serious', 'energetic', 'calm'
        ]


def create_script_writer(config: Dict[str, Any] = None) -> ScriptWriter:
    """Factory function"""
    return ScriptWriter(config)


if __name__ == "__main__":
    # Test
    writer = create_script_writer()
    
    result = writer.generate_script(
        prompt="A beautiful sunset over the ocean with dolphins jumping",
        script_type='narrative',
        tone='professional',
        duration=30
    )
    
    print(result['script'])
