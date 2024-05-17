from email.message import EmailMessage
import smtplib


class SendEmail:

    def enviar_mail(variable, dato, tiempo, receta, setpoint):
        tipo_alerta = variable
        valor = dato
        tiempot = tiempo

        print("Enviando correo...")
        remitente = "pcplanta@agpglass.com"

        mensaje = f"""
        <html>
        <head>
        <style>
        /* Estilos personalizados para el correo */
        body {{
            font-family: Arial, sans-serif;
            background-color: #f2f2f2;
            padding: 20px;
        }}
        .container {{
            background-color: #fff;
            border-radius: 10px;
            padding: 20px;
        }}
        h1 {{
            color: #333;
        }}
        .alert {{
            color: #ff0000;
            font-weight: bold;
        }}
        </style>
        </head>
        <body>
        <div class="container">
            <h1>Seguimiento Anomalía AGP sglass</h1>
            <p>Se ha detectado la siguiente anomalía:</p>
            <p> Hora: {tiempot} </p>
            <p class="alert">Tipo de anomalia: {tipo_alerta}</p>
            <p>Valor: {valor} </p>
            <p>Temperatura SetPoint: {setpoint} </p>
            <p>Receta: {receta} </p>

            <p>Falso positivo detectado.</p>
            <p>Esto es un correo enviado automaticamente, atentamente equipo de Smart Factory AGPsglass Colombia</p>
        </div>
        </body>
        </html>
        """
        email = EmailMessage()
        email["From"] = remitente
        destinatario = ["dbareno@agpglass.com"]
        # destinatario = ['alertaanomaliasagpglass.com','mvargas@agpglass.com','spachote@agpglass.com',
        #'rmartinez@agpglass.com','mcastiblanco@agpglass.com','jparraga@agpglass.com']
        # email["To"] = destinatario
        # email["To"] = ["alertaanomaliasagpglass.com","jparraga@agpglass.com"]
        email["Subject"] = "Segumiento FP - Anomalias AGP"
        # email.set_content(mensaje)
        email.add_alternative(mensaje, subtype="html")

        smtp = smtplib.SMTP("smtp-mail.outlook.com", port=587)
        smtp.starttls()
        smtp.login(remitente, "AGPglass2021")
        smtp.sendmail(remitente, destinatario, email.as_string())
        smtp.quit()
        print("Email Enviado con exito..")
