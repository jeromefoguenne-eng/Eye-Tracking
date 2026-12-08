import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

DRIVE_DOC_PATH = r"C:\Google Drive\Prépas light\HECh\Projet recherche\SIMACCUEIL - PRojet de recherche.docx"
LOCAL_DOC_PATH = r"C:\Users\TrendingPC\.gemini\antigravity\scratch\Eye-Tracking\docs\SIMACCUEIL_Projet_de_recherche.docx"

COLOR_NAVY = RGBColor(27, 54, 93)
COLOR_TEAL = RGBColor(14, 134, 212)
COLOR_CHARCOAL = RGBColor(44, 62, 80)

def update_methodology():
    print("Loading:", DRIVE_DOC_PATH)
    doc = docx.Document(DRIVE_DOC_PATH)

    # 1. Modifier 2.1 : ajouter le principe "partir de l'opérateur, non du dispositif technique"
    p_22_elem = None
    for p in doc.paragraphs:
        if p.text.startswith("2.2."):
            p_22_elem = p._p
            # Renommer le titre 2.2
            p.runs[0].text = "2.2. Deux Micro-Situations Professionnelles Analysées à partir de l'Activité du Réceptionniste"
            for r in p.runs[1:]:
                r.text = ""
            print("Updated 2.2 heading!")
        elif "Afin d'isoler les composantes clés de l'interaction instrumentée" in p.text:
            p.runs[0].text = (
                "En partant du point de vue de l'opérateur et de ses préoccupations de service (conseiller un client, "
                "résoudre une réclamation sous contrainte) plutôt que d'évaluer a priori l'ergonomie des écrans, "
                "le protocole repose sur deux micro-situations professionnelles standardisées d'une durée de 5 à 7 minutes "
                "chacune, représentatives du quotidien de la réception hôtelière :"
            )
            for r in p.runs[1:]:
                r.text = ""
            print("Updated 2.2 intro paragraph!")

    # Insérer un alinéa en fin de 2.1 (juste avant 2.2) si pas déjà présent
    has_op_stance = any("partir de l'opérateur et de son activité située" in p.text for p in doc.paragraphs)
    if p_22_elem is not None and not has_op_stance:
        p_new = parse_xml(f'<w:p {nsdecls("w")}/>')
        p_22_elem.addprevious(p_new)
        p_obj = docx.text.paragraph.Paragraph(p_new, doc)
        p_obj.paragraph_format.space_after = Pt(6)
        p_obj.paragraph_format.line_spacing = 1.15
        r = p_obj.add_run(
            "Sur le plan épistémologique et ergonomique, la démarche retenue s'attache à partir de l'opérateur et de son "
            "activité située plutôt que du dispositif technique lui-même (Theureau, 2010 ; Flandrin et al., 2022). L'enjeu "
            "n'est pas de postuler a priori que l'interface du PMS ou de la tablette est contraignante, mais d'analyser "
            "l'activité réelle du réceptionniste afin d'identifier à quel moment précis l'outil numérique devient facilitant "
            "ou, au contraire, empêchant dans la conduite de la relation de service et la régulation émotionnelle."
        )
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.color.rgb = COLOR_CHARCOAL
        print("Added operator-centered stance paragraph in 2.1!")

    # 2. Ajouter 2.8. Pistes de Prolongement et d'Approfondissement du Projet juste avant Bibliographie
    bib_elem = None
    for p in doc.paragraphs:
        if p.text.strip().startswith("Bibliographie"):
            bib_elem = p._p
            break

    has_28 = any("2.8. Pistes de Prolongement" in p.text for p in doc.paragraphs)
    if bib_elem is not None and not has_28:
        def ins_before_bib(text="", space_before=Pt(0), space_after=Pt(6), bold=False, size=Pt(10), color=COLOR_CHARCOAL, left_indent=None):
            p_xml = parse_xml(f'<w:p {nsdecls("w")}/>')
            bib_elem.addprevious(p_xml)
            p_obj = docx.text.paragraph.Paragraph(p_xml, doc)
            p_obj.paragraph_format.space_before = space_before
            p_obj.paragraph_format.space_after = space_after
            p_obj.paragraph_format.line_spacing = 1.15
            if left_indent:
                p_obj.paragraph_format.left_indent = left_indent
            if text:
                r = p_obj.add_run(text)
                r.font.name = "Calibri"
                r.font.size = size
                r.font.bold = bold
                r.font.color.rgb = color
            return p_obj

        def ins_bullet(bold_prefix, text):
            p = ins_before_bib(space_before=Pt(2), space_after=Pt(5), left_indent=Inches(0.25))
            rb = p.add_run(f"• {bold_prefix} : ")
            rb.font.name = "Calibri"; rb.font.size = Pt(10); rb.font.bold = True; rb.font.color.rgb = COLOR_NAVY
            rt = p.add_run(text)
            rt.font.name = "Calibri"; rt.font.size = Pt(10); rt.font.color.rgb = COLOR_CHARCOAL
            return p

        ins_before_bib("2.8. Pistes de Prolongement et d'Approfondissement du Projet (Phase Terrain et FRHE)", space_before=Pt(14), space_after=Pt(6), bold=True, size=Pt(12.5), color=COLOR_TEAL)

        ins_before_bib(
            "Au-delà du pilote exploratoire AiàP 2026–2027, les échanges scientifiques et la consolidation de l'état de l'art "
            "ouvrent trois axes prioritaires d'approfondissement pour un déploiement en contexte réel ou dans le cadre d'un "
            "futur projet pluriannuel (FRHE) :"
        )

        ins_bullet(
            "Piste 1 — Maîtrise technique du PMS et pouvoir d'agir face aux plaintes",
            "Documenter et comparer systématiquement le niveau de maîtrise du PMS entre réceptionnistes juniors et experts "
            "(ex. 2 dyades experts versus 4 dyades juniors), en intégrant dans les scénarios de réclamation des actions "
            "logicielles non triviales (telles que la gestion d'une réservation contrainte sur une seule nuit). L'objectif est "
            "de distinguer les difficultés strictement relationnelles des blocages techniques qui privent le junior de son "
            "pouvoir d'agir et dégradent la qualité perçue par le client (Kong & Baum, 2006 ; Bokan et al., 2026)."
        )

        ins_bullet(
            "Piste 2 — Dépassement de la triade attentionnelle : collectif de travail et contraintes contextuelles",
            "Élargir l'observation au-delà du huis clos dyadique pour intégrer la dimension collective et écologique de "
            "l'activité de réception (Flandrin et al., 2022). Cela implique d'autoriser le recours aux collègues et au "
            "back-office durant les situations complexes, de prendre en compte les contraintes contextuelles et sécuritaires "
            "propres à chaque établissement (ex. procédures de sécurité en zone urbaine sensible, Chalupa & Chadt, 2021) et "
            "de coder les interactions périphériques avec l'environnement du hall."
        )

        ins_bullet(
            "Piste 3 — Alloconfrontation collective et débriefing commenté par l'expert",
            "Prolonger l'autoscopie individuelle par des séances d'alloconfrontation en groupe (Mollo & Falzon, 2004 ; "
            "Duvivier & Dangouloff, 2025), réunissant étudiants et praticiens autour des traces vidéo et oculaires d'un "
            "réceptionniste. En intégrant systématiquement le débriefing commenté d'un expert métier, ce dispositif collectif "
            "permettra de faire émerger les savoir-faire partagés, les astuces de contournement logiciel et les critères "
            "tacites de régulation émotionnelle."
        )

        print("Added Section 2.8 (Pistes de Prolongement) before Bibliography!")

    os.makedirs(os.path.dirname(LOCAL_DOC_PATH), exist_ok=True)
    doc.save(LOCAL_DOC_PATH)
    print("✅ Saved locally:", LOCAL_DOC_PATH)

    try:
        shutil.copy2(LOCAL_DOC_PATH, DRIVE_DOC_PATH)
        print("✅ Copied to Google Drive:", DRIVE_DOC_PATH)
    except PermissionError:
        alt = DRIVE_DOC_PATH.replace(".docx", " (Mis a jour).docx")
        shutil.copy2(LOCAL_DOC_PATH, alt)
        print("⚠️ Drive file locked, saved as:", alt)

if __name__ == "__main__":
    update_methodology()
