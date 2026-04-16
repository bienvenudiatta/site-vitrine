from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "ARCHIBUSINESS-Brochure.pdf"
WHATSAPP = ROOT / "assets" / "images" / "WhatsApp Unknown 2026-04-13 at 17.30.18"
IMAGES = ROOT / "assets" / "images"
PAGE_W = 1600
PAGE_H = 900


def load_font(name, size):
    candidates = [
        Path("C:/Windows/Fonts") / name,
        Path("C:/Windows/Fonts/arial.ttf"),
    ]
    for path in candidates:
        if path.exists():
            return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default()


TITLE_FONT = load_font("georgiab.ttf", 86)
H2_FONT = load_font("georgiab.ttf", 48)
H3_FONT = load_font("arialbd.ttf", 28)
BODY_FONT = load_font("arial.ttf", 24)
SMALL_FONT = load_font("arial.ttf", 18)
LABEL_FONT = load_font("arialbd.ttf", 18)


def canvas():
    return Image.new("RGB", (PAGE_W, PAGE_H), "#f7f1e4")


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def place_cover(img_path, target):
    img = Image.open(img_path).convert("RGB")
    img = fit_crop(img, (target[2] - target[0], target[3] - target[1]))
    page = Image.new("RGB", img.size, "white")
    page.paste(img, (0, 0))
    return page


def fit_crop(img, size):
    tw, th = size
    ratio = max(tw / img.width, th / img.height)
    resized = img.resize((int(img.width * ratio), int(img.height * ratio)), Image.Resampling.LANCZOS)
    left = (resized.width - tw) // 2
    top = (resized.height - th) // 2
    return resized.crop((left, top, left + tw, top + th))


def add_image(page, img_path, box, radius=28):
    img = Image.open(img_path).convert("RGB")
    img = fit_crop(img, (box[2] - box[0], box[3] - box[1]))
    mask = Image.new("L", (img.width, img.height), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle((0, 0, img.width, img.height), radius=radius, fill=255)
    page.paste(img, (box[0], box[1]), mask)


def write_multiline(draw, text, xy, font, fill, max_width, line_gap=10):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        test = word if not current else f"{current} {word}"
        if draw.textlength(test, font=font) <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)

    x, y = xy
    bbox = draw.textbbox((0, 0), "Ay", font=font)
    line_h = bbox[3] - bbox[1]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += line_h + line_gap
    return y


def badge(draw, text, box):
    rounded(draw, box, 22, "#ead9a1")
    w = draw.textlength(text, font=LABEL_FONT)
    x = box[0] + ((box[2] - box[0]) - w) / 2
    y = box[1] + 10
    draw.text((x, y), text, font=LABEL_FONT, fill="#6b4a00")


def page_one():
    page = canvas()
    draw = ImageDraw.Draw(page)
    rounded(draw, (36, 36, PAGE_W - 36, PAGE_H - 36), 42, "#fbf7ef")
    add_image(page, WHATSAPP / "WhatsApp Image 2026-04-13 at 17.29.40.jpeg", (860, 72, 1516, 828), 36)
    draw.rectangle((860, 640, 1516, 828), fill=(24, 21, 18, 110))
    badge(draw, "BROCHURE 2026", (90, 98, 310, 150))
    draw.text((92, 190), "ARCHIBUSINESS", font=TITLE_FONT, fill="#16120f")
    draw.text((96, 298), "UN REVE A PARTAGER", font=H3_FONT, fill="#9c7610")
    text = (
        "Architecture, construction et amenagement interieur. "
        "Une approche plus complete pour concevoir, construire et "
        "valoriser vos espaces avec une image forte."
    )
    write_multiline(draw, text, (96, 370), BODY_FONT, "#544b43", 620, 12)
    rounded(draw, (92, 560, 290, 640), 28, "#181512")
    draw.text((128, 588), "Diass, Senegal", font=H3_FONT, fill="#fbf7ef")
    draw.text((92, 690), "Portfolio residentiel", font=SMALL_FONT, fill="#8d826f")
    draw.text((92, 720), "Etudes . Suivi . Finitions", font=SMALL_FONT, fill="#8d826f")
    return page


