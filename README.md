# Jarvis – Python voice assistant
## Features:
1) Voice interaction - Listen to user input using microphone
2) LLM Integration: Send transcribed text to a local LLM for responses
3) TTS: Jarvis "voices" its responses using pyttsx3

## Requirements
1) Python 3.13 (but previous versions should work as well)
2) Ollama (https://ollama.com/) and load one of the models `ollama pull gemma:2b`
3) FFmpeg (https://www.gyan.dev/ffmpeg/builds/)
4) Python packages: `pip install SpeechRecognition pyttsx3 pyaudio openai-whisper soundfile requests`
Alternatively use uv: `uv sync`

## How to run
1) Run ollama: `ollama serve`
2) Run script: `python jarvis.py`
3) Follow the instructions. Voice commands are recorded after pressing Enter key and stopped after pressing it again.
4) To stop the Jarvis, type `exit`

## Example:
![img.png](img.png)
