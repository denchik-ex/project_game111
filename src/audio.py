from pathlib import Path

import pygame

from src.settings import MUSIC_VOLUME, SOUND_VOLUME


class AudioManager:
    def __init__(self):
        self.sounds = {}
        self.music_loaded = False
        self.music_started = False

        self.load_sounds()
        self.load_music()

    def load_sounds(self):
        if not pygame.mixer.get_init():
            return

        sounds_path = (
            Path(__file__).resolve().parent.parent
            / "sounds"
        )

        for name in ("jump", "fail", "victory"):
            try:
                sound = pygame.mixer.Sound(
                    str(sounds_path / f"{name}.mp3")
                )
                sound.set_volume(SOUND_VOLUME)
                self.sounds[name] = sound

            except (pygame.error, OSError):
                pass

    def load_music(self):
        if not pygame.mixer.get_init():
            return

        music_path = (
            Path(__file__).resolve().parent.parent
            / "sounds"
            / "music1.mp3"
        )

        try:
            pygame.mixer.music.load(str(music_path))
            pygame.mixer.music.set_volume(MUSIC_VOLUME)
            self.music_loaded = True

        except (pygame.error, OSError):
            pass

    def play(self, name):
        sound = self.sounds.get(name)

        if sound is not None:
            sound.play()

    def start_music(self):
        if not self.music_loaded:
            return

        pygame.mixer.music.stop()
        pygame.mixer.music.play(-1)
        self.music_started = True

    def pause_music(self):
        if self.music_loaded:
            pygame.mixer.music.pause()

    def resume_music(self):
        if not self.music_loaded:
            return

        if pygame.mixer.music.get_busy():
            pygame.mixer.music.unpause()
        else:
            pygame.mixer.music.play(-1)

    def stop_music(self):
        if self.music_loaded:
            pygame.mixer.music.stop()