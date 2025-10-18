
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import os
import re
import requests
import time


load_dotenv()
username = os.getenv("UNAME")
vpn_switch = os.getenv("VPN_SWITCH")
year = str(input("What year do you want to query (YYYY)? "))
movies_2025 = []
movies_other = []
count_2025 = 0
count_other = 0
for i in range(1,13):
    print(f'Querying results for {i}/{year}...')
    i_str = str(i)
    url = f"https://letterboxd.com/{username}/diary/films/for/{year}/{i_str}/"
    r = requests.get(url)
    soup = BeautifulSoup(r.content,"html.parser")
    items = soup.find_all("div", {'data-item-name':re.compile(".*")})
    for item in items:
        if item['data-item-name'][-5:-1] == '2025':
            movies_2025.append(item['data-item-name'])
            count_2025 += 1
        else:
            movies_other.append(item['data-item-name'])
            count_other += 1
    os.system(vpn_switch)
    time.sleep(5)

print(f'# 2025 Movies Watched: {count_2025}\n2025 Movies: {movies_2025}')
print(f'# Other Movies Watched: {count_other}\nOther Movies: {movies_other}')