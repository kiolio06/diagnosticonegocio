"""
Servicio de envío de correos electrónicos usando Gmail
"""
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from typing import Optional
from io import BytesIO


class EmailService:
    """Servicio para enviar correos electrónicos vía Gmail"""
    
    def __init__(self):
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.email_sender = "info@rizosfelices.co"
        # La contraseña debe estar en variable de entorno
        self.email_password = os.getenv("GMAIL_APP_PASSWORD")
        
        if not self.email_password:
            raise ValueError("GMAIL_APP_PASSWORD no está configurada en las variables de entorno")
    
    def enviar_diagnostico(
        self,
        destinatario: str,
        nombre_cliente: str,
        pdf_buffer: BytesIO,
        nombre_archivo: str
    ) -> bool:
        """
        Envía el diagnóstico por correo electrónico
        
        Args:
            destinatario: Email del destinatario
            nombre_cliente: Nombre del cliente
            pdf_buffer: Buffer con el PDF del diagnóstico
            nombre_archivo: Nombre del archivo PDF
        
        Returns:
            True si se envió correctamente, False en caso contrario
        """
        try:
            # Crear mensaje
            mensaje = MIMEMultipart()
            mensaje['From'] = f"Rizos Felices <{self.email_sender}>"
            mensaje['To'] = destinatario
            mensaje['Subject'] = f"Tu Diagnóstico Empresarial - {nombre_cliente}"
            
            # Cuerpo del correo en HTML
            cuerpo_html = self._crear_cuerpo_email(nombre_cliente)
            mensaje.attach(MIMEText(cuerpo_html, 'html'))
            
            # Adjuntar PDF
            pdf_buffer.seek(0)
            adjunto = MIMEApplication(pdf_buffer.read(), _subtype="pdf")
            adjunto.add_header('Content-Disposition', 'attachment', filename=nombre_archivo)
            mensaje.attach(adjunto)
            
            # Enviar correo
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_sender, self.email_password)
                server.send_message(mensaje)
            
            print(f"✅ Correo enviado exitosamente a {destinatario}")
            return True
            
        except Exception as e:
            print(f"❌ Error al enviar correo: {str(e)}")
            return False
    
    def _crear_cuerpo_email(self, nombre_cliente: str) -> str:
        """
        Crea el cuerpo HTML del correo electrónico
        """
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                }}
                .header {{
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 30px;
                    text-align: center;
                    border-radius: 10px 10px 0 0;
                }}
                .content {{
                    background-color: #f9f9f9;
                    padding: 30px;
                    border-radius: 0 0 10px 10px;
                }}
                .highlight {{
                    background-color: #fff;
                    padding: 15px;
                    border-left: 4px solid #667eea;
                    margin: 20px 0;
                    border-radius: 5px;
                }}
                .footer {{
                    text-align: center;
                    margin-top: 30px;
                    padding-top: 20px;
                    border-top: 1px solid #ddd;
                    color: #777;
                    font-size: 12px;
                }}
                .button {{
                    display: inline-block;
                    padding: 12px 30px;
                    background-color: #667eea;
                    color: white;
                    text-decoration: none;
                    border-radius: 5px;
                    margin-top: 20px;
                }}
                ul {{
                    padding-left: 20px;
                }}
                li {{
                    margin-bottom: 10px;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🎉 Tu Diagnóstico Empresarial está Listo</h1>
            </div>
            
            <div class="content">
                <p>Hola <strong>{nombre_cliente}</strong>,</p>
                
                <p>¡Gracias por confiar en nosotros para analizar tu negocio! 🚀</p>
                
                <div class="highlight">
                    <p>Hemos completado el análisis detallado de tu empresa y te compartimos el diagnóstico completo en el archivo PDF adjunto.</p>
                </div>
                
                <h3>📊 ¿Qué encontrarás en tu diagnóstico?</h3>
                <ul>
                    <li><strong>Resumen Ejecutivo:</strong> Una visión general de la situación actual de tu empresa</li>
                    <li><strong>Puntuación por Áreas:</strong> Evaluación detallada de 7 dimensiones clave</li>
                    <li><strong>Áreas Fuertes:</strong> Tus principales fortalezas empresariales</li>
                    <li><strong>Áreas de Mejora:</strong> Oportunidades de crecimiento identificadas</li>
                    <li><strong>Recomendaciones Prioritarias:</strong> Acciones concretas para mejorar</li>
                    <li><strong>Plan de Acción Inmediato:</strong> Pasos específicos con plazos definidos</li>
                </ul>
                
                <div class="highlight">
                    <p><strong>💡 Próximos pasos:</strong></p>
                    <ol>
                        <li>Revisa el diagnóstico adjunto con detenimiento</li>
                        <li>Identifica las acciones más urgentes para tu negocio</li>
                        <li>Si tienes dudas o necesitas asesoría, contáctanos</li>
                    </ol>
                </div>
                
                <p>Estamos aquí para acompañarte en el crecimiento de tu empresa. No dudes en contactarnos si necesitas aclarar algún punto del diagnóstico o requieres apoyo en la implementación de las recomendaciones.</p>
                
                <p style="margin-top: 30px;">
                    <strong>Saludos cordiales,</strong><br>
                    Equipo Rizos Felices 💜
                </p>
                
                <div class="footer">
                    <p>
                        <strong>Rizos Felices</strong><br>
                        📧 info@rizosfelices.co<br>
                        Este correo contiene información confidencial para uso exclusivo del destinatario.
                    </p>
                </div>
            </div>
        </body>
        </html>
        """
        return html


# Instancia global del servicio
email_service = EmailService()