"""
Entregable 2: mismo formato IEEE que el Entregable 1.
Reproduce todo el contenido del E1 y agrega:
  - IV. Implementacion con POO
  - V.  Implementacion en Google Colab
  - VI. Resultados y Validacion
Renumera las secciones antiguas IV→VII y V→VIII.
"""
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate,
                                 Paragraph, Spacer, Table, TableStyle,
                                 HRFlowable, FrameBreak, NextPageTemplate,
                                 KeepTogether)
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY

PAGE_W, PAGE_H = letter  # 612 x 792
LM = 49; RM = 49; TM = 54; BM = 54
COL_GAP = 28
USABLE_W = PAGE_W - LM - RM        # 514
COL_W = (USABLE_W - COL_GAP) / 2  # 243
HEADER_H = 155
BODY_H   = PAGE_H - TM - BM
BODY_H_P1 = BODY_H - HEADER_H - 6
OUT = r'd:\laboratoria IA\chatboot\docs\Entregable_2_SIRACTU.pdf'

TR='Times-Roman'; TRB='Times-Bold'; TRI='Times-Italic'; TRBI='Times-BoldItalic'
DARK=HexColor('#1A1A1A'); GRIS=HexColor('#BBBBBB'); ROWBG=HexColor('#F5F5F5')

def S(n,**k): return ParagraphStyle(n,**k)

TITLE = S('Ti', fontName=TRB,  fontSize=18, leading=22, alignment=TA_CENTER, spaceAfter=3)
AUTH  = S('Au', fontName=TR,   fontSize=11, leading=14, alignment=TA_CENTER, spaceAfter=1)
INST  = S('In', fontName=TRI,  fontSize=10, leading=13, alignment=TA_CENTER, spaceAfter=1)
ABS   = S('Ab', fontName=TRBI, fontSize=9,  leading=12, alignment=TA_JUSTIFY, spaceAfter=4)
KWL   = S('Kl', fontName=TRB,  fontSize=9,  leading=12, spaceAfter=1)
KW    = S('Kw', fontName=TRI,  fontSize=9,  leading=12, spaceAfter=5)
SEC   = S('Se', fontName=TRB,  fontSize=10, leading=13, alignment=TA_CENTER,
          spaceBefore=8, spaceAfter=3)
SSEC  = S('Ss', fontName=TRBI, fontSize=10, leading=13, spaceBefore=5, spaceAfter=2)
BODY  = S('Bo', fontName=TR,   fontSize=10, leading=13, alignment=TA_JUSTIFY, spaceAfter=4)
BULL  = S('Bu', fontName=TR,   fontSize=10, leading=13, leftIndent=10,
          spaceAfter=2, alignment=TA_JUSTIFY)
CAPT  = S('Ca', fontName=TRB,  fontSize=9,  leading=12, alignment=TA_CENTER,
          spaceBefore=2, spaceAfter=3)
REF   = S('Re', fontName=TR,   fontSize=9,  leading=12, leftIndent=14,
          firstLineIndent=-14, alignment=TA_JUSTIFY, spaceAfter=2)
NOTE  = S('No', fontName=TRI,  fontSize=8,  leading=11, spaceAfter=3)

def sp(h=3):  return Spacer(1,h)
def hr():     return HRFlowable(width='100%',thickness=0.5,color=GRIS,spaceBefore=3,spaceAfter=3)
def sec(n,t): return Paragraph(f'{n}. {t.upper()}', SEC)
def ssec(t,s):return Paragraph(f'{t}. <i>{s}</i>', SSEC)
def body(t):  return Paragraph(t, BODY)
def bull(t):  return Paragraph(f'&#8226;&#160;{t}', BULL)
def capt(t):  return Paragraph(t, CAPT)
def ref(t):   return Paragraph(t, REF)

def P(t, sty=None, fnt=TR, sz=8, color=black, align=TA_LEFT):
    st = sty or S('_', fontName=fnt, fontSize=sz, leading=sz+2,
                  textColor=color, alignment=align,
                  topPadding=0, bottomPadding=0)
    return Paragraph(t, st)

def tbl(data, widths, hdr_color=DARK):
    t = Table(data, colWidths=widths)
    t.setStyle(TableStyle([
        ('BACKGROUND',    (0,0),(-1,0), hdr_color),
        ('TEXTCOLOR',     (0,0),(-1,0), white),
        ('FONTNAME',      (0,0),(-1,0), TRB),
        ('FONTNAME',      (0,1),(-1,-1), TR),
        ('FONTSIZE',      (0,0),(-1,-1), 8),
        ('LEADING',       (0,0),(-1,-1), 11),
        ('GRID',          (0,0),(-1,-1), 0.3, HexColor('#888')),
        ('TOPPADDING',    (0,0),(-1,-1), 3),
        ('BOTTOMPADDING', (0,0),(-1,-1), 3),
        ('LEFTPADDING',   (0,0),(-1,-1), 4),
        ('RIGHTPADDING',  (0,0),(-1,-1), 4),
        ('VALIGN',        (0,0),(-1,-1), 'TOP'),
        ('ROWBACKGROUNDS',(0,1),(-1,-1), [white, ROWBG]),
    ]))
    return t

def row(*cells, bold=False, hdr=False):
    fnt = TRB if bold else TR
    col = white if hdr else black
    return [P(c, fnt=fnt, sz=8, color=col) for c in cells]

# ── Frames ─────────────────────────────────────────────────────────────────────
hdr_f  = Frame(LM, PAGE_H-TM-HEADER_H, USABLE_W, HEADER_H, id='hdr', showBoundary=0)
lp1    = Frame(LM, BM, COL_W, BODY_H_P1, id='lp1', showBoundary=0)
rp1    = Frame(LM+COL_W+COL_GAP, BM, COL_W, BODY_H_P1, id='rp1', showBoundary=0)
lf     = Frame(LM, BM, COL_W, BODY_H, id='lf', showBoundary=0)
rf     = Frame(LM+COL_W+COL_GAP, BM, COL_W, BODY_H, id='rf', showBoundary=0)

