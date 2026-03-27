import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import re

# Base URLs
BASE_URL = "https://paruluniversity.ac.in/"
WORKSPACE = r"c:\Users\hp\OneDrive\Desktop\parul"

def download_file(url, folder):
    if not url.startswith("http"):
        url = urljoin(BASE_URL, url)
    
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename or filename == "/":
        filename = "index.html"
    
    # Clean up filename (remove queries)
    filename = filename.split('?')[0]
    if not '.' in filename:
        filename += ".html"
    
    path = os.path.join(WORKSPACE, folder, filename)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    if os.path.exists(path):
        return f"{folder}/{filename}"
        
    try:
        response = requests.get(url, stream=True, timeout=10)
        if response.status_code == 200:
            with open(path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            print(f"Downloaded: {url}")
            return f"{folder}/{filename}"
    except Exception as e:
        print(f"Failed to download {url}: {e}")
    return None

def process_css(local_path):
    filepath = os.path.join(WORKSPACE, local_path)
    if not os.path.exists(filepath):
        return
        
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Find all url() references
    urls = re.findall(r'url\((.*?)\)', content)
    for url in urls:
        url = url.strip('"\'')
        if not url.startswith("data:") and not url.startswith("http"):
             # For relative paths in CSS, we need to handle them carefully.
             # But for a clone, we can just download them to a flat assets folder.
             pass
    # CSS processing of internal assets in minified files can be complex.
    # We will skip deep CSS asset extraction for now to focus on HTML pages.

def process_page_from_url(source_url, local_dest):
    local_path = os.path.join(WORKSPACE, local_dest)
    os.makedirs(os.path.dirname(local_path), exist_ok=True)
    
    try:
        print(f"Requesting {source_url}...")
        response = requests.get(source_url, stream=True, timeout=10)
        if response.status_code == 200:
            html = response.text
            soup = BeautifulSoup(html, 'html.parser')
            
            # Depth for relative paths
            depth = local_dest.count('/')
            rel_prefix = "../" * depth
            
            # Process CSS
            for link in soup.find_all('link', rel='stylesheet'):
                href = link.get('href')
                if href:
                    local_asset = download_file(href, "assets/css")
                    if local_asset:
                        link['href'] = rel_prefix + local_asset
            
            # Process JS
            for script in soup.find_all('script', src=True):
                src = script.get('src')
                if src:
                    local_asset = download_file(src, "assets/js")
                    if local_asset:
                        script['src'] = rel_prefix + local_asset
                        
            # Process Images
            for img in soup.find_all('img'):
                src = img.get('src')
                if src:
                    local_asset = download_file(src, "assets/images")
                    if local_asset:
                        img['src'] = rel_prefix + local_asset
                
                for attr in ['data-src', 'data-lazy-src', 'srcset']:
                    val = img.get(attr)
                    if val:
                        try:
                            u = val.split(',')[0].strip().split(' ')[0]
                            download_file(u, "assets/images")
                        except: pass

            # Background images
            for tag in soup.find_all(style=re.compile(r'url\(')):
                style = tag['style']
                urls = re.findall(r'url\((.*?)\)', style)
                for url in urls:
                    url = url.strip('"\'')
                    local_asset = download_file(url, "assets/images")
                    if local_asset:
                        tag['style'] = style.replace(url, rel_prefix + local_asset)

            # Rewrite internal links
            for a in soup.find_all('a', href=True):
                href = a.get('href')
                if href and (not href.startswith("http") or href.startswith(BASE_URL) or "admissions.paruluniversity" in href):
                    p = urlparse(href if href.startswith("http") else urljoin(BASE_URL, href)).path.strip("/")
                    if not p:
                        a['href'] = rel_prefix + "index.html"
                    else:
                        # Map to our pages folder
                        a['href'] = rel_prefix + f"pages/{p.replace('/','_')}.html"

            with open(local_path, 'w', encoding='utf-8') as f:
                f.write(str(soup))
            print(f"Processed: {local_dest}")
    except Exception as e:
        print(f"Failed to process {source_url}: {e}")

if __name__ == "__main__":
    mappings = [
        (BASE_URL, "index.html"),
        (urljoin(BASE_URL, "about-us/"), "pages/about-us.html"),
        (urljoin(BASE_URL, "academics/all-programs/"), "pages/all-programs.html"),
        ("https://admissions.paruluniversity.ac.in/", "pages/admissions.html"),
        (urljoin(BASE_URL, "placements/"), "pages/placements.html"),
        (urljoin(BASE_URL, "research/"), "pages/research.html"),
        (urljoin(BASE_URL, "faculty/"), "pages/faculty.html"),
        (urljoin(BASE_URL, "international-relations/"), "pages/international-relations.html"),
        (urljoin(BASE_URL, "life-at-pu/"), "pages/life-at-pu.html"),
        (urljoin(BASE_URL, "connect-with-us/"), "pages/connect-with-us.html")
    ]
    
    for url, dest in mappings:
        process_page_from_url(url, dest)
    print("Done!")
