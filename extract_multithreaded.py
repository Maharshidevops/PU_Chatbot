import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from concurrent.futures import ThreadPoolExecutor, as_completed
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

def get_pending_tasks():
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
        
    tasks = []
    
    for full_url in all_links:
        parsed = urlparse(full_url)
        p = parsed.path.strip("/")
        if not p:
            continue
            
        local_dest = f"pages/{p.replace('/', '_')}.html"
        local_path = os.path.join(WORKSPACE, local_dest)
        
        if not os.path.exists(local_path):
            tasks.append((full_url, local_dest))
            
    return tasks

def worker_task(url, dest):
    try:
        process_page_from_url(url, dest)
        return True, url
    except Exception as e:
        return False, f"{url}: {str(e)}"

def run():
    tasks = get_pending_tasks()
    print(f"Executing {len(tasks)} pending extractions with ThreadPoolExecutor...")
    
    # Run with 20 threads to ensure fast completion
    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = {executor.submit(worker_task, url, dest): url for url, dest in tasks}
        completed = 0
        for future in as_completed(futures):
            completed += 1
            success, msg = future.result()
            if completed % 50 == 0:
                print(f"Progress: {completed}/{len(tasks)} completed.")

    print(f"Finished extracting all pending pages!")

if __name__ == "__main__":
    run()