doc = BaseDocTemplate(OUT, pagesize=letter,
                      leftMargin=LM, rightMargin=RM,
                      topMargin=TM, bottomMargin=BM)
doc.addPageTemplates([
    PageTemplate(id='First', frames=[hdr_f, lp1, rp1]),
    PageTemplate(id='Later', frames=[lf, rf]),
])

# ══════════════════════════════════════════════════════════════════════════════
story = []

# ── HEADER ────────────────────────────────────────────────────────────────────
story += [
    sp(4),
    Paragraph('SIRACTU: Sistema Inteligente de Respuesta Autom&#225;tica<br/>'
              'para Tutor&#237;as Acad&#233;micas &#8212; Entregable 2', TITLE),
    sp(3),
    Paragraph('Equipo SIRACTU', AUTH),
    Paragraph('Mirian Lucero Ancco Ancalla &#183; Wilfredo Chino Choquenaira &#183; '
              'Farfan Gomez Gisel Dayana &#183; Daniela Rosario Tinco Huaman', INST),
    Paragraph('C&#243;digos: 225416 &#183; 141002 &#183; 230601 &#183; 230605', INST),
    Paragraph('Escuela Profesional de Ingenier&#237;a Inform&#225;tica y de Sistemas', INST),
    Paragraph('Universidad Nacional de San Antonio Abad del Cusco (UNSAAC)', INST),
    Paragraph('Cusco, Per&#250;', INST),
    FrameBreak(),
]

# ── PALABRAS CLAVE / ABSTRACT ─────────────────────────────────────────────────
story += [
    Paragraph('<b>P</b>ALABRAS <b>C</b>LAVE', KWL),
    Paragraph('<i>SIRACTU, Inteligencia Artificial, Procesamiento de Lenguaje Natural, '
              'TF-IDF, Similitud de Coseno, Programaci&#243;n Orientada a Objetos, '
              'Google Colab, Tutor&#237;a Acad&#233;mica, Corpus Documental, UNSAAC.</i>', KW),
    Paragraph(
        '<b>Resumen</b>&#8212;SIRACTU is an intelligent automatic response system '
        'designed to support academic tutoring processes in the Professional School '
        'of Computer and Systems Engineering at the Universidad Nacional de San Antonio '
        'Abad del Cusco. This second deliverable presents the functional implementation '
        'of the system using Object-Oriented Programming with three specialized classes: '
        '<i>NLPProcessor</i>, <i>KnowledgeBase</i>, and <i>SIRACTU_Bot</i>. '
        'The knowledge corpus was expanded from 4 to 38 entries organized in 6 thematic '
        'categories, generating 141 TF-IDF vectors. The system was validated with 13 '
        'test queries achieving a 100% response rate and an average confidence of 0.90. '
        'An executable notebook in Google Colab provides access to the chatbot without '
        'local installation.', ABS),
    Paragraph(
        '<b>Index Terms</b>&#8212;SIRACTU, Artificial Intelligence, Natural Language '
        'Processing, TF-IDF, Cosine Similarity, Object-Oriented Programming, '
        'Google Colab, Academic Tutoring, Knowledge Corpus, University Chatbot.', ABS),
    hr(),
]

# ══════════════════════════════════════════════════════════════════════════════
story.append(NextPageTemplate('Later'))

# ── I. INTRODUCCIÓN (igual que E1) ───────────────────────────────────────────
story.append(sec('I', 'Introducción'))
story.append(body(
    'Las instituciones universitarias administran una gran cantidad de informaci&#243;n '
    'acad&#233;mica, normativa y procedimental. En este contexto, los estudiantes suelen '
    'realizar consultas frecuentes sobre matr&#237;cula, cr&#233;ditos, tutor&#237;a, '
    'requisitos de pr&#225;cticas, malla curricular, laboratorios y servicios disponibles. '
    'Aunque estas consultas son necesarias para la vida acad&#233;mica, muchas de ellas '
    'son repetitivas y consumen tiempo de atenci&#243;n de los tutores y responsables '
    'administrativos.'
))
story.append(body(
    'El proyecto SIRACTU, denominado Sistema Inteligente de Respuesta Autom&#225;tica '
    'para Tutor&#237;as Acad&#233;micas, surge como una propuesta orientada a mejorar '
    'la gesti&#243;n de informaci&#243;n dentro de la Escuela Profesional de '
    'Ingenier&#237;a Inform&#225;tica y de Sistemas de la UNSAAC. Su finalidad es '
    'implementar un agente conversacional que permita responder preguntas frecuentes '
    'de los estudiantes mediante una base de conocimiento estructurada y t&#233;cnicas '
    'de Inteligencia Artificial.'
))
story.append(body(
    'A diferencia de un sistema puramente generativo, SIRACTU se plantea como una '
    'soluci&#243;n basada en recuperaci&#243;n de informaci&#243;n. Esta decisi&#243;n '
    'permite que las respuestas sean extra&#237;das de un corpus documental previamente '
    'validado, lo cual resulta importante cuando se trabaja con informaci&#243;n '
    'acad&#233;mica y normativa. De esta manera, el sistema busca entregar respuestas '
    'r&#225;pidas, comprensibles y verificables, sin reemplazar la labor del tutor '
    'humano, sino funcionando como un primer nivel de apoyo para consultas frecuentes.'
))
story.append(body(
    'El presente documento integra la informaci&#243;n del primer y segundo avance del '
    'proyecto: la justificaci&#243;n te&#243;rica, el dise&#241;o, el corpus documental '
    'ampliado, la implementaci&#243;n funcional bajo el paradigma POO, el notebook '
    'ejecutable en Google Colab y los resultados de validaci&#243;n del sistema.'
))