def service_card(page, box, title, body):
    draw = ImageDraw.Draw(page)
    rounded(draw, box, 24, "#fffaf1", outline="#e6dcc7")
    draw.text((box[0] + 24, box[1] + 26), title, font=H3_FONT, fill="#181512")
    write_multiline(draw, body, (box[0] + 24, box[1] + 78), SMALL_FONT, "#5f554d", box[2] - box[0] - 48, 8)


def page_two():
    page = canvas()
    draw = ImageDraw.Draw(page)
    rounded(draw, (36, 36, PAGE_W - 36, PAGE_H - 36), 42, "#fbf7ef")
    draw.text((90, 92), "Une structure complete pour vos projets", font=H2_FONT, fill="#181512")
    write_multiline(
        draw,
        "ARCHIBUSINESS accompagne les particuliers, les professionnels et les investisseurs avec un seul objectif: creer des lieux utiles, elegants et bien executes.",
        (90, 170),
        BODY_FONT,
        "#5a5048",
        620,
        10,
    )
    add_image(page, WHATSAPP / "WhatsApp Image 2026-04-13 at 17.29.39.jpeg", (900, 84, 1496, 430), 30)
    add_image(page, IMAGES / "page5-img1.jpeg", (900, 458, 1188, 794), 30)
    add_image(page, IMAGES / "page6-img1.jpeg", (1208, 458, 1496, 794), 30)
    service_card(page, (86, 360, 470, 610), "Architecture", "Plans 2D et 3D, etudes, estimation et accompagnement administratif.")
    service_card(page, (490, 360, 874, 610), "Construction", "Coordination des equipes, suivi du chantier et respect des delais.")
    service_card(page, (86, 634, 874, 794), "Amenagement interieur", "Mobilier sur mesure, harmonisation des matieres et optimisation des volumes.")
    return page


def fact_block(page, box, number, title, body):
    draw = ImageDraw.Draw(page)
    rounded(draw, box, 24, "#fffaf1", outline="#e6dcc7")
    draw.text((box[0] + 22, box[1] + 18), number, font=H2_FONT, fill="#bf9118")
    draw.text((box[0] + 22, box[1] + 88), title, font=H3_FONT, fill="#181512")
    write_multiline(draw, body, (box[0] + 22, box[1] + 128), SMALL_FONT, "#5f554d", box[2] - box[0] - 44, 8)


def page_three():
    page = canvas()
    draw = ImageDraw.Draw(page)
    rounded(draw, (36, 36, PAGE_W - 36, PAGE_H - 36), 42, "#fbf7ef")
    draw.text((90, 92), "Des projets qui soignent l'image et l'usage", font=H2_FONT, fill="#181512")
    write_multiline(draw, "Volumes, circulation, matieres, lumiere et finitions: chaque detail participe a la valeur finale du projet.", (92, 162), BODY_FONT, "#5a5048", 650, 10)
    add_image(page, WHATSAPP / "WhatsApp Image 2026-04-13 at 17.29.34.jpeg", (90, 270, 760, 794), 34)
    add_image(page, WHATSAPP / "WhatsApp Image 2026-04-13 at 17.29.38.jpeg", (790, 270, 1130, 520), 30)
    add_image(page, WHATSAPP / "WhatsApp Image 2026-04-13 at 17.29.37.jpeg", (1150, 270, 1490, 520), 30)
    fact_block(page, (790, 548, 1130, 794), "01", "Pilotage clair", "Un seul interlocuteur pour simplifier les decisions et le suivi.")
    fact_block(page, (1150, 548, 1490, 794), "02", "Rendu premium", "Une image finale plus forte pour vos espaces de vie ou de travail.")
    return page


