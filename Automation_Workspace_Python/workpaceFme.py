# executer un workspace FME par python avec subprocess()
# simple et rapide à mettre en place

import subprocess
fme_path=r"c:\programme files\FME\fme.exe"
worspace = "c:±mes_projets\mon_workspace.fmw"

subprocess.run([
    fme_path, 
    worspace,
    # avec parametres tres utulisés
    "--SourceDataset_SHAPEFILE", r"C:\data\input.shp",
    "--DestDataset_POSTGIS", "my_database"
])

# Avec FME server(flow) et l'API python:

import requests

url = "https://mon-serveur-fme/fmerest/v3/transformations/submit/myRepo/myWorkspace"

headers = {
    "Authorization": "fmetoken MON_TOKEN"
}

params = {
    "publishedParameters": [
        {
            "name": "SourceDataset_SHAPEFILE",
            "value": r"C:\data\input.shp"
        }
    ]
}

response = requests.post(url, json=params, headers=headers)

print(response.json())