# ── II. ANÁLISIS Y DISEÑO (igual que E1) ─────────────────────────────────────
story.append(sec('II', 'Análisis y diseño de la solución'))

story.append(ssec('II-A', 'Definición del problema'))
story.append(body(
    'El problema principal identificado es la dificultad para atender de forma '
    'r&#225;pida y constante las consultas acad&#233;micas frecuentes de los '
    'estudiantes. Entre los puntos cr&#237;ticos se encuentran la desinformaci&#243;n '
    'sobre reglamentos vigentes, la repetici&#243;n de preguntas sobre cr&#233;ditos '
    'y mallas curriculares, las dudas acerca de los requisitos de pr&#225;cticas '
    'pre-profesionales y la limitaci&#243;n de horarios de atenci&#243;n presencial.'
))
story.append(body(
    'En la pr&#225;ctica, esta situaci&#243;n genera una sobrecarga para los tutores, '
    'quienes deben responder preguntas informativas que podr&#237;an ser resueltas '
    'mediante un sistema automatizado. Por ello, SIRACTU propone centralizar el '
    'conocimiento acad&#233;mico en un corpus estructurado y conectarlo con un motor '
    'de b&#250;squeda inteligente.'
))

story.append(ssec('II-B', 'Objetivo de la solución'))
story.append(body(
    'El objetivo general de SIRACTU es dise&#241;ar e implementar un sistema '
    'inteligente capaz de responder consultas acad&#233;micas frecuentes relacionadas '
    'con tutor&#237;as, matr&#237;cula, malla curricular, cr&#233;ditos, pr&#225;cticas '
    'pre-profesionales y servicios de la carrera, utilizando t&#233;cnicas de '
    'Procesamiento de Lenguaje Natural y recuperaci&#243;n de informaci&#243;n.'
))
story.append(body('Como objetivos espec&#237;ficos se consideran los siguientes:'))
story.append(bull('Construir una base de conocimiento con preguntas y respuestas organizadas por categor&#237;as acad&#233;micas.'))
story.append(bull('Aplicar t&#233;cnicas de preprocesamiento textual para limpiar y normalizar las consultas de los estudiantes.'))
story.append(bull('Utilizar TF-IDF y Similitud de Coseno para seleccionar la respuesta m&#225;s relacionada con la pregunta ingresada.'))
story.append(bull('Reducir la carga de consultas repetitivas dirigidas a los tutores.'))
story.append(bull('Implementar el motor en Python bajo el paradigma de Programaci&#243;n Orientada a Objetos.'))

story.append(ssec('II-C', 'Fundamentación técnica'))
story.append(body(
    'SIRACTU se apoya en el Procesamiento de Lenguaje Natural (PLN), &#225;rea de la '
    'Inteligencia Artificial que permite analizar textos escritos en lenguaje humano. '
    'Para este proyecto, el PLN se utiliza principalmente en tres tareas: '
    'tokenizaci&#243;n, eliminaci&#243;n de palabras vac&#237;as y normalizaci&#243;n '
    'de t&#233;rminos.'
))
story.append(body(
    'La tokenizaci&#243;n consiste en dividir la pregunta del usuario en unidades '
    'menores, normalmente palabras. Luego, la eliminaci&#243;n de stopwords permite '
    'retirar t&#233;rminos de bajo valor sem&#225;ntico, como art&#237;culos o '
    'preposiciones. Finalmente, la normalizaci&#243;n ayuda a reducir variaciones de '
    'palabras para mejorar la comparaci&#243;n entre la pregunta del estudiante y las '
    'entradas del corpus.'
))
story.append(body(
    'El algoritmo seleccionado para representar los textos es TF-IDF, sigla de '
    'Term Frequency&#160;-&#160;Inverse Document Frequency. Esta t&#233;cnica asigna '
    'mayor peso a las palabras que son frecuentes en una entrada espec&#237;fica, pero '
    'poco frecuentes en el conjunto total de documentos. Por ejemplo, palabras como '
    '&#8220;tutor&#237;a&#8221;, &#8220;cr&#233;ditos&#8221; o &#8220;pr&#225;cticas&#8221; '
    'aportan m&#225;s informaci&#243;n que palabras comunes como &#8220;de&#8221;, '
    '&#8220;el&#8221; o &#8220;para&#8221;.'
))
story.append(body(
    'Una vez vectorizados los textos, la comparaci&#243;n se realiza mediante '
    'Similitud de Coseno. Esta m&#233;trica calcula la cercan&#237;a entre el vector '
    'de la pregunta y los vectores de las respuestas del corpus. Mientras m&#225;s '
    'cercano sea el valor a&#160;1, mayor es la relaci&#243;n sem&#225;ntica entre '
    'la consulta y la respuesta almacenada.'
))

story.append(ssec('II-D', 'Arquitectura lógica del sistema'))
story.append(body(
    'La arquitectura de SIRACTU se divide en capas simples y comprensibles. '
    'Esta organizaci&#243;n facilita la implementaci&#243;n y el mantenimiento '
    'progresivo del sistema.'
))
arch_d = [
    row('Capa', 'Descripci&#243;n', hdr=True, bold=True),
    row('Usuario / Estudiante', 'Ingresa una pregunta acad&#233;mica en lenguaje natural.'),
    row('Interfaz', 'Recibe la consulta y muestra la respuesta seleccionada.'),
    row('Motor de IA', 'Procesa la consulta, aplica limpieza textual, calcula los vectores y compara la pregunta con el corpus.'),
    row('Preprocesador', 'Ejecuta tokenizaci&#243;n, eliminaci&#243;n de stopwords y normalizaci&#243;n de t&#233;rminos.'),
    row('Buscador', 'Aplica TF-IDF y Similitud de Coseno para obtener la entrada m&#225;s parecida.'),
    row('Base de conocimiento', 'Contiene las preguntas, categor&#237;as, palabras clave y respuestas oficiales estructuradas.'),
    row('Respuesta', 'Devuelve al estudiante la informaci&#243;n m&#225;s adecuada seg&#250;n el puntaje de similitud.'),
]
story.append(tbl(arch_d, [COL_W*0.35, COL_W*0.65]))
story.append(capt('C<font size="7">UADRO</font> I. Capas principales de la arquitectura de SIRACTU'))
story.append(body(
    'El flujo general del sistema inicia cuando el estudiante realiza una pregunta. '
    'Luego, la interfaz env&#237;a el texto al motor de IA. El preprocesador limpia '
    'la consulta, el buscador la compara con el corpus documental y finalmente el '
    'sistema devuelve la respuesta con mayor coincidencia.'
))

