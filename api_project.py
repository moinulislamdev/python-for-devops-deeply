import requests

url = "https://api.github.com/repos/kubernetes/kubernetes/pulls"
response = requests.get(url)
data = response.json()

for pull in data:
    print("Title:", pull["title"])
    print("Number:", pull["number"])
    print("State:", pull["state"])
    print("-------------------")