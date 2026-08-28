import yt_dlp
import gallery_dl
import os
from gallery_dl.job import DownloadJob, DataJob
from yt_dlp.utils import DownloadError
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DOWNLOAD_DIR = BASE_DIR / "downloads"

DOWNLOAD_DIR.mkdir(exist_ok=True)

gallery_dl.config.load()

def get_base_opts(prefix=''):
    return {
        'outtmpl': f"downloads/{prefix}"+"%(id)s.%(ext)s",
        'quiet': True,
        'format': 'bestvideo+bestaudio/best'
    }

def downloader(URL, opts, platform, id_type):
    downloaded_path = []

    def hook(d):
        nonlocal downloaded_path
        if d['status'] == 'finished':
            downloaded_path.append(d['filename'])
    opts['progress_hooks'] = [hook]
    try:
        print("Trying to download video")
        with yt_dlp.YoutubeDL(opts) as ydl:
            ydl.download([URL])
        print("yt-dlp finished, paths:", downloaded_path)
    except DownloadError as e: #yt_dlp.utils.DownloadError
        print(type(e),e)
        return img_downloader(URL, platform, id_type)
    if not downloaded_path:
        return img_downloader(URL, platform, id_type)
    return downloaded_path

abbr = {"instagram":"ig", "youtube": "yt", "tiktok": "tt", "twitter":"x"}

def img_downloader(URL, platform, id_type):
    print("img_downloader started()")
    gallery_dl.config.set(("extractor",), "directory", [])
    if "tiktok" in URL:
        gallery_dl.config.set(("extractor", "tiktok"), "image-filter", "type == 'image'")
    gallery_dl.config.set(("extractor",), "base-directory", str(DOWNLOAD_DIR))
    gallery_dl.config.set(("extractor", f"{platform}"), "filename", f"{{{id_type}}}_{{num}}.{{extension}}")
    gallery_dl.config.set(("extractor", f"{platform}"), "cookies", f"{abbr[platform]}_cookies.txt")
    print("img_downloader() in progress")
    before = set(os.listdir(r'C:\Users\JOHN\Downloads\multi-media-bot\downloads'))
    DownloadJob(URL).run()
    print("img_downloader() completed")
    after = set(os.listdir(r'C:\Users\JOHN\Downloads\multi-media-bot\downloads'))
    new_files = after - before
    base = r'C:\Users\JOHN\Downloads\multi-media-bot\downloads'
    new_files = [os.path.join(base, f) for f in after - before]
    return new_files   
    # DataJob(URL).run()

def instagram(URL):
    platform = 'instagram'
    id_type = 'post_id'
    opts = get_base_opts("ig_")
    return downloader(URL, opts, platform, id_type)

def youtube(URL): 
    opts = get_base_opts("yt_")
    return downloader(URL, opts, platform='', id_type='')

def tiktok(URL):
    platform = 'tiktok'
    id_type = 'id'
    opts = get_base_opts("tt_")
    return downloader(URL, opts, platform, id_type)

def twitter(URL):
    platform = 'twitter'
    id_type = 'tweet_id'
    opts = get_base_opts("tw_")
    return downloader(URL, opts, platform, id_type)

def url_router(URL):
    if 'instagram.com' in URL:
        return instagram(URL)
    elif 'youtube.com' in URL or 'youtu.be' in URL:
        return youtube(URL)
    elif 'tiktok.com' in URL:
        return tiktok(URL)
    elif 'x.com' in URL or 'twitter.com' in URL:
        return twitter(URL)