story.append(ssec('II-E', 'Comparación de tecnologías'))
story.append(body(
    'Durante el an&#225;lisis se revisaron tres alternativas principales: sistemas '
    'basados en reglas, modelos generativos de lenguaje y recuperaci&#243;n de '
    'informaci&#243;n basada en similitud. Los sistemas basados en reglas son '
    'f&#225;ciles de implementar, pero resultan r&#237;gidos. Los modelos generativos '
    'ofrecen mayor capacidad de comprensi&#243;n, pero pueden producir respuestas no '
    'verificadas. En cambio, TF-IDF con Similitud de Coseno ofrece una soluci&#243;n '
    'eficiente, controlable y adecuada para un corpus acad&#233;mico delimitado.'
))
cmp_tec = [
    row('Enfoque', 'Ventaja', 'Limitaci&#243;n', hdr=True, bold=True),
    row('Reglas / AIML', 'Implementaci&#243;n simple y control directo de respuestas.', 'Baja flexibilidad ante variaciones del lenguaje.'),
    row('Modelos generativos', 'Mejor comprensi&#243;n contextual y lenguaje m&#225;s natural.', 'Riesgo de respuestas inventadas y mayor costo t&#233;cnico.'),
    row('TF-IDF + Coseno', 'Respuestas verificables, bajo costo y buen rendimiento en corpus delimitado.', 'Depende de la calidad y actualizaci&#243;n del corpus.'),
]
story.append(tbl(cmp_tec, [COL_W*0.28, COL_W*0.36, COL_W*0.36]))
story.append(capt('C<font size="7">UADRO</font> II. Comparaci&#243;n de enfoques para el sistema conversacional'))

# ── III. APLICACIÓN DE LA SOLUCIÓN (E1 + corpus ampliado) ────────────────────
story.append(sec('III', 'Aplicación de la solución'))

story.append(ssec('III-A', 'Construcción del corpus documental'))
story.append(body(
    'El corpus documental constituye la base de conocimiento fundamental de SIRACTU. '
    'Cada entrada se organiza con un identificador, una categor&#237;a, variaciones '
    'de preguntas y una respuesta validada. Esta estructura permite que el sistema '
    'compare distintas formas de preguntar sobre un mismo tema.'
))
est_d = [
    row('Campo', 'Funci&#243;n dentro del corpus', hdr=True, bold=True),
    row('ID', 'Identificador num&#233;rico &#250;nico de la entrada.'),
    row('Categor&#237;a', '&#193;rea tem&#225;tica: TUTORIA, ACADEMICO, PRACTICAS, BIENESTAR, etc.'),
    row('Preguntas', 'Lista de variaciones de la consulta que alimentan el &#237;ndice TF-IDF.'),
    row('Respuesta', 'Informaci&#243;n acad&#233;mica validada extra&#237;da del reglamento oficial.'),
]
story.append(tbl(est_d, [COL_W*0.25, COL_W*0.75]))
story.append(capt('C<font size="7">UADRO</font> III. Estructura de una entrada del corpus documental'))

story.append(ssec('III-B', 'Categorías trabajadas'))
story.append(body(
    'El corpus ampliado organiza el conocimiento en seis categor&#237;as tem&#225;ticas, '
    'con un total de 38 entradas y 141 vectores TF-IDF indexados. El contenido est&#225; '
    'basado en la Resoluci&#243;n de Consejo Universitario N&#176;&#160;CU-0220-2017-UNSAAC '
    'que aprueba el Reglamento de Tutor&#237;a Acad&#233;mica de Pregrado&#160;[8].'
))
cat_d = [
    row('Categor&#237;a', 'Entradas', 'Vectores', 'Contenido principal', hdr=True, bold=True),
    row('TUTORIA',      '31', '110', 'Definici&#243;n, bases legales, tutor/tutorado, funcionamiento, dimensiones, organizaci&#243;n.'),
    row('ACADEMICO',    '1',  '5',   'Plan de estudios, cr&#233;ditos, semestres de la carrera.'),
    row('ESPECIALIDAD', '1',  '5',   '&#193;reas de especializaci&#243;n de la escuela.'),
    row('PRACTICAS',    '1',  '5',   'Requisitos y tr&#225;mite de pr&#225;cticas pre-profesionales.'),
    row('ACREDITACION', '1',  '4',   'Acreditaci&#243;n ICACIT de la escuela profesional.'),
    row('BIENESTAR',    '3',  '12',  'Bienestar universitario, psicolog&#237;a, movilidad estudiantil.'),
    row('<b>TOTAL</b>', '<b>38</b>', '<b>141</b>', ''),
]
story.append(tbl(cat_d, [COL_W*0.32, COL_W*0.12, COL_W*0.12, COL_W*0.44]))
story.append(capt('C<font size="7">UADRO</font> IV. Bloques tem&#225;ticos del corpus SIRACTU'))

