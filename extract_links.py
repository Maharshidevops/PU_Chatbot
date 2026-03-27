from bs4 import BeautifulSoup

with open('index.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f, 'html.parser')

links = set()
for a in soup.find_all('a', href=True):
    links.add(a['href'])

print("Found", len(links), "unique links.")
for l in list(links)[:20]:
    print(l)
