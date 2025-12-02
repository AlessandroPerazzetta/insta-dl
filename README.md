# Instagram Video Downloader

A simple Python script to download videos from Instagram URLs.

## Requirements

- Python 3.6+
- yt-dlp

## Installation

1. Clone or download this repository.
2. Install dependencies: `pip install -r requirements.txt`

## Usage

Run the script with an Instagram video URL as argument:

```bash
python video_downloader.py "https://www.instagram.com/p/EXAMPLE/"
```

For private or age-restricted content, provide your Instagram credentials:

```bash
python video_downloader.py "https://www.instagram.com/p/EXAMPLE/" --username your_username --password your_password
```

Alternatively, use cookies from your browser (recommended for age-restricted content):

```bash
python video_downloader.py "https://www.instagram.com/p/EXAMPLE/" --cookies-from-browser chrome
```

Make sure the browser is logged into Instagram.

The video will be downloaded to the current directory with the title as filename.

## Troubleshooting

- Make sure the URL is a valid Instagram video post.
- If download fails, check your internet connection and try again.
- For private or age-restricted content, use the --username and --password options or --cookies-from-browser.
- Ensure your browser is logged into Instagram if using --cookies-from-browser.
- yt-dlp supports many sites, but this is optimized for Instagram.