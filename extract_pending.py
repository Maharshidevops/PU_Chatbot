import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from extract_assets import process_page_from_url, BASE_URL, WORKSPACE

def get_all_internal_links(src_url):
    try:
        response = requests.get(src_url, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            links = set()
            for a in soup.find_all('a', href=True):
                href = a['href']
                if not href.startswith("http") or href.startswith(BASE_URL) or "admissions.paruluniversity" in href:
                    full_url = href if href.startswith("http") else urljoin(BASE_URL, href)
                    links.add(full_url)
            return links
    except Exception as e:
        pass
    return set()

def scan_and_download_pending():
    # Start with the roots we know
    roots = [
        BASE_URL,
        urljoin(BASE_URL, "about-us/"),
        urljoin(BASE_URL, "academics/all-programs/"),
        "https://admissions.paruluniversity.ac.in/",
        urljoin(BASE_URL, "placements/"),
        urljoin(BASE_URL, "research/"),
        urljoin(BASE_URL, "faculty/"),
        urljoin(BASE_URL, "international-relations/"),
        urljoin(BASE_URL, "life-at-pu/"),
        urljoin(BASE_URL, "connect-with-us/")
    ]
    
    all_links = set(roots)
    for r in roots:
        all_links.update(get_all_internal_links(r))
        
    print(f"Found {len(all_links)} total internal links from roots.")
    
    pending_count = 0
    for full_url in all_links:
        parsed = urlparse(full_url)
        # ignore anchors or extremely weird paths
        p = parsed.path.strip("/")
        if not p:
            continue
            
        local_dest = f"pages/{p.replace('/', '_')}.html"
        local_path = os.path.join(WORKSPACE, local_dest)
        
        if not os.path.exists(local_path):
            print(f"Creating pending page: {local_dest} from {full_url}")
            process_page_from_url(full_url, local_dest)
            pending_count += 1
            
    print(f"Successfully processed {pending_count} pending pages.")

if __name__ == "__main__":
    scan_and_download_pending()
