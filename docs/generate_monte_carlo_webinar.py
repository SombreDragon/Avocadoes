from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


OUT = Path(__file__).with_name("webinaire_monte_carlo_beta_pert.pptx")

NAVY = RGBColor(16, 36, 64)
BLUE = RGBColor(38, 111, 178)
TEAL = RGBColor(18, 158, 154)
ORANGE = RGBColor(242, 148, 45)
GREEN = RGBColor(79, 169, 97)
RED = RGBColor(205, 76, 76)
LIGHT = RGBColor(244, 248, 251)
MID = RGBColor(106, 123, 139)
WHITE = RGBColor(255, 255, 255)
DARK = RGBColor(31, 41, 55)


def rgb(hex_color: str) -> RGBColor:
    value = hex_color.strip("#")
    return RGBColor(int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16))


def blank_slide(prs: Presentation):
    return prs.slides.add_slide(prs.slide_layouts[6])


def fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.color.rgb = color


def add_background(slide, color=WHITE):
    rect = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    fill(rect, color)
    return rect


def add_footer(slide, page: int):
    textbox = slide.shapes.add_textbox(Inches(0.55), Inches(7.05), Inches(12.2), Inches(0.25))
    frame = textbox.text_frame
    frame.margin_left = 0
    p = frame.paragraphs[0]
    p.text = f"Monte Carlo & Beta-PERT pour le planning projet  |  {page:02d}"
    p.font.size = Pt(8)
    p.font.color.rgb = MID
    p.alignment = PP_ALIGN.RIGHT


def add_title(slide, title: str, subtitle: str | None = None, page: int | None = None):
    title_box = slide.shapes.add_textbox(Inches(0.55), Inches(0.38), Inches(11.6), Inches(0.65))
    tf = title_box.text_frame
    tf.margin_left = 0
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = NAVY
    if subtitle:
        sub = slide.shapes.add_textbox(Inches(0.58), Inches(1.03), Inches(11.5), Inches(0.35))
        sf = sub.text_frame
        sf.margin_left = 0
        sp = sf.paragraphs[0]
        sp.text = subtitle
        sp.font.size = Pt(12)
        sp.font.color.rgb = MID
    if page is not None:
        add_footer(slide, page)


def add_chip(slide, text: str, left, top, width, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.42))
    fill(shape, color)
    shape.text_frame.text = text
    shape.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = shape.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = WHITE
    return shape


def add_bullets(slide, items: list[str], left, top, width, height, font_size=17, color=DARK):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.space_after = Pt(7)
    return box


def add_text(slide, text: str, left, top, width, height, size=16, color=DARK, bold=False, align=None):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    if align:
        p.alignment = align
    return box


def add_card(slide, title: str, body: str, left, top, width, height, accent=TEAL):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    fill(card, WHITE)
    card.line.color.rgb = rgb("D7E2EA")
    card.shadow.inherit = False
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, Inches(0.08), height)
    fill(bar, accent)
    add_text(slide, title, left + Inches(0.25), top + Inches(0.18), width - Inches(0.45), Inches(0.3), 14, NAVY, True)
    add_text(slide, body, left + Inches(0.25), top + Inches(0.55), width - Inches(0.45), height - Inches(0.7), 12, DARK)
    return card


def add_table(slide, data, left, top, width, height, header_color=NAVY):
    rows = len(data)
    cols = len(data[0])
    table = slide.shapes.add_table(rows, cols, left, top, width, height).table
    for c in range(cols):
        table.columns[c].width = int(width / cols)
    for r, row in enumerate(data):
        for c, value in enumerate(row):
            cell = table.cell(r, c)
            cell.text = str(value)
            cell.margin_left = Inches(0.06)
            cell.margin_right = Inches(0.06)
            cell.margin_top = Inches(0.03)
            cell.margin_bottom = Inches(0.03)
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(10 if r else 10)
            p.font.bold = r == 0
            p.font.color.rgb = WHITE if r == 0 else DARK
            p.alignment = PP_ALIGN.CENTER if c > 0 else PP_ALIGN.LEFT
            cell.fill.solid()
            cell.fill.fore_color.rgb = header_color if r == 0 else (LIGHT if r % 2 == 1 else WHITE)
    return table


