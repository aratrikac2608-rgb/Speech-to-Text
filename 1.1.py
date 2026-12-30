
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env file
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

# Application heading
st.title("Speech to Image Converter")
st.write("Convert speech to AI generated images")

# Check API key
if groq_api_key:
    st.success("Groq API connected successfully!")
else:
    st.error("Groq API key not found. Check your .env file.")

# Audio upload section
st.subheader("Upload an audio file")

audio_file = st.file_uploader(
    "Choose an audio file",
    type=["mp3", "wav", "m4a", "ogg"]
)

# Display uploaded audio
if audio_file is not None:

    st.success("Audio uploaded successfully!")

    st.audio(audio_file)

    st.write("File name:", audio_file.name)

    # Speech to text button
    if st.button("Convert Speech to Text"):

        if not groq_api_key:
            st.error("Please check your Groq API key.")

        else:
            try:
                client = Groq(api_key=groq_api_key)

                with st.spinner("Converting speech into text..."):

                    transcription = client.audio.transcriptions.create(
                        file=(
                            audio_file.name,
                            audio_file.getvalue()
                        ),
                        model="whisper-large-v3-turbo"
                    )

                st.subheader("Your Transcribed Text")

                st.success("Speech converted successfully!")

                st.write(transcription.text)

            except Exception as e:
                st.error(f"Something went wrong: {e}")

else:
    st.info("Please upload an audio file.")
