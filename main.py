import requests
import time

# Ton lien source qui contient les matchs
URL_SOURCE = "https://sofa-score-stats--williamsat.replit.app/api/data"

def transfert_automatique():
    try:
        # On aspire les données de Replit
        r = requests.get(URL_SOURCE)
        if r.status_code == 200:
            # On enregistre le fichier pour ton bot Pydroid
            with open("matchs_live.json", "w") as f:
                f.write(r.text)
            print("Transfert réussi.")
    except:
        pass

while True:
    transfert_automatique()
    time.sleep(60) # Il travaille tout seul chaque minute