def add_flow(slide, labels: list[str], left, top, width, accent=TEAL):
    step_w = width / len(labels)
    for i, label in enumerate(labels):
        x = left + step_w * i
        color = accent if i % 2 == 0 else BLUE
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, top, step_w - Inches(0.25), Inches(1.05))
        fill(shape, color)
        shape.text_frame.text = label
        shape.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = shape.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = WHITE
        if i < len(labels) - 1:
            arrow = slide.shapes.add_shape(
                MSO_SHAPE.RIGHT_ARROW,
                x + step_w - Inches(0.36),
                top + Inches(0.34),
                Inches(0.3),
                Inches(0.32),
            )
            fill(arrow, ORANGE)


def add_histogram(slide, left, top, width, height):
    bins = ["54", "57", "60", "63", "66", "69", "72", "75", "78"]
    values = [4, 11, 24, 35, 39, 28, 15, 7, 3]
    max_v = max(values)
    axis_y = top + height - Inches(0.35)
    slide.shapes.add_connector(1, left, axis_y, left + width, axis_y).line.color.rgb = MID
    bar_gap = Inches(0.06)
    bar_w = (width - bar_gap * (len(values) - 1)) / len(values)
    for i, value in enumerate(values):
        bar_h = (height - Inches(0.75)) * value / max_v
        x = left + i * (bar_w + bar_gap)
        y = axis_y - bar_h
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, bar_w, bar_h)
        fill(bar, TEAL if i < 5 else BLUE)
        add_text(slide, bins[i], x - Inches(0.01), axis_y + Inches(0.05), bar_w + Inches(0.02), Inches(0.18), 8, MID, align=PP_ALIGN.CENTER)

    marker_specs = [
        ("P50", 0.50, GREEN),
        ("P80", 0.72, ORANGE),
        ("P90", 0.82, RED),
    ]
    for label, pos, color in marker_specs:
        x = left + width * pos
        line = slide.shapes.add_connector(1, x, top + Inches(0.15), x, axis_y)
        line.line.color.rgb = color
        line.line.width = Pt(2)
        add_chip(slide, label, x - Inches(0.28), top - Inches(0.05), Inches(0.56), color)


