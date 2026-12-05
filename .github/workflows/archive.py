import savepagenow
import time

URLS = [
    "https://robey100.com",
    "https://defacube.serv00.net/RDHV/",
    "https://defacube.serv00.net/IRCED/",
    "https://defacube.serv00.net/ucp/",
    "https://defacube.serv00.net/sitemap.xml",
    "https://apidocs.sixteensrc.zip/",
    "https://jsr.io/@roseal/roblox-deeplink-parser",
    "https://gunterverse.com/"
]

MAX_RETRIES = 5
RETRY_DELAY = 15

def archive_url(url):
    for attempt in range(MAX_RETRIES + 1):
        try:
            print(f"Archiving: {url}")
            archive_url, captured = savepagenow.capture_or_cache(
                url,
                authenticate=True
            )
            if captured:
                print(f"Fresh capture: {archive_url}")
            else:
                print(f"Cached version used: {archive_url}")
            time.sleep(5)  # prevent rate limiting
    
        except Exception as e:
            error = str(e)
            if "429" in error and attempt < MAX_RETRIES:
                delay = RETRY_DELAY * (2 ** attempt)
                print(
                    f"Rate limited. "
                    f"Retry {attempt + 1}/{MAX_RETRIES} "
                    f"in {delay} seconds..."
                )
                time.sleep(delay)
            else:
                print(f"Failed: {url} -> {e}")
                return
for url in URLS:
    archive_url(url)

print("Done.")
