# Webinaire Monte Carlo & Beta-PERT

Ce dossier contient un support de présentation en français pour un webinaire de 15 minutes sur la simulation d'un planning projet avec Monte Carlo et Beta-PERT.

## Fichiers

- `webinaire_monte_carlo_beta_pert.pptx` : présentation PowerPoint prête à utiliser ou adapter.
- `webinaire_monte_carlo_beta_pert_notes.md` : notes d'orateur, déroulé minute par minute et questions/réponses possibles.
- `generate_monte_carlo_webinar.py` : script de génération du PowerPoint.
- `requirements.txt` : dépendance Python nécessaire pour régénérer le PowerPoint.

## Régénérer le PowerPoint

```bash
python3 -m pip install --user -r docs/requirements.txt
python3 docs/generate_monte_carlo_webinar.py
```

## Adaptation conseillée

Remplacez les données fictives des slides 7 à 9 par vos résultats réels :

1. activités, dépendances et hypothèses optimiste / probable / pessimiste ;
2. percentiles P50, P80 et P90 de votre simulation ;
3. activités les plus critiques ou principaux contributeurs au risque planning.