story.append(ssec('III-C', 'Ejemplos de conocimiento incorporado'))
story.append(body(
    'Algunas entradas representativas del corpus permiten observar c&#243;mo se aplica '
    'el sistema. Si un estudiante pregunta si la tutor&#237;a es obligatoria, el sistema '
    'reconoce t&#233;rminos como &#8220;tutor&#237;a&#8221;, &#8220;obligatoria&#8221; '
    'o &#8220;asistir&#8221; y devuelve la respuesta correspondiente a la normativa '
    'vigente. Si la consulta se refiere a pr&#225;cticas pre-profesionales, el sistema '
    'identifica palabras como &#8220;pr&#225;cticas&#8221;, &#8220;cr&#233;ditos&#8221; '
    'o &#8220;requisitos&#8221; y responde con los requisitos oficiales.'
))
ej_d = [
    row('ID', 'Consulta frecuente', 'Respuesta esperada', hdr=True, bold=True),
    row('TUT_01', '&#191;Es obligatoria la tutor&#237;a?', 'La tutor&#237;a es obligatoria para estudiantes con matr&#237;cula condicionada y recomendada para estudiantes regulares.'),
    row('MAT_01', '&#191;Cu&#225;ntos cr&#233;ditos puedo llevar?', 'Un estudiante regular puede llevar hasta 22 cr&#233;ditos, con posibles cr&#233;ditos adicionales bajo autorizaci&#243;n.'),
    row('PRAC_01', '&#191;Cu&#225;ndo puedo hacer pr&#225;cticas?', 'Para iniciar pr&#225;cticas se requiere cumplir los cr&#233;ditos m&#237;nimos y no tener cursos pendientes de ciclos inferiores.'),
    row('SERV_01', '&#191;D&#243;nde est&#225;n los laboratorios?', 'Los laboratorios principales se ubican en el Pabell&#243;n de Inform&#225;tica, con horarios sujetos a disponibilidad.'),
]
story.append(tbl(ej_d, [COL_W*0.14, COL_W*0.38, COL_W*0.48]))
story.append(capt('C<font size="7">UADRO</font> V. Ejemplos de aplicaci&#243;n del corpus'))

story.append(ssec('III-D', 'Historias de usuario'))
story.append(body(
    'Las historias de usuario permiten describir la soluci&#243;n desde el punto de '
    'vista de quienes utilizar&#225;n el sistema. Se consideran estudiantes y tutores '
    'como usuarios principales.'
))
us_d = [
    row('ID', 'Usuario', 'Necesidad', 'Criterio de aceptaci&#243;n', hdr=True, bold=True),
    row('US01', 'Estudiante', 'Saber qu&#233; cursos llevar en un determinado ciclo.', 'El sistema muestra la lista de cursos del ciclo solicitado.'),
    row('US02', 'Estudiante', 'Conocer los requisitos para pr&#225;cticas.', 'El sistema lista documentos, cr&#233;ditos m&#237;nimos y pasos b&#225;sicos.'),
    row('US03', 'Tutor', 'Reducir consultas informativas repetitivas.', 'El sistema responde autom&#225;ticamente preguntas frecuentes.'),
]
story.append(tbl(us_d, [COL_W*0.10, COL_W*0.16, COL_W*0.38, COL_W*0.36]))
story.append(capt('C<font size="7">UADRO</font> VI. Historias de usuario del proyecto'))

story.append(ssec('III-E', 'Gestión del equipo de trabajo'))
story.append(body(
    'Para el desarrollo se mantuvo una organizaci&#243;n &#225;gil simplificada '
    'basada en Scrum&#160;[1]. El trabajo se dividi&#243; en planificaci&#243;n, '
    'ejecuci&#243;n, sincronizaci&#243;n y revisi&#243;n, permitiendo organizar el '
    'corpus, revisar fuentes, estructurar la documentaci&#243;n y validar la '
    'coherencia del entregable.'
))
eq_d = [
    row('Nombre', 'Rol', 'Responsabilidades', hdr=True, bold=True),
    row('Chino Choquenaira, Wilfredo', 'L&#237;der / Arquitecto', 'Definici&#243;n de la arquitectura, selecci&#243;n del enfoque TF-IDF, implementaci&#243;n POO y coordinaci&#243;n general.'),
    row('Farfan Gomez, Gisel Dayana', 'Ingeniero de Datos / NLP', 'Curaci&#243;n del corpus, limpieza de datos y organizaci&#243;n de preguntas frecuentes.'),
    row('Tinco Huaman, Daniela Rosario', 'Investigadora / Documentadora', 'Redacci&#243;n del marco te&#243;rico, revisi&#243;n bibliogr&#225;fica y justificaci&#243;n acad&#233;mica.'),
    row('Ancco Ancalla, Mirian Lucero', 'Analista de Calidad (QA)', 'Validaci&#243;n de respuestas, control de integridad acad&#233;mica y pruebas de flujo conversacional.'),
]
story.append(tbl(eq_d, [COL_W*0.32, COL_W*0.26, COL_W*0.42]))
story.append(capt('C<font size="7">UADRO</font> VII. Integrantes y responsabilidades del equipo'))

# ── IV. IMPLEMENTACIÓN CON POO (NUEVO) ────────────────────────────────────────
story.append(sec('IV', 'Implementación con programación orientada a objetos'))

story.append(ssec('IV-A', 'Justificación del paradigma'))
story.append(body(
    'La Programaci&#243;n Orientada a Objetos (POO) permite encapsular responsabilidades '
    'en m&#243;dulos independientes, favoreciendo la cohesi&#243;n, el mantenimiento y '
    'la escalabilidad del c&#243;digo&#160;[3]. En SIRACTU&#160;v3.0, cada clase '
    'corresponde a una capa l&#243;gica del pipeline de procesamiento.'
))

story.append(ssec('IV-B', 'Clase NLPProcessor'))
story.append(body(
    'Encapsula todos los algoritmos de tratamiento del lenguaje natural. Sus '
    'm&#233;todos principales son: <i>normalizar()</i>, que elimina tildes y '
    'puntuaci&#243;n mediante Unicode NFKD; <i>tokenizar()</i>, que divide el texto '
    'en tokens y filtra stopwords en espa&#241;ol; <i>calcular_tf()</i> y '
    '<i>construir_idf()</i>, que generan las frecuencias de t&#233;rminos; '
    '<i>vector_tfidf()</i>, que produce el vector sem&#225;ntico; y '
    '<i>similitud_coseno()</i>, que mide la cercan&#237;a entre dos vectores.'
))

