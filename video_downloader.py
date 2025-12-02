import yt_dlp
import argparse

def download_video(url, username=None, password=None, cookies_from_browser=None):
    ydl_opts = {
        'outtmpl': '%(title)s.%(ext)s',
    }
    if username and password:
        ydl_opts['username'] = username
        ydl_opts['password'] = password
    if cookies_from_browser:
        ydl_opts['cookiesfrombrowser'] = (cookies_from_browser,)
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download video from Instagram URL")
    parser.add_argument("url", help="Instagram video URL")
    parser.add_argument("--username", help="Instagram username (optional, for private content)")
    parser.add_argument("--password", help="Instagram password (optional, for private content)")
    parser.add_argument("--cookies-from-browser", help="Browser to extract cookies from (e.g., chrome, firefox)")
    args = parser.parse_args()
    download_video(args.url, args.username, args.password, args.cookies_from_browser)