import json

alunos = {"alunos":[{"id":1,"nome":"Ana"}]}
with open("alunos.json","w") as f:
    json.dump(alunos,f,indent=2)

with open("alunos.json") as f:
    print(json.load(f))
