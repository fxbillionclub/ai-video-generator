#!/usr/bin/env python3
"""
📦 Batch Processor - Multiple Video Generation
Process multiple video generation requests in batch.
"""

import os
import json
import time
import threading
from datetime import datetime
from typing import Dict, Any, List, Optional, Callable
from pathlib import Path

class BatchProcessor:
    """Batch video generation processor"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.jobs = []
        self.current_job = None
        self.is_running = False
        self.pause_event = threading.Event()
        self.pause_event.set()  # Not paused by default
        
    def add_job(
        self,
        prompt: str,
        style: str = 'cinematic',
        quality: str = '720p',
        duration: int = 5,
        voice_enabled: bool = True,
        voice_language: str = 'en',
        priority: int = 0,
        metadata: Dict = None
    ) -> str:
        """
        Add a job to the batch queue
        
        Returns:
            Job ID
        """
        job_id = f"job_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{len(self.jobs)}"
        
        job = {
            'id': job_id,
            'prompt': prompt,
            'style': style,
            'quality': quality,
            'duration': duration,
            'voice_enabled': voice_enabled,
            'voice_language': voice_language,
            'priority': priority,
            'metadata': metadata or {},
            'status': 'queued',
            'progress': 0,
            'result': None,
            'error': None,
            'created_at': datetime.now().isoformat(),
            'started_at': None,
            'completed_at': None
        }
        
        self.jobs.append(job)
        
        # Sort by priority
        self.jobs.sort(key=lambda x: (-x['priority'], x['created_at']))
        
        return job_id
    
    def remove_job(self, job_id: str) -> bool:
        """Remove a job from queue"""
        for i, job in enumerate(self.jobs):
            if job['id'] == job_id:
                if job['status'] in ['running', 'processing']:
                    return False  # Can't remove running job
                self.jobs.pop(i)
                return True
        return False
    
    def get_job_status(self, job_id: str) -> Optional[Dict]:
        """Get status of a job"""
        for job in self.jobs:
            if job['id'] == job_id:
                return {
                    'id': job['id'],
                    'status': job['status'],
                    'progress': job['progress'],
                    'prompt': job['prompt'][:50] + '...' if len(job['prompt']) > 50 else job['prompt'],
                    'result': job['result'],
                    'error': job['error']
                }
        return None
    
    def get_all_jobs(self) -> List[Dict]:
        """Get all jobs with status"""
        return [self.get_job_status(j['id']) for j in self.jobs]
    
    def get_queue_stats(self) -> Dict[str, Any]:
        """Get queue statistics"""
        stats = {
            'total': len(self.jobs),
            'queued': 0,
            'running': 0,
            'completed': 0,
            'failed': 0,
            'paused': 0
        }
        
        for job in self.jobs:
            if job['status'] in stats:
                stats[job['status']] += 1
        
        return stats
    
    def start_processing(
        self,
        process_callback: Callable = None,
        max_concurrent: int = 1,
        progress_callback: Callable = None
    ):
        """Start processing the batch queue"""
        if self.is_running:
            return
        
        self.is_running = True
        self.pause_event.set()
        
        thread = threading.Thread(
            target=self._process_queue,
            args=(process_callback, max_concurrent, progress_callback)
        )
        thread.daemon = True
        thread.start()
    
    def _process_queue(
        self,
        process_callback: Callable,
        max_concurrent: int,
        progress_callback: Callable
    ):
        """Process queue in background thread"""
        while self.is_running and self.jobs:
            # Check pause
            self.pause_event.wait()
            
            # Find next queued job
            next_job = None
            for job in self.jobs:
                if job['status'] == 'queued':
                    next_job = job
                    break
            
            if not next_job:
                break
            
            # Process job
            self.current_job = next_job
            next_job['status'] = 'running'
            next_job['started_at'] = datetime.now().isoformat()
            
            try:
                if process_callback:
                    result = process_callback(next_job, progress_callback)
                    next_job['result'] = result
                    next_job['status'] = 'completed'
                else:
                    # Default processing (simulate)
                    next_job = self._process_job(next_job, progress_callback)
                    
            except Exception as e:
                next_job['status'] = 'failed'
                next_job['error'] = str(e)
            
            next_job['completed_at'] = datetime.now().isoformat()
            next_job['progress'] = 100
            self.current_job = None
            
            # Small delay between jobs
            time.sleep(0.5)
        
        self.is_running = False
    
    def _process_job(self, job: Dict, progress_callback: Callable) -> Dict:
        """Process a single job (simulation)"""
        steps = 10
        
        for i in range(steps):
            if not self.is_running or not self.pause_event.is_set():
                job['status'] = 'paused'
                return job
            
            progress = int((i + 1) / steps * 100)
            job['progress'] = progress
            job['status'] = 'processing'
            
            if progress_callback:
                progress_callback(job['id'], progress, f"Processing step {i+1}/{steps}")
            
            time.sleep(0.5)
        
        # Generate output path
        os.makedirs('output', exist_ok=True)
        output_path = f"output/{job['id']}.mp4"
        
        job['result'] = {
            'success': True,
            'video_path': output_path,
            'prompt': job['prompt'],
            'style': job['style']
        }
        job['status'] = 'completed'
        
        return job
    
    def pause(self):
        """Pause processing"""
        self.pause_event.clear()
        for job in self.jobs:
            if job['status'] == 'running':
                job['status'] = 'paused'
    
    def resume(self):
        """Resume processing"""
        self.pause_event.set()
        for job in self.jobs:
            if job['status'] == 'paused':
                job['status'] = 'queued'
    
    def stop(self):
        """Stop processing"""
        self.is_running = False
        self.pause_event.set()
        
        for job in self.jobs:
            if job['status'] in ['running', 'processing', 'paused']:
                job['status'] = 'cancelled'
    
    def clear_completed(self):
        """Remove completed jobs from list"""
        self.jobs = [j for j in self.jobs if j['status'] not in ['completed', 'failed', 'cancelled']]
    
    def export_results(self, output_path: str = None) -> str:
        """Export results to JSON file"""
        if not output_path:
            os.makedirs('output', exist_ok=True)
            output_path = f"output/batch_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        results = {
            'exported_at': datetime.now().isoformat(),
            'total_jobs': len(self.jobs),
            'jobs': self.jobs
        }
        
        with open(output_path, 'w') as f:
            json.dump(results, f, indent=2)
        
        return output_path
    
    def import_jobs(self, file_path: str) -> int:
        """Import jobs from JSON file"""
        with open(file_path, 'r') as f:
            data = json.load(f)
        
        jobs_data = data.get('jobs', [])
        
        for job_data in jobs_data:
            self.add_job(
                prompt=job_data['prompt'],
                style=job_data.get('style', 'cinematic'),
                quality=job_data.get('quality', '720p'),
                duration=job_data.get('duration', 5),
                voice_enabled=job_data.get('voice_enabled', True),
                voice_language=job_data.get('voice_language', 'en'),
                metadata=job_data.get('metadata', {})
            )
        
        return len(jobs_data)
    
    def create_from_csv(self, csv_path: str) -> int:
        """Create batch jobs from CSV file"""
        import csv
        
        count = 0
        with open(csv_path, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.add_job(
                    prompt=row.get('prompt', ''),
                    style=row.get('style', 'cinematic'),
                    quality=row.get('quality', '720p'),
                    duration=int(row.get('duration', 5)),
                    voice_enabled=row.get('voice_enabled', 'true').lower() == 'true',
                    voice_language=row.get('voice_language', 'en')
                )
                count += 1
        
        return count


class BatchProcessorUI:
    """GUI interface for batch processor"""
    
    def __init__(self, processor: BatchProcessor):
        self.processor = processor
        
    def create_window(self):
        """Create batch processor window"""
        import customtkinter as ctk
        
        window = ctk.CTkToplevel()
        window.title("📦 Batch Processor")
        window.geometry("800x600")
        
        # Header
        ctk.CTkLabel(window, text="📦 Batch Video Generation", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=10)
        
        # Stats frame
        stats_frame = ctk.CTkFrame(window)
        stats_frame.pack(fill="x", padx=20, pady=10)
        
        self.stats_labels = {}
        for i, stat in enumerate(['Total:', 'Queued:', 'Running:', 'Completed:', 'Failed:']):
            ctk.CTkLabel(stats_frame, text=f"{stat} 0").pack(side="left", padx=10)
        
        # Jobs list
        list_frame = ctk.CTkScrollableFrame(window, height=300)
        list_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.job_items = {}
        
        # Control buttons
        btn_frame = ctk.CTkFrame(window)
        btn_frame.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkButton(btn_frame, text="▶️ Start", command=self.start_processing).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="⏸️ Pause", command=self.processor.pause).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="⏹️ Stop", command=self.processor.stop).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="🗑️ Clear", command=self.clear_completed).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="📥 Export", command=self.export_results).pack(side="left", padx=5)
        
        return window
    
    def start_processing(self):
        """Start batch processing"""
        self.processor.start_processing(progress_callback=self.update_progress)
    
    def update_progress(self, job_id: str, progress: int, message: str):
        """Update job progress"""
        if job_id in self.job_items:
            # Update UI
            pass
    
    def clear_completed(self):
        """Clear completed jobs"""
        self.processor.clear_completed()
    
    def export_results(self):
        """Export results"""
        path = self.processor.export_results()
        print(f"Results exported to: {path}")


def create_batch_processor(config: Dict[str, Any] = None) -> BatchProcessor:
    """Factory function"""
    return BatchProcessor(config)


if __name__ == "__main__":
    # Test
    processor = create_batch_processor()
    
    # Add jobs
    for i in range(5):
        processor.add_job(
            prompt=f"Test video {i+1}: Beautiful nature scene",
            style='cinematic',
            duration=5
        )
    
    # Start processing
    processor.start_processing()
    
    print("Batch processing started!")
