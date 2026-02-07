"""
Generador de PDF para diagnósticos empresariales
Dark Theme COMPLETO - Con fondo negro simulado y Fase de Seguimiento
"""
import json
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfgen import canvas
from io import BytesIO


# ========== PALETA DE COLORES DARK THEME ==========
COLOR_BG_PRINCIPAL = colors.HexColor('#0F0F12')      # Fondo principal
COLOR_CARD = colors.HexColor('#1E1E24')              # Cards/contenedores
COLOR_BORDE = colors.HexColor('#2E2E38')             # Bordes
COLOR_TEXTO_PRINCIPAL = colors.HexColor('#FFFFFF')   # Texto principal
COLOR_TEXTO_SECUNDARIO = colors.HexColor('#B0B0B0')  # Texto secundario
COLOR_ACENTO = colors.HexColor("#F198c0")            # Rosado/fucsia
COLOR_SEPARADOR = colors.HexColor('#2E2E38')         # Líneas separadoras


class FondoNegro(object):
    """Clase para dibujar fondo negro en todas las páginas"""
    def __init__(self):
        pass
    
    def __call__(self, canvas_obj, doc):
        """Dibuja un rectángulo negro que cubre toda la página"""
        canvas_obj.saveState()
        # Fondo negro completo
        canvas_obj.setFillColor(COLOR_BG_PRINCIPAL)
        canvas_obj.rect(0, 0, letter[0], letter[1], fill=True, stroke=False)
        canvas_obj.restoreState()


