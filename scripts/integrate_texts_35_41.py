import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from docx.opc.constants import RELATIONSHIP_TYPE

DRIVE_DOC_PATH = r"C:\Google Drive\Prépas light\HECh\Projet recherche\SIMACCUEIL - PRojet de recherche.docx"
LOCAL_DOC_PATH = r"C:\Users\TrendingPC\.gemini\antigravity\scratch\Eye-Tracking\docs\SIMACCUEIL_Projet_de_recherche.docx"

HEX_NAVY = "1B365D"
HEX_TEAL = "0E86D4"
HEX_LIGHT_BG = "F4F6F9"
HEX_BORDER = "D1D5DB"
HEX_ALT_ROW = "F9FAFC"

COLOR_NAVY = RGBColor(27, 54, 93)
COLOR_TEAL = RGBColor(14, 134, 212)
COLOR_CHARCOAL = RGBColor(44, 62, 80)
COLOR_MUTED = RGBColor(100, 110, 120)
COLOR_BLUE = RGBColor(17, 85, 204)

NEW_TEXTS = [
    {
        "id": "35",
        "label": "Texte 35",
        "pilier": "Pilier 6 : Méthodologie des Traces, Eye-Tracking & Autoconfrontation",
        "auteurs": "Duvivier, V., & Dangouloff, N.",
        "annee": "2025",
        "titre": "Décrire et analyser les gestes professionnels d'enseignement : une proposition de méthodologie mixte, outillée technologiquement par le suivi oculaire",
        "revue": "Revue des sciences de l'éducation, 51(1)",
        "doi": "https://doi.org/10.7202/1125530ar",
        "ref_apa": "Duvivier, V., & Dangouloff, N. (2025). Décrire et analyser les gestes professionnels d'enseignement : une proposition de méthodologie mixte, outillée technologiquement par le suivi oculaire. Revue des sciences de l'éducation, 51(1). https://doi.org/10.7202/1125530ar",
        "resume": (
            "Dans cet article méthodologique francophone, Duvivier et Dangouloff proposent un protocole mixte articulant "
            "l'oculométrie mobile (lunettes de suivi oculaire), l'enregistrement vidéo situé et des entretiens de débriefing "
            "pour décrire et analyser les gestes professionnels en situation complexe. Les auteures montrent comment les traces "
            "oculaires, loin de suffire à elles seules, prennent tout leur sens lorsqu'elles servent de support matériel à une "
            "remise en situation réflexive. Cette méthodologie des traces permet de rendre observables des micro-décisions "
            "attentionnelles, des savoir-faire incorporés et des régulations en action qui échappent aux observations externes classiques."
        ),
        "contribution": (
            "Cet article fournit à SIMACCUEIL un modèle méthodologique francophone récent validant exactement le couplage "
            "entre oculométrie mobile et méthodologie des traces vidéo. Il conforte la structure du débriefing post-simulation "
            "en montrant comment faire émerger les savoir-faire implicites du réceptionniste à partir de ses traces oculaires. "
            "Il soutient également l'intégration d'un débriefing de l'expert pour contraster les prises d'indices des juniors "
            "et des professionnels chevronnés face aux outils de gestion (PMS) et aux clients."
        ),
    },
    {
        "id": "36",
        "label": "Texte 36",
        "pilier": "Pilier 6 : Méthodologie des Traces, Eye-Tracking & Autoconfrontation",
        "auteurs": "Mollo, V., & Falzon, P.",
        "annee": "2004",
        "titre": "Auto- and allo-confrontation as tools for reflective activities",
        "revue": "Applied Ergonomics, 35(6), 531–540",
        "doi": "https://doi.org/10.1016/j.apergo.2004.06.003",
        "ref_apa": "Mollo, V., & Falzon, P. (2004). Auto- and allo-confrontation as tools for reflective activities. Applied Ergonomics, 35(6), 531–540. https://doi.org/10.1016/j.apergo.2004.06.003",
        "resume": (
            "Article fondateur en ergonomie cognitive et constructive, Mollo et Falzon formalisent les principes méthodologiques "
            "de l'autoconfrontation (confrontation d'un opérateur à sa propre trace d'activité vidéo) et de l'alloconfrontation "
            "(confrontation individuelle ou collective d'un opérateur aux traces d'activité d'un pair). Les auteurs démontrent "
            "que le travail collectif d'analyse vidéo en groupe fait émerger les savoir-faire tacites, les compromis opératoires "
            "et les critères de qualité du métier, transformant l'observation instrumentée en véritable outil de développement "
            "des compétences et de transmission professionnelle."
        ),
        "contribution": (
            "Cette référence répond directement aux recommandations issues de l'échange avec Pierre Flandrin sur la méthodologie "
            "des traces en gestion du travail. Elle légitime l'élargissement de SIMACCUEIL au-delà de l'autoscopie individuelle : "
            "en mobilisant l'alloconfrontation en groupe (étudiants et professionnels observant collectivement l'activité d'un "
            "réceptionniste filmé avec ses traces oculaires) et le débriefing commenté par un expert, le dispositif permet "
            "de co-construire des repères de métier sur l'usage du PMS et la gestion de la relation client."
        ),
    },
    {
        "id": "37",
        "label": "Texte 37",
        "pilier": "Pilier 6 : Méthodologie des Traces, Eye-Tracking & Autoconfrontation",
        "auteurs": "Theureau, J.",
        "annee": "2010",
        "titre": "Les entretiens d'autoconfrontation et de remise en situation par les traces matérielles et le programme de recherche « cours d'action »",
        "revue": "Revue d'anthropologie des connaissances, 4(2), 287–322",
        "doi": "https://www.cairn.info/revue-anthropologie-des-connaissances-2010-2-page-287.htm",
        "ref_apa": "Theureau, J. (2010). Les entretiens d'autoconfrontation et de remise en situation par les traces matérielles et le programme de recherche « cours d'action ». Revue d'anthropologie des connaissances, 4(2), 287–322.",
        "resume": (
            "Dans ce texte méthodologique de référence, Jacques Theureau précise les conditions épistémologiques et pratiques "
            "des entretiens d'autoconfrontation fondés sur les traces matérielles de l'activité (enregistrements vidéo, traces "
            "informatiques). L'auteur insiste sur la nécessité de partir systématiquement du point de vue de l'acteur en situation "
            "— ses préoccupations, ses attentes et son couplage dynamique avec l'environnement — plutôt que d'évaluer sa "
            "conformité à un dispositif technique prescrit, afin d'accéder à la logique réelle de son activité."
        ),
        "contribution": (
            "Cet article consolide le principe directeur souligné par Pierre Flandrin : partir de l'opérateur et de son activité "
            "réelle, et non de l'ergonomie théorique du dispositif technique. Dans SIMACCUEIL, les traces vidéo et oculométriques "
            "des lunettes Neon servent de traces matérielles pour comprendre à quel moment précis le PMS ou la tablette devient "
            "un outil facilitant ou un obstacle empêchant l'action du réceptionniste face au client, sans projeter a priori "
            "d'hypothèses purement technicistes."
        ),
    },
    {
        "id": "38",
        "label": "Texte 38",
        "pilier": "Pilier 8 : Ergonomie de l'Activité & Digitalisation de l'Accueil Hôtelier",
        "auteurs": "Flandrin, P., Wuidar, S., Hellemans, C., & van de Leemput, C.",
        "annee": "2022",
        "titre": "Analyser l'activité à la réception pour réinterroger les choix d'organisation du travail et de conception d'un agent conversationnel. Le cas d'un hôtel indépendant « smart »",
        "revue": "HAL Archives Ouvertes (Projet Cap-SMART)",
        "doi": "https://hal.science/hal-03914705",
        "ref_apa": "Flandrin, P., Wuidar, S., Hellemans, C., & van de Leemput, C. (2022). Analyser l'activité à la réception pour réinterroger les choix d'organisation du travail et de conception d'un agent conversationnel. Le cas d'un hôtel indépendant « smart ». HAL. https://hal.science/hal-03914705",
        "resume": (
            "Adossée au projet Cap-SMART, cette étude ergonomique analyse l'activité réelle d'une équipe de réception lors de "
            "l'implantation d'un agent conversationnel dans un hôtel indépendant. Les auteurs démontrent que l'activité du "
            "réceptionniste ne se limite pas au face-à-face au comptoir, mais s'inscrit dans un continuum entre front-office, "
            "back-office et coordination intense entre collègues. L'analyse révèle comment les outils numériques transforment "
            "la charge de travail et peuvent générer des situations empêchées lorsque la conception technique ignore les "
            "régulations collectives et les contraintes contextuelles du terrain."
        ),
        "contribution": (
            "Cet article prolonge directement Flandrin et al. (2021) et inscrit SIMACCUEIL dans une ergonomie écologique du "
            "comptoir hôtelier. Il rappelle que l'analyse ne doit pas s'enfermer dans la seule triade attentionnelle "
            "(réceptionniste–client–écran), mais intégrer le contexte organisationnel global : le rôle des collègues dans le "
            "traitement des demandes, la maîtrise technique des outils pour agir, ainsi que les contraintes environnementales "
            "et sécuritaires propres à l'établissement observé."
        ),
    },
    {
        "id": "39",
        "label": "Texte 39",
        "pilier": "Pilier 7 : Compétences Commerciales & Upselling en Réception Hôtelière",
        "auteurs": "Kong, H. J., & Baum, T. G.",
        "annee": "2006",
        "titre": "Skills and work in the hospitality sector: the case of hotel front office employees in China",
        "revue": "International Journal of Contemporary Hospitality Management, 18(6), 509–518",
        "doi": "https://doi.org/10.1108/09596110610681548",
        "ref_apa": "Kong, H. J., & Baum, T. G. (2006). Skills and work in the hospitality sector: the case of hotel front office employees in China. International Journal of Contemporary Hospitality Management, 18(6), 509–518. https://doi.org/10.1108/09596110610681548",
        "resume": (
            "Étude empirique de référence sur le métier de réceptionniste en hôtellerie 4 et 5 étoiles, Kong et Baum cartographient "
            "l'ensemble des compétences attendues au front-office. Les auteurs soulignent l'articulation indispensable entre "
            "les compétences relationnelles (communication orale, écoute, posture d'accueil), le travail d'équipe inter-services "
            "et la maîtrise technique des systèmes informatiques de réservation et de gestion. L'article met en lumière les "
            "écarts entre la formation initiale et les exigences opérationnelles complexes du comptoir."
        ),
        "contribution": (
            "Ce texte apporte à SIMACCUEIL le socle général sur le rôle du réceptionniste demandé pour consolider l'état de l'art. "
            "Il permet de contextualiser l'articulation critique entre savoir-faire technique sur PMS et savoir-être relationnel : "
            "un junior manquant de maîtrise sur les fonctionnalités avancées du logiciel voit son pouvoir d'agir limité face à "
            "une réclamation, ce qui compromet directement la qualité perçue de son accueil et son aisance relationnelle."
        ),
    },
    {
        "id": "40",
        "label": "Texte 40",
        "pilier": "Pilier 7 : Compétences Commerciales & Upselling en Réception Hôtelière",
        "auteurs": "Bokan, M., Pranić, L., & Vuković, M.",
        "annee": "2026",
        "titre": "Bridging the Soft Skills Gap: Do Tourists and Hospitality Managers See Eye to Eye?",
        "revue": "European Journal of Tourism Research, 42",
        "doi": "https://doi.org/10.54055/ejtr.v42i.4294",
        "ref_apa": "Bokan, M., Pranić, L., & Vuković, M. (2026). Bridging the Soft Skills Gap: Do Tourists and Hospitality Managers See Eye to Eye? European Journal of Tourism Research, 42. https://doi.org/10.54055/ejtr.v42i.4294",
        "resume": (
            "Cette recherche récente compare les attentes des voyageurs et celles des managers hôteliers concernant les "
            "compétences douces (soft skills) du personnel de première ligne. Les résultats révèlent un décalage significatif : "
            "alors que les managers privilégient la rigueur procédurale interne et l'efficacité opérationnelle, les clients "
            "évaluent prioritairement l'empathie authentique, l'écoute active, la flexibilité et la capacité du réceptionniste "
            "à résoudre les problèmes avec autonomie sans se retrancher derrière des règles rigides."
        ),
        "contribution": (
            "Bokan et al. éclairent directement la tension au cœur de SIMACCUEIL entre maîtrise technique/procédurale et "
            "compétences relationnelles perçues par le client. Lors de l'analyse dyadique d'une plainte ou d'un upselling, "
            "cette référence aide à interpréter comment un blocage technique sur le PMS (par exemple une méconnaissance d'une "
            "procédure de modification de séjour) est vécu par le client comme un déficit d'écoute ou d'empathie, soulignant "
            "l'importance de former conjointement aux hard et soft skills."
        ),
    },
    {
        "id": "41",
        "label": "Texte 41",
        "pilier": "Pilier 7 : Compétences Commerciales & Upselling en Réception Hôtelière",
        "auteurs": "Chalupa, S., & Chadt, K.",
        "annee": "2021",
        "titre": "The Perception of Soft Skills and Their Training at Hotel Front – Office in Connection to CoVid-19 Pandemics",
        "revue": "TEM Journal, 10(2), 511–520",
        "doi": "https://doi.org/10.18421/TEM102-05",
        "ref_apa": "Chalupa, S., & Chadt, K. (2021). The Perception of Soft Skills and Their Training at Hotel Front – Office in Connection to CoVid-19 Pandemics. TEM Journal, 10(2), 511–520. https://doi.org/10.18421/TEM102-05",
        "resume": (
            "Chalupa et Chadt analysent l'évolution des compétences comportementales (soft skills) et des besoins de formation "
            "au front-office hôtelier sous l'effet de contraintes contextuelles fortes (crise sanitaire, protocoles de sécurité, "
            "tensions clients). L'étude met en évidence le rôle central de la résilience émotionnelle, de l'adaptabilité, de la "
            "gestion des conflits et de la communication rassurante lorsque les procédures de sécurité imposent des contraintes "
            "supplémentaires à la relation d'accueil."
        ),
        "contribution": (
            "Cet article enrichit le cadre des soft skills en front-office en intégrant le poids du contexte environnemental "
            "et sécuritaire sur l'interaction, un point souligné lors de l'entretien avec Pierre Flandrin (ex. enjeux de "
            "sécurité dans des hôtels urbains sensibles). Il légitime la prise en compte des facteurs contextuels dans "
            "l'interprétation des comportements visuels et des stratégies de régulation émotionnelle des réceptionnistes "
            "lors de situations tendues ou imprévues."
        ),
    },
]

