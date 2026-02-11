class Camera:
    def _init_(self, camera_quality):
        self.camera_quality = camera_quality

    def display_camera_details(self):
        print("Camera Quality:", self.camera_quality)


class MusicPlayer:
    def _init_(self, sound_quality):
        self.sound_quality = sound_quality

    def display_music_details(self):
        print("Sound Quality:", self.sound_quality)


class SmartPhone(Camera, MusicPlayer):
    def _init_(self, brand, camera_quality, sound_quality):
        self.brand = brand
        Camera._init_(self, camera_quality)
        MusicPlayer._init_(self, sound_quality)

    def display_smartphone_details(self):
        print("Brand:", self.brand)


sp = SmartPhone("Samsung", "64 MP", "Dolby Atmos")
sp.display_smartphone_details()
sp.display_camera_details()
sp.display_music_details()