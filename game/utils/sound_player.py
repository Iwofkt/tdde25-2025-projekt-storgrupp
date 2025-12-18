import pygame
import os
from typing import Optional


class SoundPlayer:
    def __init__(self, base_path: str = "assets/sounds/"):
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        self.base_path = base_path
        self.sounds = {}  # Cache loaded sounds
        self.channels = []  # For simultaneous playback

        # Create 8 channels for playing multiple sounds at once
        for i in range(8):
            self.channels.append(pygame.mixer.Channel(i))

    def play(self, sound_name: str, volume: float = 0.6) -> bool:
        """
        Play a sound by filename. Looks in assets/sounds/

        Args:
            sound_name: Name of sound file (e.g., "jump.wav" or "jump")
            volume: Volume from 0.0 to 1.0

        Returns:
            True if sound was played successfully
        """
        # Check cache first for better loading speeds
        if sound_name in self.sounds:
            sound = self.sounds[sound_name]
        else:
            # Try to load the sound
            sound_path = os.path.join(self.base_path, sound_name)
            try:
                sound = pygame.mixer.Sound(sound_path)
                self.sounds[sound_name] = sound  # Cache it
            except (pygame.error, FileNotFoundError):
                print(f"Sound file not found: {sound_path}")
                return False

        # Find an available channel and play
        for channel in self.channels:
            if not channel.get_busy():
                channel.play(sound)
                channel.set_volume(volume)
                return True

        # If all channels are busy, use the first one (it will interrupt)
        self.channels[1].play(sound)
        self.channels[1].set_volume(volume)
        return True

    def play_theme(self, sound_name: str, volume: float = 0.5):
        if sound_name in self.sounds:
            sound = self.sounds[sound_name]
        else:
            sound_path = os.path.join(self.base_path, sound_name)
            sound = pygame.mixer.Sound(sound_path)
            self.sounds[sound_name] = sound # Cache

        self.channels[0].play(sound, loops=-1)
        self.channels[0].set_volume(volume)