def style_cell(cell, bg_color=None, top_pad=80, bot_pad=80, left_pad=120, right_pad=120, border_bottom=None, border_left=None):
    tcPr = cell._tc.get_or_add_tcPr()
    if bg_color:
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg_color}"/>')
        tcPr.append(shd)
    mar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top_pad}" w:type="dxa"/><w:bottom w:w="{bot_pad}" w:type="dxa"/><w:left w:w="{left_pad}" w:type="dxa"/><w:right w:w="{right_pad}" w:type="dxa"/></w:tcMar>')
    tcPr.append(mar)
    if border_bottom:
        borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:bottom w:val="single" w:sz="{border_bottom.get("sz", 4)}" w:space="0" w:color="{border_bottom.get("color", "D1D5DB")}"/></w:tcBorders>')
        tcPr.append(borders)
    if border_left:
        borders = parse_xml(f'<w:tcBorders {nsdecls("w")}><w:left w:val="single" w:sz="{border_left.get("sz", 24)}" w:space="0" w:color="{border_left.get("color", "1B365D")}"/><w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/></w:tcBorders>')
        tcPr.append(borders)

def add_hyperlink(paragraph, text, url, color_rgb=COLOR_BLUE, underline=True, bold=False):
    part = paragraph.part
    r_id = part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    hyperlink = parse_xml(f'<w:hyperlink xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" r:id="{r_id}"/>')
    new_run = parse_xml(f'<w:r {nsdecls("w")}><w:rPr/></w:r>')
    r_text = parse_xml(f'<w:t {nsdecls("w")}>{text}</w:t>')
    new_run.append(r_text)
    r_obj = docx.text.run.Run(new_run, paragraph)
    r_obj.font.name = "Calibri"
    r_obj.font.color.rgb = color_rgb
    r_obj.font.underline = underline
    r_obj.font.bold = bold
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)

