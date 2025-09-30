import requests
r = requests.get("https://api.github.com/repos/python/cpython")
data = r.json()
print("Nome:", data["name"])
print("Descrição:", data["description"])
print("Estrelas:", data["stargazers_count"])