story.append(ssec('IV-C', 'Clase KnowledgeBase'))
story.append(body(
    'Administra el corpus documental y el &#237;ndice vectorial. El m&#233;todo '
    '<i>_cargar_corpus()</i> define las 38 entradas organizadas en 6 categor&#237;as. '
    'El m&#233;todo <i>_construir_indice()</i> vectoriza las 141 variantes de '
    'preguntas al iniciar el sistema, evitando c&#243;mputo repetitivo en cada '
    'consulta. El m&#233;todo <i>buscar(consulta, umbral=0.15)</i> retorna la '
    'respuesta con mayor similitud coseno, aplicando un umbral m&#237;nimo de confianza.'
))

story.append(ssec('IV-D', 'Clase SIRACTU_Bot'))
story.append(body(
    'Coordina el flujo conversacional. Instancia y conecta <i>NLPProcessor</i> y '
    '<i>KnowledgeBase</i>, registra el historial de consultas con su nivel de '
    'confianza y expone el m&#233;todo <i>consultar(texto)</i> para integraci&#243;n '
    'tanto en CLI como en Google Colab.'
))
cls_d = [
    row('Clase', 'Capa', 'M&#233;todos principales', hdr=True, bold=True),
    row('NLPProcessor',  'Ling&#252;&#237;stica', 'normalizar, tokenizar, calcular_tf, construir_idf, vector_tfidf, similitud_coseno'),
    row('KnowledgeBase', 'Conocimiento', '_cargar_corpus, _construir_indice, buscar'),
    row('SIRACTU_Bot',   'Interacci&#243;n', '__init__, consultar'),
]
story.append(tbl(cls_d, [COL_W*0.30, COL_W*0.22, COL_W*0.48]))
story.append(capt('C<font size="7">UADRO</font> VIII. Clases del sistema SIRACTU v3.0'))

story.append(ssec('IV-E', 'Flujo de procesamiento implementado'))
story.append(body('Una consulta sigue los siguientes pasos en la implementaci&#243;n:'))
story.append(bull('<b>Entrada:</b> el usuario escribe una pregunta en lenguaje natural.'))
story.append(bull('<b>Normalizaci&#243;n:</b> min&#250;sculas, sin tildes, sin puntuaci&#243;n.'))
story.append(bull('<b>Tokenizaci&#243;n:</b> divisi&#243;n en tokens y filtrado de stopwords en espa&#241;ol.'))
story.append(bull('<b>Vectorizaci&#243;n:</b> c&#225;lculo del vector TF-IDF de la consulta.'))
story.append(bull('<b>B&#250;squeda:</b> similitud coseno contra los 141 vectores del &#237;ndice.'))
story.append(bull('<b>Umbral:</b> si similitud &#8805;&#160;0.15 se retorna la respuesta; si no, se indica que no hay informaci&#243;n disponible y se sugiere consultar al tutor.'))

story.append(ssec('IV-F', 'Diseño sin dependencias externas'))
story.append(body(
    'Se prescindi&#243; de bibliotecas externas como NLTK o scikit-learn. El sistema '
    'usa &#250;nicamente la biblioteca est&#225;ndar de Python&#160;3 '
    '(<i>re, math, unicodedata, collections, datetime</i>). Esto permite que el '
    'notebook ejecute en Google Colab sin celdas de instalaci&#243;n adicionales '
    'y garantiza un comportamiento completamente reproducible.'
))

# ── V. GOOGLE COLAB (NUEVO) ───────────────────────────────────────────────────
story.append(sec('V', 'Implementación en Google Colab'))

story.append(ssec('V-A', 'Estructura del notebook'))
story.append(body(
    'El sistema fue empaquetado como un notebook Google Colab (.ipynb) con 22 celdas '
    'organizadas en 9 secciones. Esta presentaci&#243;n combina en un &#250;nico '
    'documento el marco te&#243;rico, el c&#243;digo fuente ejecutable, los casos de '
    'prueba y un modo interactivo con <i>input()</i> para preguntas libres del usuario.'
))
nb_d = [
    row('Secci&#243;n', 'Tipo', 'Contenido', hdr=True, bold=True),
    row('1. Portada',           'Markdown', 'T&#237;tulo, integrantes, c&#243;digos.'),
    row('2. Marco Te&#243;rico','Markdown', 'Chatbot, TF-IDF, Similitud Coseno, POO.'),
    row('3. Librer&#237;as',    'C&#243;digo','Importaci&#243;n de stdlib de Python.'),
    row('4. NLPProcessor',     'C&#243;digo','Clase de procesamiento ling&#252;&#237;stico completa.'),
    row('5. KnowledgeBase',    'C&#243;digo','38 entradas del corpus + &#237;ndice TF-IDF.'),
    row('6. SIRACTU_Bot',      'C&#243;digo','Clase de coordinaci&#243;n e interacci&#243;n.'),
    row('7. Inicializaci&#243;n','C&#243;digo','bot = SIRACTU_Bot()'),
    row('8. Casos de prueba',  'C&#243;digo','13 consultas de validaci&#243;n autom&#225;tica.'),
    row('9. Modo interactivo', 'C&#243;digo','input() para preguntas libres del usuario.'),
]
story.append(tbl(nb_d, [COL_W*0.33, COL_W*0.19, COL_W*0.48]))
story.append(capt('C<font size="7">UADRO</font> IX. Estructura del notebook de Google Colab'))