def create_fiche_box(doc, item):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = tbl.rows[0].cells[0]
    c.width = Inches(6.5)
    style_cell(c, bg_color=HEX_LIGHT_BG, top_pad=140, bot_pad=140, left_pad=180, right_pad=180, border_left={"sz": 24, "color": HEX_NAVY})
    
    p_t = c.paragraphs[0]
    p_t.paragraph_format.space_before = Pt(4)
    p_t.paragraph_format.space_after = Pt(8)
    r_t = p_t.add_run(f"{item['label']} — {item['titre']}")
    r_t.font.name = "Calibri"
    r_t.font.size = Pt(11)
    r_t.font.bold = True
    r_t.font.color.rgb = COLOR_NAVY

    p_m1 = c.add_paragraph()
    p_m1.paragraph_format.space_after = Pt(2)
    r_m1_l = p_m1.add_run("• Référence officielle (APA 7e) : ")
    r_m1_l.font.name = "Calibri"
    r_m1_l.font.size = Pt(8.5)
    r_m1_l.font.bold = True
    r_m1_l.font.color.rgb = COLOR_CHARCOAL
    r_m1_v = p_m1.add_run(item["ref_apa"])
    r_m1_v.font.name = "Calibri"
    r_m1_v.font.size = Pt(8.5)
    r_m1_v.font.color.rgb = COLOR_MUTED

    p_m2 = c.add_paragraph()
    p_m2.paragraph_format.space_after = Pt(8)
    r_m2_l = p_m2.add_run("• 🔗 Lien d'accès éditeur / dépôt : ")
    r_m2_l.font.name = "Calibri"
    r_m2_l.font.size = Pt(8.5)
    r_m2_l.font.bold = True
    r_m2_l.font.color.rgb = COLOR_CHARCOAL
    add_hyperlink(p_m2, item["doi"], item["doi"], color_rgb=COLOR_TEAL, bold=False)

    p_r_t = c.add_paragraph()
    p_r_t.paragraph_format.space_after = Pt(2)
    r_rt = p_r_t.add_run("📖 Résumé de l'article (~100 mots)")
    r_rt.font.name = "Calibri"
    r_rt.font.size = Pt(9.5)
    r_rt.font.bold = True
    r_rt.font.color.rgb = COLOR_NAVY

    p_r = c.add_paragraph()
    p_r.paragraph_format.space_after = Pt(8)
    p_r.paragraph_format.line_spacing = 1.15
    r_r = p_r.add_run(item["resume"])
    r_r.font.name = "Calibri"
    r_r.font.size = Pt(9)
    r_r.font.color.rgb = COLOR_CHARCOAL

    p_c_t = c.add_paragraph()
    p_c_t.paragraph_format.space_after = Pt(2)
    r_ct = p_c_t.add_run("🎯 Contribution méthodologique au projet SIMACCUEIL (~100 mots)")
    r_ct.font.name = "Calibri"
    r_ct.font.size = Pt(9.5)
    r_ct.font.bold = True
    r_ct.font.color.rgb = COLOR_TEAL

    p_c = c.add_paragraph()
    p_c.paragraph_format.space_after = Pt(4)
    p_c.paragraph_format.line_spacing = 1.15
    r_c = p_c.add_run(item["contribution"])
    r_c.font.name = "Calibri"
    r_c.font.size = Pt(9)
    r_c.font.color.rgb = COLOR_CHARCOAL

    return tbl

