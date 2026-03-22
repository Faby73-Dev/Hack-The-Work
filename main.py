import requests
from bs4 import BeautifulSoup

def extraer_datos(job_title='developer', location='españa'):

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        #'User-Agent': random.choice(user_agents),
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
    }

    url = f"https://www.indeed.com/jobs?q={job_title}&l={location}"
    #url = f"https://api.github.com"
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print("Error al conectar con Indeed.")
        return [] 

    soup = BeautifulSoup(response.text, 'html.parser')
    job_listings = []

    # Recorre array en busca de los campos necesario
    for job in soup.find_all('div', class_='job_seen_beacon'):
        title = job.find('h2', class_='jobTitle').text.strip()
        company = job.find('span', class_='companyName').text.strip()
        location = job.find('div', class_='companyLocation').text.strip()
        job_listings.append({
            'title': title,
            'company': company,
            'location': location,
            'url': f"https://www.indeed.com{job.find('a')['href']}"  # URL de la oferta
        })

    return job_listings

# Cómo usar el scraper
if __name__ == "__main__":
    jobs = extraer_datos()
    for job in jobs:
        print(f"Título: {job['title']}, Empresa: {job['company']}, Ubicación: {job['location']}, URL: {job['url']}")