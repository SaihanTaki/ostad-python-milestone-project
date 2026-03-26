# 🎥 YouTube Video Summarizer

A simple and powerful **Streamlit app** that takes a YouTube video URL, extracts the transcript, and generates a concise **AI-powered** summary using **Google Gemini**.

---

## 🚀 Features

* 🔗 Input any YouTube video URL
* 📜 Automatically fetches video transcript
* 🤖 Generates short and clean summary using Gemini
* 💾 Saves transcript and summary locally
* 🎬 Embedded video preview inside the app
* 🧹 Clear/reset functionality

---

## 🖼️ App Screenshot

![App Screenshot](/screenshot.jpeg)


---

## 🛠️ Tech Stack

* **Frontend/UI:** Streamlit
* **LLM:** Google Gemini (gemini-2.5-flash)
* **Transcript API:** youtube-transcript-api
* **Environment Management:** python-dotenv

---

## 📂 Project Structure

```
.
├── transcripts/           # Saved transcripts
├── summaries/             # Generated summaries
├── app.py                 # Main Streamlit app
├── .env                   # API keys
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/youtube-summarizer.git
cd youtube-summarizer
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup Environment Variables

Create a `.env` file and add your Gemini API key:

```
GOOGLE_API_KEY=your_api_key_here
```

---

### 5. Run the App

```bash
streamlit run app.py
```

---

## 🧠 How It Works

1. User inputs a YouTube URL
2. Video ID is extracted
3. Transcript is fetched via API
4. Transcript is passed to Gemini
5. Summary is generated and displayed
6. Files are saved locally

---

## 📌 Example Workflow

```
YouTube URL → Transcript → Gemini → Summary
```

---

## ⚠️ Limitations

* Some videos may not have transcripts available
* Long transcripts may affect response time
* Depends on external API availability

---

## 💡 Future Improvements

* Add support for multiple languages
* Improve transcript cleaning
* Add downloadable summary button
* Add summarization styles (bullet, detailed, etc.)

---

## 🤝 Contributing

Feel free to fork this repo and submit pull requests!

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙌 Acknowledgements

* Streamlit
* YouTube Transcript API
* Google Gemini

---
