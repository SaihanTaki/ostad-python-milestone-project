import streamlit as st
import os
import re
from youtube_transcript_api import YouTubeTranscriptApi
from google import genai
from dotenv import load_dotenv
load_dotenv()
from streamlit.web import cli


# ----------------------------
# Gemini API Config
# ----------------------------
client = genai.Client()

model = 'gemini-2.5-flash'


# ----------------------------
# Extract Video ID
# ----------------------------
    
def get_video_id(url):
    part = url.split("v=")[1]
    video_id = part.split("&")[0]
    return video_id



# ----------------------------
# Fetch Transcript
# ----------------------------

def fetch_transcript(video_id):
    ytt_api = YouTubeTranscriptApi()
    response = ytt_api.fetch(video_id)

    full_transcript = ""
    for short_transcript in response.snippets:
        full_transcript = full_transcript + short_transcript.text

    return full_transcript


# ----------------------------
# Save Transcript
# ----------------------------

def save_transcript(video_id, text):

    os.makedirs("transcripts", exist_ok=True)

    path = f"transcripts/{video_id}_transcript.txt"

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    return path


# ----------------------------
# Generate Summary
# ----------------------------

def generate_summary(transcript):

    prompt = f"""
    Summarize the following YouTube transcript in short. keep it clean and concise.
    Transcript:
    {transcript}
    """

    response = client.models.generate_content(
        model=model,
        contents=prompt
    )
    
    return response.text


# ----------------------------
# Save Summary
# ----------------------------

def save_summary(video_id, summary):

    os.makedirs("summaries", exist_ok=True)

    path = f"summaries/{video_id}_summary.txt"

    with open(path, "w", encoding="utf-8") as f:
        f.write(summary)

    return path



# ----------------------------
# Initialize session state
# ----------------------------
st.session_state.setdefault("summary", "")
st.session_state.setdefault("url", "")


# ----------------------------
# Clear Function
# ----------------------------

def clear_app():
    st.session_state.url = ""
    st.session_state.summary = ""


# ----------------------------
# Streamlit UI
# ----------------------------

st.title("🎥 YouTube Video Summarizer")

st.write("Paste a YouTube video URL and generate an AI summary.")

st.text_input("Enter YouTube URL", key="url")

col1, col2 = st.columns(2)

# Generate Summary Button
with col1:
    if st.button("Generate Summary"):

        try:

            with st.spinner("Processing video..."):

                video_id = get_video_id(st.session_state.url)

                st.subheader("🎬 Video Preview")
                st.video(st.session_state.url)

                transcript = fetch_transcript(video_id)

                transcript_path = save_transcript(video_id, transcript)

                summary = generate_summary(transcript)

                summary_path = save_summary(video_id, summary)

                st.session_state.summary = summary

        except Exception as e:
            st.error(f"Error: {e}")


# Clear Button
with col2:
    st.button("Clear", on_click=clear_app)


# Show Summary
if st.session_state.summary:

    st.subheader("📌 Video Summary")

    st.write(st.session_state.summary)

    st.write()

    st.subheader("📂 Files Saved")
    st.write(f"Transcript: {transcript_path}")
    st.write(f"Summary: {summary_path}")