def generar_pdf_diagnostico(diagnostic_data: dict) -> BytesIO:
    """
    Genera un PDF con diseño dark theme tipo dashboard
    CON FONDO NEGRO EN TODAS LAS PÁGINAS
    """
    buffer = BytesIO()
    
    # Configuración del documento
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36,
    )
    
    # ========== ESTILOS ==========
    styles = getSampleStyleSheet()
    
    # Header principal
    estilo_header = ParagraphStyle(
        'HeaderPrincipal',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=COLOR_TEXTO_PRINCIPAL,
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        leading=34
    )
    
    # Subtítulo header
    estilo_subheader = ParagraphStyle(
        'SubHeaderPrincipal',
        parent=styles['Normal'],
        fontSize=13,
        textColor=COLOR_TEXTO_SECUNDARIO,
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    # Títulos de sección (rosados)
    estilo_titulo_seccion = ParagraphStyle(
        'TituloSeccion',
        parent=styles['Heading2'],
        fontSize=18,
        textColor=COLOR_ACENTO,
        spaceAfter=16,
        spaceBefore=10,
        fontName='Helvetica-Bold',
        leading=22
    )
    
    # Texto principal
    estilo_texto = ParagraphStyle(
        'TextoPrincipal',
        parent=styles['Normal'],
        fontSize=11,
        textColor=COLOR_TEXTO_PRINCIPAL,
        spaceAfter=6,
        alignment=TA_JUSTIFY,
        fontName='Helvetica',
        leading=16
    )
    
    # Texto pequeño
    estilo_texto_small = ParagraphStyle(
        'TextoSmall',
        parent=styles['Normal'],
        fontSize=10,
        textColor=COLOR_TEXTO_SECUNDARIO,
        spaceAfter=4,
        fontName='Helvetica',
        leading=14
    )
    
    # ========== CONTENIDO ==========
    story = []
    
    # ========== 1. HEADER ==========
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("Diagnóstico Empresarial", estilo_header))
    
    nombre_cliente = diagnostic_data.get('nombre', 'Cliente')
    story.append(Paragraph(f"Resultados personalizados para {nombre_cliente}", estilo_subheader))
    
    # Línea separadora
    linea_separador = Table([['']], colWidths=[7*inch])
    linea_separador.setStyle(TableStyle([
        ('LINEABOVE', (0, 0), (-1, 0), 1, COLOR_SEPARADOR),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    story.append(linea_separador)
    story.append(Spacer(1, 0.25*inch))
    
    # ========== 2. INFORMACIÓN DEL EMPRENDEDOR ==========
    story.append(Paragraph("Información del Emprendedor", estilo_titulo_seccion))
    
    info_data = [
        [
            Paragraph(f'<font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">Nombre</font><br/>'
                     f'<font size="11" color="{COLOR_TEXTO_PRINCIPAL.hexval()}">{diagnostic_data.get("nombre", "N/A")}</font>', 
                     estilo_texto),
            Paragraph(f'<font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">Email</font><br/>'
                     f'<font size="11" color="{COLOR_TEXTO_PRINCIPAL.hexval()}">{diagnostic_data.get("correo", "N/A")}</font>', 
                     estilo_texto),
            Paragraph(f'<font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">WhatsApp</font><br/>'
                     f'<font size="11" color="{COLOR_TEXTO_PRINCIPAL.hexval()}">{diagnostic_data.get("whatsapp", "N/A")}</font>', 
                     estilo_texto),
        ]
    ]
    
    tabla_info = Table(info_data, colWidths=[2.1*inch, 2.1*inch, 2.1*inch])
    tabla_info.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COLOR_CARD),
        ('BOX', (0, 0), (-1, -1), 1, COLOR_BORDE),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 14),
        ('RIGHTPADDING', (0, 0), (-1, -1), 14),
        ('TOPPADDING', (0, 0), (-1, -1), 14),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 14),
    ]))
    
    story.append(tabla_info)
    story.append(Spacer(1, 0.3*inch))
    
    # ========== PARSEAR RESULTADO DEL AGENTE ==========
    resultado_agente = diagnostic_data.get('resultado_agente', '{}')
    try:
        if isinstance(resultado_agente, str):
            diagnostico_json = json.loads(resultado_agente)
        else:
            diagnostico_json = resultado_agente
    except:
        diagnostico_json = {}
    
    # ========== 3. RESUMEN EJECUTIVO ==========
    story.append(Paragraph("Resumen Ejecutivo", estilo_titulo_seccion))
    
    resumen = diagnostico_json.get('resumen_ejecutivo', 'No disponible')
    
    tabla_resumen = Table([[Paragraph(resumen, estilo_texto)]], colWidths=[6.5*inch])
    tabla_resumen.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COLOR_CARD),
        ('BOX', (0, 0), (-1, -1), 1, COLOR_BORDE),
        ('LEFTPADDING', (0, 0), (-1, -1), 18),
        ('RIGHTPADDING', (0, 0), (-1, -1), 18),
        ('TOPPADDING', (0, 0), (-1, -1), 18),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 18),
    ]))
    
    story.append(tabla_resumen)
    story.append(Spacer(1, 0.3*inch))
    
    # ========== 4. MAPA DE SALUD EMPRESARIAL ==========
    mapa_salud = diagnostico_json.get('mapa_salud_empresarial', {})
    
    if mapa_salud:
        story.append(Paragraph("Mapa de Salud Empresarial", estilo_titulo_seccion))
        
        areas_config = [
            ('vision', 'Visión'),
            ('finanzas', 'Finanzas'),
            ('operaciones', 'Operaciones'),
            ('marketing', 'Marketing'),
            ('talento', 'Talento Humano'),
            ('indicadores', 'Indicadores'),
            ('mentalidad', 'Mentalidad'),
        ]
        
        cards_fila = []
        for i, (area_key, area_nombre) in enumerate(areas_config):
            if area_key in mapa_salud:
                area_data = mapa_salud[area_key]
                puntuacion = area_data.get('puntuacion', 'N/A')
                estado = area_data.get('estado', 'N/A')
                analisis = area_data.get('analisis', 'N/A')
                
                # Color del estado
                if estado == 'Saludable':
                    color_estado = '#4CAF50'
                elif estado == 'En observación':
                    color_estado = '#FFA726'
                else:
                    color_estado = COLOR_TEXTO_SECUNDARIO.hexval()
                
                # Contenido de la card
                analisis_truncado = analisis[:120] + '...' if len(analisis) > 120 else analisis
                card_content = f'''
                <font size="12" color="{COLOR_TEXTO_PRINCIPAL.hexval()}"><b>{area_nombre}</b></font>
                <br/><br/>
                <font size="24" color="{COLOR_TEXTO_PRINCIPAL.hexval()}"><b>{puntuacion}</b></font>
                <font size="11" color="{COLOR_TEXTO_SECUNDARIO.hexval()}"> /10</font>
                <br/><br/>
                <font size="9" color="{color_estado}"><b>{estado}</b></font>
                <br/><br/>
                <font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">{analisis_truncado}</font>
                '''
                
                card_para = Paragraph(card_content, estilo_texto)
                cards_fila.append(card_para)
                
                # Cada 2 cards, crear una fila
                if len(cards_fila) == 2 or i == len(areas_config) - 1:
                    if len(cards_fila) == 1:
                        cards_fila.append(Paragraph('', estilo_texto))
                    
                    tabla_cards = Table([cards_fila], colWidths=[3.2*inch, 3.2*inch])
                    tabla_cards.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, -1), COLOR_CARD),
                        ('BOX', (0, 0), (-1, -1), 1, COLOR_BORDE),
                        ('LEFTPADDING', (0, 0), (-1, -1), 16),
                        ('RIGHTPADDING', (0, 0), (-1, -1), 16),
                        ('TOPPADDING', (0, 0), (-1, -1), 18),
                        ('BOTTOMPADDING', (0, 0), (-1, -1), 18),
                        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                    ]))
                    
                    story.append(tabla_cards)
                    story.append(Spacer(1, 0.15*inch))
                    cards_fila = []
        
        story.append(Spacer(1, 0.15*inch))
    
    story.append(PageBreak())
    
    # ========== 5. ANÁLISIS DEL AGENTE ==========
    analisis_agente = diagnostico_json.get('analisis_del_agente', {})
    
    if analisis_agente:
        story.append(Paragraph("Análisis del Agente", estilo_titulo_seccion))
        
        patrones = analisis_agente.get('patrones_detectados', [])
        riesgos = analisis_agente.get('riesgos_principales', [])
        oportunidades = analisis_agente.get('oportunidades_inmediatas', [])
        
        analisis_cards = []
        
        # Card 1: Patrones
        if patrones:
            patrones_html = f'<font size="11" color="{COLOR_TEXTO_PRINCIPAL.hexval()}"><b>Patrones Detectados</b></font><br/><br/>'
            for patron in patrones[:3]:
                patrones_html += f'<font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">• {patron}</font><br/>'
            analisis_cards.append(Paragraph(patrones_html, estilo_texto))
        
        # Card 2: Riesgos
        if riesgos:
            riesgos_html = f'<font size="11" color="{COLOR_TEXTO_PRINCIPAL.hexval()}"><b>Riesgos Principales</b></font><br/><br/>'
            for riesgo in riesgos[:3]:
                riesgos_html += f'<font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">■ {riesgo}</font><br/>'
            analisis_cards.append(Paragraph(riesgos_html, estilo_texto))
        
        # Card 3: Oportunidades
        if oportunidades:
            opor_html = f'<font size="11" color="{COLOR_TEXTO_PRINCIPAL.hexval()}"><b>Oportunidades</b></font><br/><br/>'
            for opor in oportunidades[:3]:
                opor_html += f'<font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">■ {opor}</font><br/>'
            analisis_cards.append(Paragraph(opor_html, estilo_texto))
        
        # Crear cards
        if analisis_cards:
            for card in analisis_cards:
                tabla_analisis = Table([[card]], colWidths=[6.5*inch])
                tabla_analisis.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, -1), COLOR_CARD),
                    ('BOX', (0, 0), (-1, -1), 1, COLOR_BORDE),
                    ('LEFTPADDING', (0, 0), (-1, -1), 18),
                    ('RIGHTPADDING', (0, 0), (-1, -1), 18),
                    ('TOPPADDING', (0, 0), (-1, -1), 16),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 16),
                ]))
                story.append(tabla_analisis)
                story.append(Spacer(1, 0.12*inch))
        
        story.append(Spacer(1, 0.2*inch))
    
    # ========== 6. PLAN DE MEJORA ==========
    plan_mejora = diagnostico_json.get('plan_de_mejora', [])
    
    if plan_mejora:
        story.append(Paragraph("Plan de Mejora", estilo_titulo_seccion))
        
        for item in plan_mejora:
            area = item.get('area', 'N/A')
            diagnostico_esp = item.get('diagnostico_especifico', '')
            acciones = item.get('acciones_inmediatas', [])
            plazo = item.get('plazo_revision', '30 días')
            resultado = item.get('resultado_esperado', '')
            
            plan_html = f'''
            <font size="14" color="{COLOR_TEXTO_PRINCIPAL.hexval()}"><b>{area}</b></font>
            <font size="9" color="{COLOR_ACENTO.hexval()}"> • Revisión: {plazo}</font>
            <br/><br/>
            <font size="10" color="{COLOR_TEXTO_SECUNDARIO.hexval()}"><b>Diagnóstico:</b></font><br/>
            <font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">{diagnostico_esp}</font>
            <br/><br/>
            <font size="10" color="{COLOR_TEXTO_SECUNDARIO.hexval()}"><b>Acciones Inmediatas:</b></font><br/>
            '''
            
            for accion in acciones:
                plan_html += f'<font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">■ {accion}</font><br/>'
            
            if resultado:
                plan_html += f'''
                <br/>
                <font size="10" color="{COLOR_TEXTO_SECUNDARIO.hexval()}"><b>Resultado Esperado:</b></font><br/>
                <font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">{resultado}</font>
                '''
            
            tabla_plan = Table([[Paragraph(plan_html, estilo_texto)]], colWidths=[6.5*inch])
            tabla_plan.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, -1), COLOR_CARD),
                ('BOX', (0, 0), (-1, -1), 1, COLOR_BORDE),
                ('LEFTPADDING', (0, 0), (-1, -1), 18),
                ('RIGHTPADDING', (0, 0), (-1, -1), 18),
                ('TOPPADDING', (0, 0), (-1, -1), 18),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 18),
            ]))
            
            story.append(tabla_plan)
            story.append(Spacer(1, 0.15*inch))
    
    story.append(PageBreak())
    
    # ========== 7. FASE DE SEGUIMIENTO (NUEVA SECCIÓN) ==========
    seguimiento = diagnostico_json.get('fase_de_seguimiento', {})
    
    if seguimiento:
        story.append(Paragraph("Fase de Seguimiento", estilo_titulo_seccion))
        
        # Crear tabla de 3 columnas
        proxima = seguimiento.get('proxima_revision', 'Fecha sugerida para seguimiento (30 días)')
        metricas = seguimiento.get('metricas_seguimiento', [])
        alertas = seguimiento.get('alertas_tempranas', [])
        
        # Columna 1: Próxima Revisión
        col1_html = f'<font size="12" color="{COLOR_TEXTO_PRINCIPAL.hexval()}"><b>Próxima Revisión</b></font><br/><br/>'
        col1_html += f'<font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">{proxima}</font>'
        
        # Columna 2: Métricas a Seguir
        col2_html = f'<font size="12" color="{COLOR_TEXTO_PRINCIPAL.hexval()}"><b>Métricas a Seguir</b></font><br/><br/>'
        for metrica in metricas[:5]:
            col2_html += f'<font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">• {metrica}</font><br/>'
        
        # Columna 3: Alertas Tempranas
        col3_html = f'<font size="12" color="{COLOR_TEXTO_PRINCIPAL.hexval()}"><b>Alertas Tempranas</b></font><br/><br/>'
        for alerta in alertas[:5]:
            col3_html += f'<font size="9" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">• {alerta}</font><br/>'
        
        seguimiento_data = [[
            Paragraph(col1_html, estilo_texto),
            Paragraph(col2_html, estilo_texto),
            Paragraph(col3_html, estilo_texto)
        ]]
        
        tabla_seguimiento = Table(seguimiento_data, colWidths=[2.1*inch, 2.1*inch, 2.1*inch])
        tabla_seguimiento.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), COLOR_CARD),
            ('BOX', (0, 0), (-1, -1), 1, COLOR_BORDE),
            ('LEFTPADDING', (0, 0), (-1, -1), 16),
            ('RIGHTPADDING', (0, 0), (-1, -1), 16),
            ('TOPPADDING', (0, 0), (-1, -1), 18),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 18),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        
        story.append(tabla_seguimiento)
        story.append(Spacer(1, 0.3*inch))
    
    # ========== 8. PIE DE PÁGINA ==========
    story.append(Spacer(1, 0.4*inch))
    story.append(linea_separador)
    story.append(Spacer(1, 0.15*inch))
    
    pie_html = f'''
    <font size="8" color="{COLOR_TEXTO_SECUNDARIO.hexval()}">
    Este diagnóstico es confidencial y de uso exclusivo del cliente.<br/>
    Generado por Rizos Felices
    </font>
    '''
    
    estilo_pie = ParagraphStyle(
        'PiePagina',
        parent=styles['Normal'],
        fontSize=8,
        textColor=COLOR_TEXTO_SECUNDARIO,
        alignment=TA_CENTER
    )
    
    story.append(Paragraph(pie_html, estilo_pie))
    
    # ========== CONSTRUIR PDF CON FONDO NEGRO ==========
    doc.build(story, onFirstPage=FondoNegro(), onLaterPages=FondoNegro())
    buffer.seek(0)
    
    return buffer


def crear_nombre_archivo(nombre_cliente: str) -> str:
    """
    Crea un nombre de archivo único para el PDF
    """
    fecha = datetime.now().strftime('%Y%m%d_%H%M%S')
    nombre_limpio = "".join(c for c in nombre_cliente if c.isalnum() or c in (' ', '-', '_')).strip()
    nombre_limpio = nombre_limpio.replace(' ', '_')
    return f"Diagnostico_{nombre_limpio}_{fecha}.pdf"