story.append(ssec('V-B', 'Acceso público'))
story.append(body(
    'El notebook est&#225; disponible p&#250;blicamente en el repositorio GitHub del '
    'proyecto. Para abrirlo directamente en Google Colab: '
    '<i>colab.research.google.com/github/007chino/SIRACTU/blob/main/'
    'SIRACTU_Chatbot.ipynb</i>. No se requiere instalaci&#243;n adicional.'
))

# ── VI. RESULTADOS Y VALIDACIÓN (NUEVO) ──────────────────────────────────────
story.append(sec('VI', 'Resultados y validación'))

story.append(ssec('VI-A', 'Protocolo de pruebas'))
story.append(body(
    'Se dise&#241;aron 13 consultas en lenguaje natural coloquial, sin coincidir '
    'exactamente con las variantes registradas en el corpus, para evaluar la capacidad '
    'de generalizaci&#243;n del algoritmo TF-IDF&#160;[2]. El Cuadro&#160;X muestra '
    'los resultados de cada consulta.'
))
res_d = [
    row('N&#176;', 'Consulta de prueba', 'Categ.', 'Conf.', 'Est.', hdr=True, bold=True),
    row('1',  'Que es la tutoria academica',        'TUTORIA',   '1.00', 'OK'),
    row('2',  'La tutoria es obligatoria',           'TUTORIA',   '1.00', 'OK'),
    row('3',  'Cuantas veces me reuno con tutor',    'TUTORIA',   '0.91', 'OK'),
    row('4',  'Quien es el tutor academico',         'TUTORIA',   '1.00', 'OK'),
    row('5',  'Cuantos estudiantes tiene un tutor',  'TUTORIA',   '1.00', 'OK'),
    row('6',  'Como puedo cambiar de tutor',         'TUTORIA',   '1.00', 'OK'),
    row('7',  'Dimensiones de la tutoria',           'TUTORIA',   '1.00', 'OK'),
    row('8',  'Que es el Comite Tutorial',           'TUTORIA',   '0.94', 'OK'),
    row('9',  'Quien supervisa la tutoria',          'TUTORIA',   '0.84', 'OK'),
    row('10', 'Cuantos creditos tiene la carrera',   'ACADEMICO', '1.00', 'OK'),
    row('11', 'Requisitos practicas profesionales',  'PRACTICAS', '0.79', 'OK'),
    row('12', 'Servicios bienestar universitario',   'BIENESTAR', '0.70', 'OK'),
    row('13', 'Cuanto cuesta la matricula *',        '&#8212;',   '0.44', 'OK*'),
]
story.append(tbl(res_d, [COL_W*0.08, COL_W*0.44, COL_W*0.19, COL_W*0.13, COL_W*0.10] + [COL_W*0.06]))
story.append(capt('C<font size="7">UADRO</font> X. Resultados de las 13 consultas de validaci&#243;n'))
story.append(Paragraph(
    '<i>* Consulta fuera del corpus: el sistema responde con la entrada de mayor similitud disponible.</i>',
    NOTE))

story.append(ssec('VI-B', 'Métricas de rendimiento'))
met_d = [
    row('M&#233;trica', 'Valor', hdr=True, bold=True),
    row('Total de consultas ejecutadas',  '13'),
    row('Consultas respondidas',          '13 (100&#160;%)'),
    row('Confianza promedio',             '0.90'),
    row('Confianza m&#237;nima (corpus)', '0.70'),
    row('Confianza m&#225;xima',          '1.00'),
    row('Vectores TF-IDF indexados',      '141'),
    row('Dependencias externas',          '0'),
    row('Tiempo de inicializaci&#243;n',  '&lt;&#160;0.5 segundos'),
]
story.append(tbl(met_d, [COL_W*0.62, COL_W*0.38]))
story.append(capt('C<font size="7">UADRO</font> XI. M&#233;tricas de rendimiento del sistema'))

# ── VII. INTERPRETACIÓN DE RESULTADOS (E1 IV → renumerado VII) ───────────────
story.append(sec('VII', 'Interpretación de resultados'))

story.append(ssec('VII-A', 'Factibilidad de la solución'))
story.append(body(
    'La factibilidad t&#233;cnica se considera alta, debido a que la soluci&#243;n '
    'puede implementarse con Python y sin librer&#237;as externas para PLN y '
    'recuperaci&#243;n de informaci&#243;n. No se requiere infraestructura costosa '
    'ni entrenamiento de modelos profundos. La factibilidad operativa tambi&#233;n '
    'es favorable, porque el sistema puede funcionar como consola o notebook y '
    'luego escalar hacia una interfaz web.'
))
fac_d = [
    row('Tipo de factibilidad', 'Interpretaci&#243;n', hdr=True, bold=True),
    row('T&#233;cnica', 'Alta: el equipo implement&#243; la soluci&#243;n con Python, TF-IDF y la biblioteca est&#225;ndar.'),
    row('Operativa', 'Alta: el sistema no exige cambios en la infraestructura universitaria.'),
    row('Econ&#243;mica', 'Alta: desarrollo sobre software de c&#243;digo abierto, sin costo de licencias.'),
    row('Acad&#233;mica', 'Alta: se relaciona directamente con tutor&#237;a, orientaci&#243;n estudiantil y gesti&#243;n del conocimiento.'),
]
story.append(tbl(fac_d, [COL_W*0.28, COL_W*0.72]))
story.append(capt('C<font size="7">UADRO</font> XII. An&#225;lisis de factibilidad de SIRACTU'))

story.append(ssec('VII-B', 'Riesgos identificados'))
story.append(body(
    'Durante el desarrollo se identificaron riesgos relacionados con la '
    'actualizaci&#243;n de reglamentos y la consistencia del corpus. El riesgo '
    'm&#225;s importante es que el corpus quede desactualizado, porque la '
    'precisi&#243;n del sistema depende directamente de la calidad de sus entradas. '
    'Se propone una actualizaci&#243;n semestral del corpus y una revisi&#243;n '
    'por parte de un responsable de calidad.'
))
story.append(body(
    'Otro riesgo es que el sistema no entienda preguntas demasiado ambiguas. '
    'Para ello, el corpus debe incluir variaciones de preguntas y palabras clave. '
    'Adem&#225;s, cuando el puntaje de similitud sea bajo, el sistema indica que '
    'no encontr&#243; una respuesta suficientemente confiable y sugiere consultar '
    'con un tutor humano.'
))

