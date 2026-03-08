from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import yagmail
import os

# === SETTINGS ===
template_path = "certificate_template.png"   # Canva template
font_path = "/Library/Fonts/QwitcherGrypen-Bold.ttf"               # use the same font as in Canva
font_size = 160                               # fixed font size
text_y_position = 600                        # adjust until name aligns with <<Name>>

# Load participants
df = pd.read_csv("participants.csv")

# Setup email (for Gmail use App Password if 2FA is enabled)
yag = yagmail.SMTP("ccjntuhceh@gmail.com", os.getenv("APP_PASSWORD"))

for _, row in df.iterrows():
    name = row["Name"]
    email = row["Email"]

    # Open certificate template
    img = Image.open(template_path).convert("RGB")
    draw = ImageDraw.Draw(img)

    # Certificate size
    W, H = img.size

    # Load font
    font = ImageFont.truetype(font_path, font_size)

    # Get text width for centering
    bbox = draw.textbbox((0, 0), name, font=font)
    text_width = bbox[2] - bbox[0]

    # Draw name centered
    draw.text(((W - text_width) / 2, text_y_position), name, fill="black", font=font)

    # Save as PDF
    cert_filename = f"Certificate_{name.replace(' ', '_')}.pdf"
    img.save(cert_filename, "PDF", resolution=300.0)

    # Send via email
    subject = "Certificate of Participation - Meme Wars | ERAYA 2026"
    body = f"""
    Dear {name},

    Thank you for participating in Meme Wars at ERAYA 2026!
    Your creativity and humor made this event truly unforgettable.

    Please find your certificate of participation attached.

    Best regards,
    Coding Club - ERAYA 2026 Team
    """
    yag.send(email, subject, body, attachments=cert_filename)
    print(f"✅ Sent to {name} at {email}")