def integrate():
    print("Loading:", DRIVE_DOC_PATH)
    doc = docx.Document(DRIVE_DOC_PATH)
    body = doc.element.body

    # 1. Mettre à jour les compteurs (31 -> 38, 01 à 34 -> 01 à 41)
    for p in doc.paragraphs[:20]:
        if "31 articles scientifiques" in p.text:
            for r in p.runs:
                if "31" in r.text:
                    r.text = r.text.replace("31", "38")
        elif "31 Références Retenues" in p.text:
            p.runs[0].text = "Tableau Synthétique des 38 Références Retenues (numérotées 01 à 41)"
            for r in p.runs[1:]:
                r.text = ""
        elif "Fiches Analytiques Détaillées" in p.text:
            p.runs[0].text = "1.2. Fiches Analytiques Détaillées (38 Références retenues, numérotées 01 à 41)"
            for r in p.runs[1:]:
                r.text = ""

    # 2. Ajouter les lignes 35-41 dans Table 0
    t0 = doc.tables[0]
    for item in NEW_TEXTS:
        if any(item["label"] in row.cells[0].text for row in t0.rows):
            continue
        row = t0.add_row()
        bg = HEX_ALT_ROW if len(t0.rows) % 2 == 1 else "FFFFFF"
        
        c0 = row.cells[0]
        c0.width = Inches(1.0)
        style_cell(c0, bg_color=bg, top_pad=70, bot_pad=70, left_pad=90, right_pad=90, border_bottom={"sz": 4, "color": HEX_BORDER})
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_hyperlink(p0, item["label"], item["doi"], color_rgb=COLOR_BLUE, bold=True)
        
        c1 = row.cells[1]
        c1.width = Inches(1.8)
        style_cell(c1, bg_color=bg, top_pad=70, bot_pad=70, left_pad=90, right_pad=90, border_bottom={"sz": 4, "color": HEX_BORDER})
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(f"{item['auteurs']} ({item['annee']})")
        r1.font.name = "Calibri"
        r1.font.size = Pt(9)
        r1.font.bold = True
        r1.font.color.rgb = COLOR_CHARCOAL
        
        c2 = row.cells[2]
        c2.width = Inches(3.7)
        style_cell(c2, bg_color=bg, top_pad=70, bot_pad=70, left_pad=90, right_pad=90, border_bottom={"sz": 4, "color": HEX_BORDER})
        p2 = c2.paragraphs[0]
        r2_t = p2.add_run(f"« {item['titre']} »\n")
        r2_t.font.name = "Calibri"
        r2_t.font.size = Pt(8.5)
        r2_t.font.bold = True
        r2_t.font.color.rgb = COLOR_NAVY
        add_hyperlink(p2, f"🌐 Lien Éditeur / Dépôt ({item['revue'][:32]}...)", item["doi"], color_rgb=COLOR_TEAL, bold=False)

    # 3. Insérer les Fiches Analytiques 35 à 41 juste après la Fiche 34
    tbl_34_elem = None
    for child in body:
        if child.tag.endswith('tbl'):
            t_str = ''.join([t.text for t in child.xpath('.//w:t')[:10]])
            if "Texte 34" in t_str:
                tbl_34_elem = child
                break

    if tbl_34_elem is not None:
        anchor = tbl_34_elem
        temp_doc = docx.Document()
        for item in NEW_TEXTS:
            already = any(item["label"] in ''.join([t.text for t in c.xpath('.//w:t')[:5]]) for c in body if c.tag.endswith('tbl'))
            if already:
                continue
            p_space = parse_xml(f'<w:p {nsdecls("w")}><w:pPr><w:spacing w:after="240"/></w:pPr></w:p>')
            anchor.addnext(p_space)
            box = create_fiche_box(temp_doc, item)
            p_space.addnext(box._tbl)
            anchor = box._tbl
        print("Inserted Fiches 35 to 41 after Texte 34!")

    # 4. Mettre à jour la Synthèse Problématisée (1.3)
    for p in doc.paragraphs:
        if "Au terme de cette revue de la littérature structurée autour de 31 travaux" in p.text:
            p.runs[0].text = p.runs[0].text.replace("31 travaux", "38 travaux")
        elif "Deuxièmement, sur le plan cognitif et pédagogique" in p.text:
            p.runs[0].text = (
                "Deuxièmement, sur le plan cognitif, collectif et pédagogique, les travaux sur l'expertise visuelle (Goodwin, 1994 ; "
                "Gegenfurtner et al., 2011 ; Wolff et al., 2016), le rôle et les soft skills au front-office (Kong & Baum, 2006 ; "
                "Chalupa & Chadt, 2021 ; Bokan et al., 2026) et l'ergonomie de la réception (Flandrin et al., 2022) montrent que "
                "l'activité du réceptionniste s'ancre dans un contexte organisationnel large (coopération avec les collègues, maîtrise "
                "technique du PMS conditionnant le pouvoir d'agir face aux plaintes, contraintes sécuritaires). Pour faire émerger "
                "ces savoir-faire implicites, la méthodologie des traces matérielles, l'autoconfrontation et l'alloconfrontation "
                "collective (Theureau, 2010, 2015 ; Mollo & Falzon, 2004 ; Duvivier & Dangouloff, 2025 ; Perrenoud, 2001) offrent "
                "un cadre rigoureux partant du point de vue de l'opérateur plutôt que du seul dispositif technique."
            )

    # 5. Ajouter les 7 nouvelles références dans la Bibliographie par ordre alphabétique
    bib_heading = None
    for p in doc.paragraphs:
        if p.text.strip().startswith("Bibliographie"):
            bib_heading = p._p
            break

    if bib_heading is not None:
        bib_items = []
        curr = bib_heading.getnext()
        while curr is not None:
            if curr.tag.endswith('p'):
                txt = ''.join([t.text for t in curr.xpath('.//w:t')]).strip()
                if txt:
                    bib_items.append((txt, curr))
            curr = curr.getnext()

        existing_texts = [b[0] for b in bib_items]

        for item in NEW_TEXTS:
            prefix = item["auteurs"].split(",")[0].strip()
            if any(prefix in et and item["annee"] in et for et in existing_texts):
                continue
            
            p_new = parse_xml(f'<w:p {nsdecls("w")}/>')
            p_obj = docx.text.paragraph.Paragraph(p_new, doc)
            p_obj.paragraph_format.space_after = Pt(4)
            p_obj.paragraph_format.line_spacing = 1.15
            p_obj.paragraph_format.left_indent = Inches(0.25)
            p_obj.paragraph_format.first_line_indent = Inches(-0.25)
            
            apa_no_url = item["ref_apa"].replace(item["doi"], "").strip()
            r = p_obj.add_run(apa_no_url + " ")
            r.font.name = "Calibri"
            r.font.size = Pt(9.5)
            r.font.color.rgb = COLOR_CHARCOAL
            add_hyperlink(p_obj, item["doi"], item["doi"], color_rgb=COLOR_TEAL, bold=False)

            inserted = False
            for b_txt, b_elem in bib_items:
                if item["ref_apa"].lower() < b_txt.lower():
                    b_elem.addprevious(p_new)
                    bib_items.append((item["ref_apa"], p_new))
                    bib_items.sort(key=lambda x: x[0].lower())
                    inserted = True
                    break
            if not inserted:
                bib_items[-1][1].addnext(p_new)
                bib_items.append((item["ref_apa"], p_new))

        print("Updated Bibliography in strict alphabetical order!")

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
    integrate()
