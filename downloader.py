import yt_dlp
import os

def download_playlist_as_mp3(playlist_url, output_path='downloads'):
    os.makedirs(output_path, exist_ok=True)

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(
            output_path,
            '%(playlist_index)02d - %(title)s.%(ext)s'
        ),
        'ignoreerrors': True,
        'noplaylist': False,
        'restrictfilenames': True,
        'writethumbnail': True,
        'postprocessors': [
            {
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            },
            {'key': 'EmbedThumbnail'},
            {'key': 'FFmpegMetadata'},
        ],
    }

    print(f"Downloading playlist: {playlist_url}")
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([playlist_url])
    print("Download complete!")

if __name__ == "__main__":
    url = input("Enter the YouTube Playlist URL: ").strip()
    download_playlist_as_mp3(url)