Ce dossier contient les éléments pour utiliser thingsboard.

## docker-compose.yml
Fichier de configuration docker.\
Pour lancer le docker : docker compose up -d (avec l'application Docker lancée)\
Pour l'arrêter : docker compose stop\
Pour le redémarrer : docker compose start

## Once you're on thingsboard
The tenant's mail used for this project is slayot@slay.fr and the password is ILoveToSlay

## Simulation
Ce dossier contient des programmes de simulation pour vérifier le bon fonctionnement de Thingsboard.

### send_light.py
Utilisation classique : python3 -m send_light.py DEVICE_TOKEN\
Envoie des données (valeurs lumineuses) à l'appareil identifié par DEVICE_TOKEN pour vérifier qu'il les reçoit bien et pour les traiter sur Thingboard.
