import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from PyPDF2 import PdfReader, PdfWriter

OUTPUT_DIR = "pdf_clients"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generer_pdf_client(nom_client, email_client, id_commande, fichier_original="Guide_Yuzu_Premium.pdf"):
    """
    Génère un PDF Premium personnalisé et protégé pour chaque client.
    """

    # Nom du PDF final
    fichier_final = os.path.join(OUTPUT_DIR, f"Guide_Yuzu_{id_commande}.pdf")

    # Créer un watermark personnalisé
    watermark_temp = "watermark_temp.pdf"
    c = canvas.Canvas(watermark_temp, pagesize=A4)
    c.setFont("Helvetica-Bold", 18)
    c.setFillColorRGB(1, 0, 0, alpha=0.2)
    c.drawString(80, 500, f"Copie personnelle - {nom_client} ({email_client})")
    c.drawString(80, 480, f"Commande ID: {id_commande}")
    c.drawString(80, 460, "Version protégée - GameHackers © 2025")
    c.save()

    # Charger le PDF original et appliquer le watermark
    lecteur = PdfReader(fichier_original)
    watermark = PdfReader(watermark_temp)
    writer = PdfWriter()

    for page in lecteur.pages:
        page.merge_page(watermark.pages[0])
        writer.add_page(page)

    # Activer la protection du PDF
    writer.encrypt(user_password="", owner_password="GameHackersSecure2025")

    # Sauvegarder le fichier final
    with open(fichier_final, "wb") as f:
        writer.write(f)

    # Supprimer le watermark temporaire
    os.remove(watermark_temp)

    return fichier_final
