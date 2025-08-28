import os
import librosa

folder = "/home2/haitn/FastSpeech/raw_data/vispeech"
total_duration = 0.0

for filename in os.listdir(folder):
    if filename.endswith(".wav"):
        filepath = os.path.join(folder, filename)
        y, sr = librosa.load(filepath, sr=None)
        duration = librosa.get_duration(y=y, sr=sr)
        total_duration += duration

print(f"Tổng thời lượng: {total_duration:.2f} giây")
print(f"~ {total_duration / 60:.2f} phút")
print(f"~ {total_duration / 3600:.2f} giờ")
