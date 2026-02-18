import smtplib
from email.message import EmailMessage
import os
import csv

# ============================================================
# CONFIG
# ============================================================
SMTP_SERVER   = "smtp.gmail.com"   # Office365.com
SMTP_PORT     = 587
EMAIL_FROM    = "test@gmail.com"
EMAIL_PASSWORD = "---"
PDF_PATH      = r"C:/Users/Desktop/test.pdf"

# Poner los destinatarios directamente acá...
RECIPIENTS = [
    {
        "to":      "test@gmail.com",
        "empresa": "Sinergy Agency",
        "puesto":  "Desarrollador Python",
    },{
        "to":      "test1@hotmail.com",
        "empresa": "Pescaderia El Dorado",
        "puesto":  "Atención al Cliente",
    }
]

# ...o cargarlos desde un CSV con columnas: to, empresa, puesto
# RECIPIENTS = load_from_csv("postulaciones.csv")

# ===
# HELPERS
# ===
def load_from_csv(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def build_message(recipient: dict) -> EmailMessage:
    msg = EmailMessage()
    msg["From"]    = EMAIL_FROM
    msg["To"]      = recipient["to"]
    msg["Subject"] = f"POSTULACIÓN – {recipient['puesto']}"

    # Versión texto plano (fallback para clientes que no soporten HTML)
    msg.set_content(
        f"Estimado equipo de {recipient['empresa']},\n\n"
        f"Me dirijo a ustedes para postularme al puesto de {recipient['puesto']}. "
        f"Adjunto mi CV para su consideración.\n\n"
        f"Quedo a disposición para cualquier consulta.\n\n"
        f"Saludos,\nNameHERE"
    )

    # Versión HTML
    msg.add_alternative(f"""
    <html>
    <body style="font-family: Arial, sans-serif; color: #222; max-width: 600px; margin: auto; padding: 20px;">

        <p>Estimado equipo de <strong>{recipient['empresa']}</strong>,</p>

        <p>
            Me dirijo a ustedes para postularme al puesto de <strong>{recipient['puesto']}</strong>, o en su defecto, a cualquier vacante que pueda estar disponible y pueda aportarles valor un perfil como el mío.
            Soy de CITY, tengo 26 años y disponibilidad inmediata. Cuento con carnet de conducir y experiencia en Atención al Cliente, ventas, negociación y manejo de caja. Por otro lado tengo conocimientos en Django y en menor medida ReactJs.
            Adjunto mi CV para su consideración.
        </p>

        <p>Quedo a disposición para cualquier consulta.</p>

        <br>
        <p style="margin: 0;">Saludos,</p>
        <p style="margin: 0;"><strong>nameHERE</strong></p>
        <p style="margin: 0; color: #555; font-size: 13px;">santiagocordeiro10@gmail.com</p>

        <hr style="margin-top: 20px; border: none; border-top: 1px solid #ddd;">
        <p style="font-size: 11px; color: #aaa;">
            Este correo y sus adjuntos son de carácter confidencial y están dirigidos exclusivamente al destinatario.
        </p>

    </body>
    </html>
    """, subtype="html")

    with open(PDF_PATH, "rb") as f:
        pdf_data = f.read()
    msg.add_attachment(
        pdf_data,
        maintype="application",
        subtype="pdf",
        filename=os.path.basename(PDF_PATH),
    )
    return msg

def send_all():
    if not os.path.exists(PDF_PATH):
        print(f"❌ No se encontró el PDF en: {PDF_PATH}")
        return

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
        smtp.ehlo()
        smtp.starttls()
        smtp.login(EMAIL_FROM, EMAIL_PASSWORD)

        for r in RECIPIENTS:
            try:
                msg = build_message(r)
                smtp.send_message(msg)
                print(f"✅ Enviado a {r['empresa']} ({r['to']})")
            except Exception as e:
                print(f"❌ Error con {r['to']}: {e}")

if __name__ == "__main__":
    send_all()