def add_horizontal_bars(slide, data, left, top, width, bar_height=0.32):
    max_value = max(value for _, value, _ in data)
    for i, (label, value, color) in enumerate(data):
        y = top + Inches(i * 0.66)
        add_text(slide, label, left, y - Inches(0.02), Inches(2.4), Inches(0.25), 11, DARK)
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left + Inches(2.45), y, width - Inches(3.1), Inches(bar_height))
        fill(bg, rgb("E5EDF3"))
        fg = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            left + Inches(2.45),
            y,
            (width - Inches(3.1)) * value / max_value,
            Inches(bar_height),
        )
        fill(fg, color)
        add_text(slide, f"{value}%", left + width - Inches(0.55), y - Inches(0.01), Inches(0.45), Inches(0.25), 10, NAVY, True)


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # 1
    slide = blank_slide(prs)
    add_background(slide, NAVY)
    add_chip(slide, "Webinaire - 15 minutes", Inches(0.75), Inches(0.75), Inches(2.35), TEAL)
    add_text(
        slide,
        "Simuler un planning projet\navec Monte Carlo & Beta-PERT",
        Inches(0.75),
        Inches(1.55),
        Inches(8.9),
        Inches(1.6),
        34,
        WHITE,
        True,
    )
    add_text(
        slide,
        "Transformer trois hypothèses par activité en une date de fin probabilisée",
        Inches(0.78),
        Inches(3.15),
        Inches(8.3),
        Inches(0.5),
        17,
        rgb("D7E2EA"),
    )
    add_card(
        slide,
        "Message clé",
        "Un planning ne donne pas seulement une date : il donne une courbe de confiance pour décider.",
        Inches(0.78),
        Inches(4.45),
        Inches(6.8),
        Inches(1.05),
        ORANGE,
    )
    add_text(slide, "Votre société / Projet exemple", Inches(0.8), Inches(6.72), Inches(4.2), Inches(0.3), 10, rgb("D7E2EA"))

    # 2
    slide = blank_slide(prs)
    add_background(slide, WHITE)
    add_title(slide, "Objectif de la session", "En 15 minutes : comprendre, lire et utiliser le résultat d'une simulation planning.", 2)
    add_flow(
        slide,
        [
            "1. Pourquoi\nprobabiliser ?",
            "2. Trois\nhypothèses",
            "3. Beta-PERT\n& tirages",
            "4. Résultats\nP50 / P80",
            "5. Décisions\nprojet",
        ],
        Inches(0.8),
        Inches(1.85),
        Inches(11.75),
    )
    add_bullets(
        slide,
        [
            "Sortir du faux confort d'une date unique.",
            "Montrer comment les hypothèses optimiste / probable / pessimiste deviennent une distribution.",
            "Relier les percentiles aux engagements client, aux marges et aux actions de mitigation.",
        ],
        Inches(1.15),
        Inches(3.55),
        Inches(10.9),
        Inches(2.1),
        18,
    )

    # 3
    slide = blank_slide(prs)
    add_background(slide, LIGHT)
    add_title(slide, "Le problème : la date unique masque le risque", "Un planning déterministe répond à « quand ? », pas à « avec quel niveau de confiance ? »", 3)
    add_card(
        slide,
        "Planning classique",
        "Une durée par activité, un chemin critique, une date de fin.\n\nUtile pour coordonner, insuffisant pour décider sous incertitude.",
        Inches(0.85),
        Inches(1.75),
        Inches(3.65),
        Inches(2.6),
        BLUE,
    )
    add_card(
        slide,
        "Incertitude réelle",
        "Aléas techniques, délais fournisseurs, ressources partagées, rework, interfaces.\n\nChaque activité a une plage de durées plausibles.",
        Inches(4.85),
        Inches(1.75),
        Inches(3.65),
        Inches(2.6),
        ORANGE,
    )
    add_card(
        slide,
        "Réponse Monte Carlo",
        "On simule des milliers de plannings plausibles.\n\nLa sortie devient une probabilité de tenir une date, pas une prédiction isolée.",
        Inches(8.85),
        Inches(1.75),
        Inches(3.65),
        Inches(2.6),
        TEAL,
    )
    add_text(
        slide,
        "Question de pilotage : « Quelle date pouvons-nous annoncer avec 80 % de confiance ? »",
        Inches(1.0),
        Inches(5.3),
        Inches(11.4),
        Inches(0.55),
        21,
        NAVY,
        True,
        PP_ALIGN.CENTER,
    )

    # 4
    slide = blank_slide(prs)
    add_background(slide, WHITE)
    add_title(slide, "Les trois hypothèses par activité", "On demande des bornes réalistes, pas des certitudes.", 4)
    data = [
        ["Hypothèse", "Question à poser", "Exemple"],
        ["Optimiste (O)", "Si tout se passe bien, sans être miraculeux ?", "8 jours"],
        ["Plus probable (M)", "Durée la plus vraisemblable ?", "12 jours"],
        ["Pessimiste (P)", "Si les aléas raisonnables se matérialisent ?", "22 jours"],
    ]
    add_table(slide, data, Inches(0.9), Inches(1.65), Inches(7.4), Inches(2.15))
    add_card(
        slide,
        "Bonne pratique d'atelier",
        "Faire estimer par les responsables d'activités, challenger les bornes, documenter les hypothèses et distinguer incertitude de risque identifié.",
        Inches(8.75),
        Inches(1.65),
        Inches(3.65),
        Inches(2.15),
        TEAL,
    )
    add_bullets(
        slide,
        [
            "O, M et P alimentent une loi de durée pour chaque activité.",
            "Les dépendances du planning restent celles du réseau projet.",
            "La qualité du résultat dépend surtout de la qualité des hypothèses.",
        ],
        Inches(1.1),
        Inches(4.35),
        Inches(11.0),
        Inches(1.6),
        17,
    )

    # 5
    slide = blank_slide(prs)
    add_background(slide, LIGHT)
    add_title(slide, "Beta-PERT : une façon souple de convertir O / M / P", "La loi privilégie la valeur probable tout en respectant les bornes.", 5)
    add_card(
        slide,
        "Moyenne PERT",
        "E = (O + 4M + P) / 6\n\nExemple : (8 + 4x12 + 22) / 6 = 13 jours",
        Inches(0.95),
        Inches(1.65),
        Inches(3.7),
        Inches(2.25),
        BLUE,
    )
    add_card(
        slide,
        "Dispersion",
        "Plus P - O est large, plus la simulation explore des scénarios éloignés.\n\nL'écart-type PERT classique ≈ (P - O) / 6",
        Inches(4.85),
        Inches(1.65),
        Inches(3.7),
        Inches(2.25),
        ORANGE,
    )
    add_card(
        slide,
        "Pourquoi Beta-PERT ?",
        "Elle évite de supposer que toutes les durées entre O et P sont aussi probables, contrairement à une loi uniforme.",
        Inches(8.75),
        Inches(1.65),
        Inches(3.7),
        Inches(2.25),
        TEAL,
    )
    add_text(
        slide,
        "À dire simplement : « Je donne trois points, le modèle tire des durées plausibles autour du plus probable. »",
        Inches(1.05),
        Inches(5.1),
        Inches(11.2),
        Inches(0.55),
        20,
        NAVY,
        True,
        PP_ALIGN.CENTER,
    )

    # 6
    slide = blank_slide(prs)
    add_background(slide, WHITE)
    add_title(slide, "Monte Carlo appliqué au planning", "Le moteur de simulation répète le calcul du planning des milliers de fois.", 6)
    add_flow(
        slide,
        [
            "Hypothèses\nO / M / P",
            "Tirage\ndes durées",
            "Calcul du\nréseau",
            "Date de fin\nsimulée",
            "Distribution\n& percentiles",
        ],
        Inches(0.8),
        Inches(1.65),
        Inches(11.75),
    )
    add_bullets(
        slide,
        [
            "Chaque itération représente un futur possible du projet.",
            "Après 5 000 à 50 000 itérations, la courbe se stabilise généralement pour un planning métier.",
            "On peut aussi suivre la criticité des activités : fréquence d'apparition sur le chemin critique.",
        ],
        Inches(1.1),
        Inches(3.55),
        Inches(10.9),
        Inches(1.8),
        17,
    )

    # 7
    slide = blank_slide(prs)
    add_background(slide, LIGHT)
    add_title(slide, "Exemple simplifié : cinq activités", "Les chiffres ci-dessous sont fictifs et servent de support pédagogique.", 7)
    data = [
        ["Activité", "Dépendance", "O", "M", "P"],
        ["A - Cadrage", "-", "4", "6", "10"],
        ["B - Design détaillé", "A", "8", "12", "22"],
        ["C - Approvisionnement", "A", "10", "18", "35"],
        ["D - Intégration", "B, C", "7", "10", "18"],
        ["E - Tests & recette", "D", "6", "9", "16"],
    ]
    add_table(slide, data, Inches(0.85), Inches(1.55), Inches(7.25), Inches(3.15))
    add_card(
        slide,
        "Réseau logique",
        "A déclenche B et C.\nD attend B et C.\nE termine le projet.\n\nLe chemin critique peut changer d'une simulation à l'autre.",
        Inches(8.55),
        Inches(1.65),
        Inches(3.75),
        Inches(2.95),
        ORANGE,
    )
    add_text(
        slide,
        "Le modèle complet peut contenir des centaines d'activités : le principe reste le même.",
        Inches(1.0),
        Inches(5.35),
        Inches(11.2),
        Inches(0.45),
        17,
        NAVY,
        True,
        PP_ALIGN.CENTER,
    )

    # 8
    slide = blank_slide(prs)
    add_background(slide, WHITE)
    add_title(slide, "Sortie type : distribution de la date de fin", "On lit des percentiles, pas seulement une moyenne.", 8)
    add_histogram(slide, Inches(0.95), Inches(2.0), Inches(7.4), Inches(3.5))
    add_card(
        slide,
        "Lecture exemple",
        "P50 = 64 jours\nUne chance sur deux de finir avant.\n\nP80 = 69 jours\nDate recommandée si l'engagement doit être robuste.\n\nP90 = 72 jours\nTrès prudent, utile pour jalons contractuels sensibles.",
        Inches(8.75),
        Inches(1.55),
        Inches(3.65),
        Inches(3.95),
        TEAL,
    )
    add_text(
        slide,
        "La question devient : « quel niveau de confiance voulons-nous porter ? »",
        Inches(0.95),
        Inches(5.95),
        Inches(11.45),
        Inches(0.45),
        18,
        NAVY,
        True,
        PP_ALIGN.CENTER,
    )

    # 9
    slide = blank_slide(prs)
    add_background(slide, LIGHT)
    add_title(slide, "Identifier les contributeurs de risque planning", "La simulation aide aussi à prioriser l'action, pas seulement à donner une date.", 9)
    add_horizontal_bars(
        slide,
        [
            ("Approvisionnement", 58, ORANGE),
            ("Design détaillé", 52, BLUE),
            ("Intégration", 41, TEAL),
            ("Tests & recette", 29, GREEN),
            ("Cadrage", 12, MID),
        ],
        Inches(0.95),
        Inches(1.75),
        Inches(6.8),
    )
    add_card(
        slide,
        "Indice de criticité",
        "Pourcentage d'itérations où l'activité appartient au chemin critique.\n\nPlus l'indice est élevé, plus réduire son incertitude peut déplacer la date de fin.",
        Inches(8.1),
        Inches(1.65),
        Inches(4.1),
        Inches(2.3),
        BLUE,
    )
    add_card(
        slide,
        "Décision possible",
        "Accélérer une commande longue, sécuriser un fournisseur, réserver des ressources clés, clarifier une interface technique.",
        Inches(8.1),
        Inches(4.2),
        Inches(4.1),
        Inches(1.45),
        ORANGE,
    )

    # 10
    slide = blank_slide(prs)
    add_background(slide, WHITE)
    add_title(slide, "Transformer les résultats en décisions", "Un résultat probabiliste doit déboucher sur un arbitrage clair.", 10)
    add_card(
        slide,
        "Engagement",
        "Choisir P70, P80 ou P90 selon l'exposition client, contractuelle et financière.",
        Inches(0.85),
        Inches(1.65),
        Inches(3.6),
        Inches(1.55),
        BLUE,
    )
    add_card(
        slide,
        "Marge planning",
        "Comparer la date cible à la courbe pour quantifier la réserve nécessaire.",
        Inches(4.85),
        Inches(1.65),
        Inches(3.6),
        Inches(1.55),
        TEAL,
    )
    add_card(
        slide,
        "Mitigation",
        "Agir sur les activités qui combinent forte incertitude et criticité élevée.",
        Inches(8.85),
        Inches(1.65),
        Inches(3.6),
        Inches(1.55),
        ORANGE,
    )
    add_card(
        slide,
        "Communication",
        "Présenter une plage et un niveau de confiance : « livraison P80 au 18 octobre ».",
        Inches(0.85),
        Inches(3.75),
        Inches(3.6),
        Inches(1.55),
        GREEN,
    )
    add_card(
        slide,
        "Rebaseline",
        "Mettre à jour les hypothèses quand de nouveaux faits remplacent les estimations.",
        Inches(4.85),
        Inches(3.75),
        Inches(3.6),
        Inches(1.55),
        BLUE,
    )
    add_card(
        slide,
        "Gouvernance",
        "Créer un rituel : hypothèses, simulation, décisions, suivi des actions.",
        Inches(8.85),
        Inches(3.75),
        Inches(3.6),
        Inches(1.55),
        TEAL,
    )

    # 11
    slide = blank_slide(prs)
    add_background(slide, LIGHT)
    add_title(slide, "Pièges fréquents et garde-fous", "La technique est simple; la discipline d'entrée des données fait la différence.", 11)
    add_table(
        slide,
        [
            ["Piège", "Conséquence", "Garde-fou"],
            ["Bornes trop optimistes", "Sous-estimation du P80", "Revue contradictoire des hypothèses"],
            ["Risques corrélés ignorés", "Courbe trop étroite", "Regrouper ou corréler les aléas communs"],
            ["Planning incomplet", "Résultat rassurant mais faux", "Vérifier interfaces, attentes, jalons externes"],
            ["Surinterprétation", "Fausse précision", "Arrondir, expliquer les hypothèses, montrer la sensibilité"],
        ],
        Inches(0.75),
        Inches(1.5),
        Inches(11.85),
        Inches(3.2),
    )
    add_text(
        slide,
        "Règle de communication : être précis sur le raisonnement, humble sur la prédiction.",
        Inches(1.0),
        Inches(5.45),
        Inches(11.2),
        Inches(0.45),
        18,
        NAVY,
        True,
        PP_ALIGN.CENTER,
    )

    # 12
    slide = blank_slide(prs)
    add_background(slide, NAVY)
    add_text(slide, "À retenir", Inches(0.8), Inches(0.75), Inches(4.0), Inches(0.55), 30, WHITE, True)
    add_bullets(
        slide,
        [
            "Trois hypothèses par activité suffisent pour démarrer une analyse robuste.",
            "Beta-PERT transforme ces hypothèses en durées plausibles.",
            "Monte Carlo transforme un planning en courbe de confiance.",
            "Les percentiles guident les engagements et les marges.",
            "La valeur vient surtout des décisions prises après la simulation.",
        ],
        Inches(1.0),
        Inches(1.65),
        Inches(8.5),
        Inches(3.15),
        19,
        WHITE,
    )
    add_card(
        slide,
        "Question finale à poser",
        "Quelle décision allons-nous changer grâce à cette simulation ?",
        Inches(1.0),
        Inches(5.3),
        Inches(6.6),
        Inches(0.95),
        ORANGE,
    )
    add_text(slide, "Questions / réponses", Inches(8.65), Inches(5.4), Inches(3.4), Inches(0.55), 24, rgb("D7E2EA"), True, PP_ALIGN.CENTER)

    prs.save(OUT)


if __name__ == "__main__":
    build_deck()
    print(f"Generated {OUT}")
