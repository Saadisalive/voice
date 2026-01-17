import speech_recognition as sr
import pyttsx3
from deep_translator import GoogleTranslator

def setup_tts():
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Set speaking rate
    engine.setProperty('volume', 1.0)  # Set volume level
    return engine

def speech_to_text():
    recognizer = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("\n Speak now...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language='en-US')
        print(f"You said: {text}")
        return text
    
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError:
        print("Could not request results; check your network connection.")
    return None

def translate_text(text, target_language):
    translated = GoogleTranslator(source='en', target=target_language).translate(text)
    print(f"Translated text: {translated}")
    return translated

def choose_language():
    print("\nChoose target language:")
    print("1. hindi")
    print("2. Tamil")
    print("3. telugu")
    print("4. Marathi")
    print("5. Gujrati")

    choice = input("Enter the number corresponding to your choice: ")

    languages = {
        '1': 'hi',
        '2': 'ta',
        '3': 'te',
        '4': 'mr',
        '5': 'gu'
    }
    return languages.get(choice, "hi")

def main():
    print("\n======================================")
    print("  Speech-to-Text Translator with Voice Output  ")
    print("========================================")

    engine = setup_tts()
    target_language = choose_language()

    original_text = speech_to_text()

    if original_text:
        translated_text = translate_text(original_text, target_language)
        print("\nSpeaking the translated text...")
        engine.say(original_text)
        engine.runAndWait()

    print("\nProgram finished.")

if __name__ == "__main__":
    main()
    