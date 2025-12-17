# YouTube Playlist to MP3 Downloader 🎵

A simple Python application that downloads **entire YouTube playlists** and converts each video into a **high-quality MP3 file** using `yt-dlp` and `FFmpeg`.

---

## ✨ Features

- 📥 Download full YouTube playlists
- 🎧 Convert videos to MP3 (192 kbps)
- 🖼 Embed thumbnail as album art
- 📝 Embed metadata (title, artist, etc.)
- 🔢 Automatically numbers tracks in playlist order
- ⚠️ Skips broken or unavailable videos

---

## 🛠 Requirements

### System Dependencies
Make sure **FFmpeg** is installed:

```bash
sudo apt install ffmpeg
````

Verify installation:

```bash
ffmpeg -version
```

---

### Python Version

* Python **3.10+** (tested on Python 3.12)

---

## 📦 Installation

### 1️⃣ Clone or create the project folder

```bash
mkdir yt-converter
cd yt-converter
```

### 2️⃣ Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Python dependencies

```bash
pip install yt-dlp
```

---

## 🚀 Usage

Save the script as `download_playlist.py`, then run:

```bash
python download_playlist.py
```

When prompted, paste a **YouTube playlist URL**:

```text
Enter the YouTube Playlist URL: https://www.youtube.com/playlist?list=XXXX
```

---

## 📁 Output

* MP3 files are saved in the `downloads/` folder
* File naming format:

```text
01 - Video_Title.mp3
02 - Video_Title.mp3
```

* Thumbnails are embedded as album art
* Metadata is included for better media player support

---

## 🧠 How It Works

* `yt-dlp` downloads the best available audio
* `FFmpeg` converts audio to MP3
* Playlist order is preserved using `playlist_index`
* Invalid characters are automatically removed from filenames

---

## ⚠️ Legal Notice

Downloading content from YouTube may violate **YouTube’s Terms of Service** unless:

* You own the content
* The content is Creative Commons
* You have explicit permission from the copyright holder

Use this tool **responsibly**.

---

## 📌 Future Improvements (Ideas)

* GUI interface (Tkinter / PyQt)
* Select audio quality
* Download individual videos
* Progress bar
* Resume interrupted downloads

---

## 🤝 Contributing

Pull requests and improvements are welcome!
Feel free to fork and customize the project.

---

## 🧑‍💻 Author

Created by **just-bm**

---

