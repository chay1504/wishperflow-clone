"""
Audio Recording Module for WishperFlow
Records audio from microphone and saves to temporary WAV file
"""

import sounddevice as sd
import numpy as np
from scipy.io import wavfile
import tempfile
import os
import threading
from config import SAMPLE_RATE, CHANNELS


class AudioRecorder:
    def __init__(self):
        self.sample_rate = SAMPLE_RATE
        self.channels = CHANNELS
        self.recording = False
        self.audio_data = []
        self.temp_file = None
        self._lock = threading.Lock()
        self._stream = None
    
    def _audio_callback(self, indata, frames, time, status):
        """Callback function for audio stream"""
        if status:
            print(f"Audio status: {status}")
        if self.recording:
            with self._lock:
                self.audio_data.append(indata.copy())
    
    def start_recording(self):
        """Start recording audio"""
        with self._lock:
            self.audio_data = []
            self.recording = True
        
        self._stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype='int16',
            callback=self._audio_callback
        )
        self._stream.start()
        print("🎤 Recording started...")
    
    def stop_recording(self) -> str:
        """Stop recording and save to temporary WAV file"""
        self.recording = False
        
        if self._stream:
            self._stream.stop()
            self._stream.close()
            self._stream = None
        
        with self._lock:
            if not self.audio_data:
                print("No audio recorded")
                return None
            
            # Concatenate all audio chunks
            audio_array = np.concatenate(self.audio_data, axis=0)
        
        # Create temporary file
        fd, self.temp_file = tempfile.mkstemp(suffix='.wav')
        os.close(fd)
        
        # Save as WAV file
        wavfile.write(self.temp_file, self.sample_rate, audio_array)
        print(f"🎤 Recording stopped. Saved to: {self.temp_file}")
        
        return self.temp_file
    
    def is_recording(self) -> bool:
        """Check if currently recording"""
        return self.recording
    
    def cleanup(self):
        """Remove temporary audio file"""
        if self.temp_file and os.path.exists(self.temp_file):
            os.remove(self.temp_file)
            self.temp_file = None


# Test the recorder
if __name__ == "__main__":
    import time
    
    recorder = AudioRecorder()
    print("Testing audio recorder...")
    print("Recording for 3 seconds...")
    
    recorder.start_recording()
    time.sleep(3)
    audio_file = recorder.stop_recording()
    
    if audio_file:
        print(f"✅ Audio saved to: {audio_file}")
        print(f"File size: {os.path.getsize(audio_file)} bytes")
    else:
        print("❌ No audio recorded")
