# Slay-oT-Project !

# Concept
Analyse du comportement des étudiants à leur bureau pour leur fournir des données sur leurs habitudes et leur environnement pour les aider à l'améliorer.

## Capteurs
Caméra de l'ordinateur 
Capteur de température 

## Récolte et utilisation des données
Application desktop (et mobile ?) qui récolte les données des différents capteurs. Un algorithme [À DÉTERMINER] les traites pour déduire des conseils d'amélioration. L'application fournit finalement à l'utilisateur deux pages : une du pure statistiques et une de conseil. 


# préparation présentation 8 décembre

## global analysys why it could be important
millions of stutend over the world, many spending hours behind their computers.  
impact on performance and focus   
impact on health   
analysis of habits : allow to advise each student personnaly and underestand better the behavior on a global scale. 

## explain exactly what we want to do
use of differents sensors to collect data on a student's posture and focus while working, to then provide advises   
posture : camera of laptop, pressure sensors in the chair --> suggestions on how to seat better. 
movement : movement/pressure sensors --> regular reminders to move if it's not the case.   
eyesight : camera --> recommandations to unfocus (look away from the laptop) once in a while. 
focus : camera and movement sensors --> learn about your attention span (when you unfocus/fall asleep, when you move around a lot) and advises you breaks when you need them. 
wrists conforts : a carpet that detects touch under the computer --> evaluates the position of your wrists and tells you what to change. 

## the role of each person
4 members : Jeanne HARTWEG, Gabriel VALENTE, Louis DUGRÉ, Hélias GODARD--DELONGEAS (role 2)

The roles :
- (Role 1) Respo sensors : choice of the sensors and data sending ;
- (Role 2) Respo Platform and Thingsboard : test and simulations of the architecture ;
- (Role 3) Respo Data and algorithm : implementation of algorithm(s) to turn the data into statitics and advices for the user ;
- (Role 4) Respo Software and coordination : construction of the site / app.

What everyone must do : 
- assess security and RGPD issues inherent to each role;
- help redacting report and coordinate with the others


## technical design

| Elements | Ideas | Issues / Choices to make |
| --- | --- | --- |
| Sensors | Computer Camera, Pressure sensors | --- |
| Communication | 15.4, BLE, Wi-Fi ?| --- |
| Plateform | Thingsboard ? | --- |
| Analysis |  | Faut choisir un algorithm ? Est-ce qu'on fait tourner un IA ? |
| Software | Desktop | Mobile application ? |

## plan for the next 2 months
1) until 14 December --> Assume an creative IoT application, and do a background study on the importance of your selected topic
2) until 4 January --> Design its own, most suitable IoT architecture using the 6-layer design.
3) until 25 January --> Perform various tests (Theoretically or quantitatively) through comparison to JUSTIFY that this is a good architecture
4) until 2 February --> Do a self-limitation analysis to understand that there is never a one-size-fits-all solution.



