import streamlit as st
from docxtpl import DocxTemplate
from io import BytesIO
from datetime import date
from pathlib import Path

st.set_page_config(page_title="Générateur de bordereau d'envoi", layout="centered")

st.title("Générateur de bordereau d'envoi")
st.caption("Le modèle Word est recherché directement à la racine du projet, à côté de app.py.")

BASE_DIR = Path(__file__).parent

# Recherche directe à la racine : .docx ou .docm
templates = sorted(list(BASE_DIR.glob("*.docx")) + list(BASE_DIR.glob("*.docm")))

if not templates:
    st.error("Aucun modèle Word trouvé à la racine du projet.")
    st.info("Dépose ton modèle .docx ou .docm directement à côté de app.py dans GitHub.")
    st.stop()

template_names = [t.name for t in templates]

selected_template = st.selectbox(
    "Modèle Word à utiliser",
    template_names
)

template_path = BASE_DIR / selected_template

CADASTRES = {
    "Metz": {
        "destinataire": "Service du Cadastre",
        "adresse": "Centre des Finances Publiques\n8 rue des Clercs\n57000 METZ",
    },
    "Strasbourg": {
        "destinataire": "Service du Cadastre",
        "adresse": "Centre des Finances Publiques\n35 avenue des Vosges\n67000 STRASBOURG",
    },
}

LIVRES_FONCIERS = {
    "Metz": {
        "destinataire": "Livre Foncier",
        "adresse": "Tribunal judiciaire de Metz\n3 rue Haute Pierre\n57000 METZ",
    },
    "Strasbourg": {
        "destinataire": "Livre Foncier",
        "adresse": "Tribunal judiciaire de Strasbourg\nQuai Finkmatt\n67000 STRASBOURG",
    },
}

TEXTES = {
    "CAS 1 - CADASTRE": "Veuillez trouver ci-joint les documents destinés au service du cadastre.",
    "CAS 2 - LIVRE FONCIER": "Veuillez trouver ci-joint les documents destinés au Livre Foncier.",
    "CAS 3 - PERSONNE PRIVÉE": "Veuillez trouver ci-joint les éléments relatifs au dossier cité en objet.",
}

st.subheader("Paramétrage du bordereau")

cas = st.radio(
    "Type d'envoi",
    ["CAS 1 - CADASTRE", "CAS 2 - LIVRE FONCIER", "CAS 3 - PERSONNE PRIVÉE"]
)

# CAS 1 : Cadastre
if cas == "CAS 1 - CADASTRE":
    ville = st.selectbox("Adresse cadastre", list(CADASTRES.keys()))
    destinataire = CADASTRES[ville]["destinataire"]
    adresse = CADASTRES[ville]["adresse"]

    st.info(f"Destinataire utilisé : {destinataire} - {ville}")

# CAS 2 : Livre Foncier
elif cas == "CAS 2 - LIVRE FONCIER":
    ville = st.selectbox("Adresse Livre Foncier", list(LIVRES_FONCIERS.keys()))
    destinataire = LIVRES_FONCIERS[ville]["destinataire"]
    adresse = LIVRES_FONCIERS[ville]["adresse"]

    st.info(f"Destinataire utilisé : {destinataire} - {ville}")

# CAS 3 : Personne privée
else:
    destinataire = st.text_input("Nom du destinataire privé", value="")
    adresse = st.text_area("Adresse du destinataire privé", value="", height=120)

objet = st.text_input("Objet", value="Transmission de documents")
reference = st.text_input("Référence dossier", value="")

texte = st.text_area(
    "Texte du bordereau",
    value=TEXTES[cas],
    height=120
)

pieces_jointes = st.text_area(
    "Pièces jointes",
    value="- Document\n- Plan\n- Courrier",
    height=100
)

expediteur = st.text_input("Expéditeur", value="Pierre-Olivier RIS")
suivi_par = st.text_input("Suivi par", value="Pierre-Olivier RIS")
signature = st.text_area("Signature", value="Pierre-Olivier RIS\nGéomètre-Expert", height=80)

nom_fichier = st.text_input("Nom du fichier généré", value="bordereau_envoi.docx")

st.divider()

if st.button("Générer le bordereau", type="primary"):
    try:
        doc = DocxTemplate(str(template_path))

        contexte = {
            "date": date.today().strftime("%d/%m/%Y"),
            "cas": cas,
            "ville": ville if cas != "CAS 3 - PERSONNE PRIVÉE" else "",
            "destinataire": destinataire,
            "adresse": adresse,
            "objet": objet,
            "reference": reference,
            "texte": texte,
            "pieces_jointes": pieces_jointes,
            "expediteur": expediteur,
            "suivi_par": suivi_par,
            "signature": signature,
        }

        doc.render(contexte)

        buffer = BytesIO()
        doc.save(buffer)
        buffer.seek(0)

        if not nom_fichier.lower().endswith(".docx"):
            nom_fichier += ".docx"

        st.success("Bordereau généré.")

        st.download_button(
            label="Télécharger le Word généré",
            data=buffer,
            file_name=nom_fichier,
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )

    except Exception as e:
        st.error("Erreur pendant la génération.")
        st.code(str(e))
        st.info("Vérifie que les variables du modèle Word sont bien au format {{variable}}.")
