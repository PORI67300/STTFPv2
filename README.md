# Générateur BE - modèle Word à la racine

## Structure GitHub attendue

Les fichiers doivent être directement à la racine du dépôt :

- app.py
- requirements.txt
- BE_proprietaire_cadastre_LF.docm ou autre modèle .docx/.docm

Pas besoin de dossier `templates`.

## Fonctionnement

L'application cherche automatiquement tous les modèles Word `.docx` ou `.docm` placés à la racine du projet.

## Cas disponibles

### CAS 1 - CADASTRE

Pas de zone adresse manuelle.
L'adresse est choisie via la liste `Adresse cadastre`.

### CAS 2 - LIVRE FONCIER

Pas de zone adresse manuelle.
L'adresse est choisie via la liste `Adresse Livre Foncier`.

### CAS 3 - PERSONNE PRIVÉE

Affichage des champs :

- Nom du destinataire privé
- Adresse du destinataire privé

## Variables à prévoir dans le modèle Word

- {{date}}
- {{cas}}
- {{ville}}
- {{destinataire}}
- {{adresse}}
- {{objet}}
- {{reference}}
- {{texte}}
- {{pieces_jointes}}
- {{expediteur}}
- {{suivi_par}}
- {{signature}}

## Lancement local

```bash
pip install -r requirements.txt
streamlit run app.py
```
