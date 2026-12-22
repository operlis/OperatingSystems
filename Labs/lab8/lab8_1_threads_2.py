import urllib.request
import time
import os
import threading

img_urls = [
    'https://images.unsplash.com/photo-1516117172878-fd2c41f4a759',
    'https://images.unsplash.com/photo-1532009324734-20a7a5813719',
    'https://images.unsplash.com/photo-1524429656589-6633a470097c',
    'https://images.unsplash.com/photo-1530224264768-7ff8c1789d79',
    'https://images.unsplash.com/photo-1564135624576-c5c88640f235',
    'https://images.unsplash.com/photo-1541698444083-023c97d3f4b6',
    'https://images.unsplash.com/photo-1522364723953-452d3431c267',
    'https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e',
    'https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99',
    'https://images.unsplash.com/photo-1516972810927-80185027ca84',
    'https://images.unsplash.com/photo-1550439062-609e1531270e',
    'https://images.unsplash.com/photo-1549692520-acc6669e2f0c'
]

# Ensure the 'Images' directory exists
if not os.path.exists('Images'):
    os.makedirs('Images')

def download_image(index, img_url):
    save_as = os.path.join('Images', f"image_{index}.jpg")
    urllib.request.urlretrieve(img_url, save_as)
    print(f"Saved {img_url} as {save_as}") 

# Single thread
start = time.perf_counter()
for index, img_url in enumerate(img_urls):
    download_image(index, img_url)
end = time.perf_counter()
print(f"All images have been downloaded using a single thread. Time elapsed: {round(end-start, 2)} seconds")

# Multithread
start = time.perf_counter()
threads = []
for index, img_url in enumerate(img_urls):
    thread = threading.Thread(target=download_image, args=(index, img_url))
    threads.append(thread)
    thread.start()

# Wait for all threads to complete
for thread in threads:
    thread.join()

end = time.perf_counter()
print(f"All images have been downloaded using multithreading. Time elapsed: {round(end-start, 2)} seconds")