def page_four():
    page = canvas()
    draw = ImageDraw.Draw(page)
    rounded(draw, (36, 36, PAGE_W - 36, PAGE_H - 36), 42, "#fbf7ef")
    add_image(page, WHATSAPP / "WhatsApp Image 2026-04-13 at 17.29.40 (2).jpeg", (86, 84, 820, 816), 36)
    draw.text((880, 118), "Interieurs, facades et experiences", font=H2_FONT, fill="#181512")
    write_multiline(draw, "Nous travaillons a la fois l'ambiance, la fonctionnalite et la coherence visuelle. L'objectif est de faire ressentir la qualite du projet des le premier regard.", (882, 202), BODY_FONT, "#5a5048", 540, 10)
    add_image(page, IMAGES / "page5-img2.jpeg", (880, 386, 1146, 630), 26)
    add_image(page, IMAGES / "page5-img3.jpeg", (1168, 386, 1434, 630), 26)
    fact_block(page, (880, 654, 1434, 816), "03", "Accompagnement de A a Z", "De la premiere idee jusqu'aux dernieres finitions, le projet avance avec plus de clarte et de maitrise.")
    return page


def page_five():
    page = canvas()
    draw = ImageDraw.Draw(page)
    rounded(draw, (36, 36, PAGE_W - 36, PAGE_H - 36), 42, "#fbf7ef")
    draw.text((90, 94), "Ils nous font confiance", font=H2_FONT, fill="#181512")
    write_multiline(draw, "ARCHIBUSINESS collabore avec des partenaires et clients de plusieurs secteurs dans une logique de confiance, de qualite et de serieux.", (92, 164), BODY_FONT, "#5a5048", 620, 10)
    partners = [
        "HAMZA GROUPE",
        "Cabinet d'Architecture Amin-Archi",
        "HMANE GROUPE",
        "COFINA",
        "1COM",
        "C3S",
        "ECOBANK",
        "LABORATOIRE APHA BIO CITOYEN",
    ]
    x, y = 92, 300
    for partner in partners:
        rounded(draw, (x, y, x + 300, y + 78), 20, "#fffaf1", outline="#e6dcc7")
        draw.text((x + 20, y + 24), partner, font=SMALL_FONT, fill="#181512")
        y += 94
        if y > 680:
            y = 300
            x += 332
    add_image(page, WHATSAPP / "WhatsApp Image 2026-04-13 at 17.29.38 (3).jpeg", (1080, 94, 1492, 816), 34)
    return page


def page_six():
    page = canvas()
    draw = ImageDraw.Draw(page)
    rounded(draw, (36, 36, PAGE_W - 36, PAGE_H - 36), 42, "#fbf7ef")
    add_image(page, IMAGES / "page3-img3.jpeg", (86, 84, 690, 816), 36)
    draw.text((760, 120), "Parlons de votre projet", font=H2_FONT, fill="#181512")
    write_multiline(draw, "Vous souhaitez presenter votre besoin, envoyer vos plans ou recevoir un devis ? Nous restons a votre ecoute pour preparer la prochaine etape.", (762, 204), BODY_FONT, "#5a5048", 620, 10)
    rounded(draw, (760, 360, 1420, 640), 32, "#fffaf1", outline="#e6dcc7")
    draw.text((804, 410), "Adresse", font=H3_FONT, fill="#181512")
    draw.text((804, 452), "Diass, route de Toubab Dialaw", font=BODY_FONT, fill="#5a5048")
    draw.text((804, 510), "Telephone", font=H3_FONT, fill="#181512")
    draw.text((804, 552), "77 643 18 42 / 78 479 60 81", font=BODY_FONT, fill="#5a5048")
    draw.text((804, 610), "Email", font=H3_FONT, fill="#181512")
    draw.text((804, 652), "ealddiouf@gmail.com", font=BODY_FONT, fill="#5a5048")
    rounded(draw, (760, 698, 1180, 786), 26, "#181512")
    draw.text((822, 730), "Telecharger la brochure", font=H3_FONT, fill="#fbf7ef")
    draw.text((762, 820), "ARCHIBUSINESS 2026", font=SMALL_FONT, fill="#9c7610")
    return page


def main():
    pages = [page_one(), page_two(), page_three(), page_four(), page_five(), page_six()]
    pages[0].save(OUTPUT, save_all=True, append_images=pages[1:])
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
