import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from openai import OpenAI
import datetime

def generate_recipe():
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

    prompt = (
        "Wygeneruj kompletny przepis na ciasto lub deser. "
        "Przepis musi zawierać:\n"
        "1. Nazwę deseru\n"
        "2. Listę składników\n"
        "3. Instrukcję przygotowania krok po kroku\n"
        "4. Szczegółowe wartości kaloryczne i odżywcze\n"
        "Odpowiedź powinna być w języku polskim, sformatowana w czytelny sposób."
    )

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Jesteś doświadczonym cukiernikiem i dietetykiem."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=1500
    )

    return response.choices[0].message.content

def send_email(content):
    sender_email = os.environ.get("EMAIL_SENDER")
    sender_password = os.environ.get("EMAIL_PASSWORD")
    receiver_email = "kijano@poczta.fm"

    if not sender_email or not sender_password:
        print("Brak danych logowania do emaila (EMAIL_SENDER, EMAIL_PASSWORD).")
        return

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = f"Przepis na dziś! - {datetime.date.today().strftime('%Y-%m-%d')}"

    msg.attach(MIMEText(content, 'plain', 'utf-8'))

    try:
        # Domyślnie używamy serwera SMTP Gmail, ale to można dostosować
        smtp_server = os.environ.get("SMTP_SERVER", "smtp.gmail.com")
        smtp_port = int(os.environ.get("SMTP_PORT", 587))

        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, receiver_email, text)
        server.quit()
        print("Email został wysłany pomyślnie.")
    except Exception as e:
        print(f"Błąd podczas wysyłania emaila: {e}")

def main():
    if not os.environ.get("OPENAI_API_KEY"):
        print("Brak klucza OPENAI_API_KEY w zmiennych środowiskowych.")
        return

    print("Generowanie przepisu...")
    recipe = generate_recipe()

    print("Wysyłanie emaila...")
    send_email(recipe)

if __name__ == "__main__":
    main()