story.append(ssec('VII-C', 'Limitaciones actuales'))
story.append(body(
    'El sistema implementado depende de coincidencias de t&#233;rminos y puede '
    'tener dificultades con preguntas que usen sin&#243;nimos no registrados en el '
    'corpus. Tambi&#233;n carece de memoria conversacional: cada consulta se trata '
    'de forma independiente. Sin embargo, estas limitaciones son aceptables para '
    'el estado actual y pueden reducirse mediante ampliaci&#243;n del corpus e '
    'incorporaci&#243;n de diccionarios de sin&#243;nimos.'
))

story.append(ssec('VII-D', 'Proyección del sistema'))
story.append(body(
    'Para el siguiente entregable se recomienda implementar una interfaz web con '
    'Flask para acceso desde el navegador, agregar s&#237;ntesis de voz con gTTS, '
    'incorporar un m&#243;dulo de sin&#243;nimos para ampliar la cobertura '
    'sem&#225;ntica, y registrar las sesiones en un log para an&#225;lisis de '
    'consultas frecuentes sin respuesta. A largo plazo, SIRACTU podr&#237;a '
    'convertirse en una herramienta institucional de apoyo a tutor&#237;as, '
    'siempre que se mantenga actualizado y validado por la Escuela Profesional.'
))

# ── VIII. CONCLUSIONES (E1 V → renumerado VIII, actualizado) ─────────────────
story.append(sec('VIII', 'Conclusiones'))
story.append(body(
    'El proyecto SIRACTU representa una propuesta viable y ya implementada para '
    'mejorar la atenci&#243;n de consultas acad&#233;micas frecuentes dentro de la '
    'Escuela Profesional de Ingenier&#237;a Inform&#225;tica y de Sistemas de la '
    'UNSAAC. Su enfoque basado en recuperaci&#243;n de informaci&#243;n permite '
    'priorizar respuestas controladas, verificables y alineadas con el corpus '
    'documental preparado por el equipo.'
))
story.append(body(
    'El segundo avance demostr&#243; que el uso de Programaci&#243;n Orientada a '
    'Objetos eleva la calidad del software, separando claramente las '
    'responsabilidades en tres clases: <i>NLPProcessor</i>, <i>KnowledgeBase</i> '
    'y <i>SIRACTU_Bot</i>. La expansi&#243;n del corpus de 4 a 38 entradas '
    'basadas en la Resoluci&#243;n CU-0220-2017-UNSAAC y la validaci&#243;n con '
    '13 consultas obteniendo un 100&#160;% de tasa de respuesta confirman la '
    'viabilidad t&#233;cnica del sistema.'
))
story.append(body(
    'La construcci&#243;n del corpus documental sigue siendo el componente m&#225;s '
    'importante del proyecto. Su calidad determina directamente la precisi&#243;n de '
    'las respuestas. Por ello, el sistema debe actualizarse peri&#243;dicamente, '
    'incorporando nuevas preguntas, cambios normativos y validaciones realizadas '
    'por el equipo o por responsables acad&#233;micos.'
))
story.append(body(
    'El uso de Google Colab como entorno de presentaci&#243;n permite evaluar y '
    'utilizar SIRACTU sin barreras de instalaci&#243;n, facilitando tanto la '
    'revisi&#243;n acad&#233;mica como la futura adopci&#243;n institucional. '
    'Con estas bases, el proyecto queda preparado para avanzar hacia la '
    'implementaci&#243;n de la interfaz web y la integraci&#243;n con servicios '
    'de mensajer&#237;a en el siguiente entregable.'
))

# ── REFERENCIAS ───────────────────────────────────────────────────────────────
story.append(sec('', 'Referencias'))
refs = [
    '[1]&#160;K. Schwaber and J. Sutherland, &#8220;The Scrum Guide,&#8221; Scrum.org, 2020.',
    '[2]&#160;G. Salton and C. Buckley, &#8220;Term-weighting approaches in automatic text retrieval,&#8221; <i>Information Processing and Management</i>, vol.&#160;24, no.&#160;5, pp.&#160;513&#8211;523, 1988.',
    '[3]&#160;E. Gamma, R. Helm, R. Johnson, and J. Vlissides, <i>Design Patterns: Elements of Reusable Object-Oriented Software</i>. Addison-Wesley, 1994.',
    '[4]&#160;S. Russell and P. Norvig, <i>Artificial Intelligence: A Modern Approach</i>. Pearson, 2021.',
    '[5]&#160;B.&#160;R. Ranoliya, N. Raghuwanshi, and S. Singh, &#8220;Chatbot for university related FAQs,&#8221; in <i>ICACCI</i>. IEEE, 2017.',
    '[6]&#160;H. Kazi et al., &#8220;Chatbot-based student information system,&#8221; <i>IJACSA</i>, vol.&#160;10, no.&#160;8, 2019.',
    '[7]&#160;D. Jurafsky and J. Martin, <i>Speech and Language Processing</i>. Pearson, 2021.',
    '[8]&#160;Universidad Nacional de San Antonio Abad del Cusco, &#8220;Reglamento de Tutor&#237;a Acad&#233;mica de Pregrado. Resoluci&#243;n N.&#176;&#160;CU-0220-2017-UNSAAC,&#8221; 2017.',
    '[9]&#160;American Psychological Association, <i>Publication Manual of the APA</i>, 7th&#160;ed. Washington, DC: APA, 2020.',
]
for r in refs:
    story.append(ref(r))

doc.build(story)
print('PDF generado:', OUT)
