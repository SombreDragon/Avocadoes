# Notes d'orateur - Webinaire Monte Carlo & Beta-PERT

Durée cible : 15 minutes, hors questions longues.

## Message principal

La simulation Monte Carlo ne remplace pas le planning : elle transforme un planning déterministe en une courbe de confiance exploitable pour décider.

## Déroulé recommandé

| Slide | Temps | Intention | Notes d'animation |
| --- | ---: | --- | --- |
| 1. Titre | 0:45 | Poser le sujet | Annoncer que l'objectif n'est pas de faire un cours de statistiques, mais de montrer comment passer de trois hypothèses par activité à une date projet défendable. |
| 2. Objectif | 1:00 | Cadre de la session | Dire que le public doit repartir avec trois réflexes : estimer O/M/P, lire P50/P80/P90, relier les résultats aux décisions. |
| 3. Date unique | 1:20 | Créer le besoin | Exemple : deux plannings peuvent afficher la même date de fin, mais l'un est stable et l'autre très exposé. La date seule ne dit pas le risque. |
| 4. Trois hypothèses | 1:30 | Expliquer l'entrée du modèle | Insister sur les questions d'atelier : "optimiste mais crédible", "plus probable", "pessimiste raisonnable". Les bornes doivent être documentées. |
| 5. Beta-PERT | 1:40 | Rendre la méthode accessible | Présenter la formule de moyenne comme intuition, sans détailler la fonction beta. Message simple : le modèle tire plus souvent autour de la valeur probable. |
| 6. Monte Carlo | 1:30 | Décrire le moteur | Dire qu'une itération = un futur possible. Le réseau de dépendances reste inchangé; seules les durées changent à chaque tirage. |
| 7. Exemple | 1:30 | Rendre concret | Expliquer le mini-réseau : A ouvre B/C, D attend B/C, E termine. Souligner que le chemin critique peut changer selon les tirages. |
| 8. Distribution | 2:00 | Montrer la lecture des résultats | Lire P50, P80, P90. Formulation utile : "si nous annonçons P80, nous acceptons environ 20 % de risque de dépassement selon les hypothèses actuelles." |
| 9. Contributeurs | 1:20 | Passer de l'analyse à l'action | L'indice de criticité sert à prioriser les efforts. Une activité très incertaine mais rarement critique peut être moins urgente qu'une activité souvent critique. |
| 10. Décisions | 1:15 | Traduire en management projet | Relier les percentiles aux engagements, aux marges planning, aux actions fournisseurs/ressources, à la gouvernance. |
| 11. Pièges | 1:10 | Sécuriser la crédibilité | Dire que le modèle peut donner une illusion de précision. La discipline porte sur les hypothèses, les corrélations et la mise à jour. |
| 12. Conclusion | 1:00 | Ancrer les messages | Terminer sur la question : "quelle décision allons-nous changer grâce à cette simulation ?" |

## Variante si vous avez déjà vos données projet

Remplacez les éléments suivants dans la présentation :

1. Slide 7 : substituer le tableau exemple par 5 à 8 activités représentatives de votre projet.
2. Slide 8 : remplacer P50/P80/P90 par vos résultats réels.
3. Slide 9 : remplacer les barres d'indice de criticité par votre analyse de sensibilité ou votre top risques planning.
4. Slide 10 : ajouter les décisions réellement prises ou à arbitrer dans votre société.

## Phrases utiles pendant la présentation

- "Le planning déterministe donne une date; Monte Carlo donne la confiance associée à cette date."
- "P80 n'est pas une date magique : c'est une date cohérente avec les hypothèses et le niveau de risque accepté."
- "La simulation est surtout un outil de conversation entre planning, risques, ressources et engagement client."
- "Une courbe très large n'est pas un échec du modèle : c'est souvent le signal que le projet manque de certitude ou de maîtrise sur quelques activités."

## Questions probables et réponses courtes

### Combien d'itérations faut-il ?

Pour une présentation ou un planning de taille courante, quelques milliers peuvent suffire à stabiliser les percentiles. En production, on utilise souvent 10 000 itérations ou plus et on vérifie la stabilité des résultats.

### Pourquoi ne pas utiliser simplement la moyenne ?

La moyenne ne dit pas la probabilité de tenir une date cible. Les percentiles répondent mieux à la question managériale : quel risque de dépassement acceptons-nous ?

### Que faire si les activités sont corrélées ?

Il faut éviter de supposer une indépendance totale si un même aléa touche plusieurs activités : fournisseur commun, ressource critique, météo, gel de conception. Selon l'outil, on ajoute une corrélation, un risque commun ou un scénario partagé.

### Comment éviter des hypothèses biaisées ?

Faire challenger les bornes par les responsables, utiliser l'historique de projets comparables, documenter les raisons des valeurs O/M/P et mettre à jour la simulation quand de nouvelles informations arrivent.
