
import io
import speech_recognition as sr

from gtts import gTTS


def speech_to_text(audio_bytes):

    recognizer = sr.Recognizer()

    try:

        audio_file = io.BytesIO(audio_bytes)

        with sr.AudioFile(audio_file) as source:

            audio = recognizer.record(source)

        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        return text

    except sr.UnknownValueError:

        return "Speech could not be understood."

    except sr.RequestError:

        return "Speech recognition service unavailable."

    except Exception as e:

        return f"Audio error: {e}"


def text_to_speech(text):

    try:

        speech = gTTS(
            text=text,
            lang="en"
        )

        audio_buffer = io.BytesIO()

        speech.write_to_fp(audio_buffer)

        audio_buffer.seek(0)

        return audio_buffer.getvalue()

    except Exception as e:

        print("TTS Error:", e)

        return None
