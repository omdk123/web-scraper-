import requests
from bs4 import BeautifulSoup


url = "https://www.google.com"

# Requesting for data from website
response = requests.get(url)

# if request is successful (200)
if response.status_code == 200:
    # Data ko parse karna
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # printing website title
    print("Website ka Title hai:", soup.title.text)
else:
    print("Website tak pahunchne mein error aaya:", response.status_code)