import os
from youtube_transcript_api import YouTubeTranscriptApi
from google import genai
from dotenv import load_dotenv
load_dotenv()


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
    Summarize the following YouTube transcript in clear bullet points. 
    Don't make it long. keep it clear and concise.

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
# Orchestration
# ----------------------------

def main():

    try:
        url = input("Enter a youtube url: ")
        print(f"Youtube Video URL: {url}")
        print()
        
        print("Extracting Video id from the youtube url....")
        video_id = get_video_id(url) 
        print(f"Extracted Video ID: {video_id}")
        print()
        
        print("Fetching video transcript....")
        transcript = fetch_transcript(video_id)
        print(f"Transcript Length: {len(transcript)}")
        print()
    
        print("Saving transcirpt...")
        transcript_filepath = save_transcript(video_id, transcript)
        print(f"Transcrip saved to: {transcript_filepath}")
        print()
    
        print("Generating AI Summary....")
        summary = generate_summary(transcript) # AI Model
        print(f"Generated Summary Length: {len(summary)}")
        print()
    
        print("Saving summary...")
        summary_filepath = save_summary(video_id, summary)
        print(f"Summary saved to: {summary_filepath}")
        print()
    
        print("Displaying Summary")
        print("="*50)
        print(summary) 
        
    except Exception as e:
        print(f"\n\nError: {e}")

    return


if __name__ == "__main__":
    main()