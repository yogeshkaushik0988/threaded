import threading
import requests
import os

def download_file(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for HTTP errors
        filename = os.path.basename(url)
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"{filename} downloaded successfully.")
    except requests.exceptions.RequestException as e:
        print(f"Failed to download {url}: {e}")

# List of file URLs to download
urls = [
    'https://example.com/file1.jpg',
    'https://example.com/file2.jpg'
]

threads = []

# Start a thread for each download
for url in urls:
    t = threading.Thread(target=download_file, args=(url,))
    t.start()
    threads.append(t)

# Wait for all threads to complete
for t in threads:
    t.join()
print("All downloads completed.")