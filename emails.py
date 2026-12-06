import smtplib
import email.message
from getpass import getpass


def enviar_email():
    remetente = input("Digite o e-mail remetente: ")
    destinatario = input("Digite o e-mail destinatário: ")
    senha = getpass("Digite a senha de aplicativo do Gmail: ")

    corpo_email = """
    <p>Teste email</p>
    <p>Parágrafo 2</p>
    """

    msg = email.message.Message()
    msg["Subject"] = "Assunto"
    msg["From"] = remetente
    msg["To"] = destinatario
    msg.add_header("Content-Type", "text/html; charset=utf-8")
    msg.set_payload(corpo_email, charset="utf-8")

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as servidor:
            servidor.starttls()
            servidor.login(remetente, senha)
            servidor.send_message(msg)

        print("Email enviado com sucesso!")

    except smtplib.SMTPException as erro:
        print("Não foi possível enviar o email:", erro)


if __name__ == "__main__":
    enviar_email()
