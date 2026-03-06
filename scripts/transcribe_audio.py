import os
import whisper

DATASETS = [
    "dataset/demo_calls",
    "dataset/onboarding_calls"
]

model = whisper.load_model("base")

for DATASET in DATASETS:

    if not os.path.exists(DATASET):
        continue

    files = os.listdir(DATASET)
    print(f"Scanning folder: {DATASET}")
    print("Files found:", files)

    for file in files:

        if not file.endswith(".m4a"):
            continue

        audio_path = os.path.join(DATASET, file)
        transcript_path = os.path.join(DATASET, file.replace(".m4a", ".txt"))

        if os.path.exists(transcript_path):
            print("Skipping already transcribed:", file)
            continue

        print("Transcribing:", file)

        result = model.transcribe(audio_path)

        with open(transcript_path, "w") as f:
            f.write(result["text"])

        print("Saved transcript →", transcript_path)