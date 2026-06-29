#!/usr/bin/env python3
"""
Generador de CV profesional para Luis Castillo
Pega el texto de la oferta y genera un CV .docx optimizado
"""
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import sys
import re
import os

# --- DATOS BASE DE LUIS ---
BASE = {
    "name": "Luis Gustavo Castillo Garcia",
    "title": "Ingeniero de Sistemas",
    "phone": "+584223994405",
    "email": "caxtillo@gmail.com",
    "location": "Maturín, Monagas, Venezuela",
    "linkedin": "linkedin.com/in/luiscastillo",

    "skills": [
        "Python, PHP, Java, C#, SQL",
        "HTML5, CSS, JavaScript",
        "WordPress, APIs, Responsive Web Design",
        "Soporte Técnico (Hardware y Software)",
        "Mantenimiento Preventivo y Correctivo",
        "Redes MikroTik, Seguridad de Datos",
        "PACS Horos, Equipos Médicos Siemens",
        "Administración de Bases de Datos SQL/MySQL",
        "Controladores Programables y Sistemas Críticos",
        "Gestión de Plataformas E-commerce",
    ],

    "experience": [
        {
            "title": "Analista de Sistemas",
            "company": "Maxiimágenes",
            "location": "Maturín, Monagas",
            "dates": "Actual",
            "bullets": [
                "Soporte técnico a equipos médicos Siemens, garantizando disponibilidad en procedimientos de diagnóstico",
                "Administración del sistema PACS Horos para gestión y almacenamiento de imágenes médicas",
                "Gestión y monitoreo de redes MikroTik para conectividad y seguridad de infraestructura",
                "Soporte técnico integral a usuarios, mantenimiento de equipos y resolución de incidencias",
            ]
        },
        {
            "title": "Desarrollador Freelance / Consultor de Sistemas",
            "company": "Independiente",
            "location": "",
            "dates": "2020 - Presente",
            "bullets": [
                "Diseño y desarrollo de aplicaciones de escritorio con Python para automatización de flujos de trabajo",
                "Creación de soluciones web con PHP y WordPress para sistemas de información y administración",
                "Consultoría a PYMES para optimización de infraestructuras tecnológicas",
                "Integración de APIs y desarrollo responsive (HTML5, CSS, JavaScript)",
            ]
        },
        {
            "title": "Administrador de Plataforma Digital",
            "company": "Kamaleon.me",
            "location": "",
            "dates": "2020 - Presente",
            "bullets": [
                "Gestión integral de plataforma e-commerce: inventarios, presupuestos, facturación y ventas",
                "Implementación de estrategias de visibilidad digital y optimización de recursos",
            ]
        },
        {
            "title": "Planificador de Mantenimiento",
            "company": "Vencana Servicios Petroleros S.A.",
            "location": "Maturín, Monagas",
            "dates": "2017 - 2018",
            "bullets": [
                "Planificación y control de programas de mantenimiento preventivo y correctivo de equipos",
                "Desarrollo de estrategias para maximizar disponibilidad de activos operativos",
            ]
        },
        {
            "title": "Analista de Sistemas y Redes",
            "company": "PDVSA Gas - Planta de Extracción Santa Bárbara",
            "location": "Monagas",
            "dates": "",
            "bullets": [
                "Soporte a controladores de sistemas críticos y lazos de control",
                "Administración de redes, seguridad y conectividad",
            ]
        },
    ],

    "education": [
        {
            "degree": "Ingeniero de Sistemas",
            "institution": "Universidad Santiago Mariño",
            "location": "Maturín, Monagas",
            "year": "2017",
        }
    ],

    "languages": [
        ("Español", "Nativo"),
    ],

    "summary": "Ingeniero de Sistemas con experiencia en gestión de infraestructuras TI, soporte técnico y desarrollo de software. Actualmente me desempeño como Analista de Sistemas en Maxiimágenes, brindando soporte a equipos médicos Siemens, administración de redes MikroTik y gestión del sistema PACS Horos. Experiencia en sectores salud, petróleo y gas, y desarrollo freelance.",
}

def analyze_job_description(text):
    """Analiza la descripción del puesto y extrae keywords relevantes"""
    keywords = {
        "python": False, "php": False, "java": False, "c#": False, "sql": False,
        "mikrotik": False, "redes": False, "soporte": False, "mantenimiento": False,
        "linux": False, "windows": False, "hardware": False, "software": False,
        "pacs": False, "horos": False, "siemens": False, "equipos medicos": False,
        "it support": False, "help desk": False, "tecnic": False,
        "api": False, "web": False, "php": False, "javascript": False,
        "base de datos": False, "db": False, "mysql": False,
        "desarrollador": False, "developer": False, "programador": False,
        "red": False, "network": False, "router": False, "switch": False,
        "seguridad": False, "ciberseguridad": False,
    }
    text_lower = text.lower()
    for kw in keywords:
        if kw in text_lower:
            keywords[kw] = True
    return keywords

def rank_experience_for_job(kw):
    """Rankea qué experiencias destacar según el puesto"""
    es_soporte = any([kw.get("soporte"), kw.get("tecnic"), kw.get("help desk"),
                      kw.get("it support"), kw.get("hardware"), kw.get("windows")])
    es_desarrollo = any([kw.get("python"), kw.get("php"), kw.get("java"),
                         kw.get("desarrollador"), kw.get("developer"), kw.get("programador")])
    es_redes = any([kw.get("mikrotik"), kw.get("red"), kw.get("network"),
                    kw.get("router"), kw.get("switch")])
    es_salud = any([kw.get("pacs"), kw.get("horos"), kw.get("siemens"), kw.get("equipos medicos")])

    return es_soporte, es_desarrollo, es_redes, es_salud

def create_cv(output_path, focus="general", job_text=""):
    doc = Document()

    # --- STYLES ---
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Calibri"
    font.size = Pt(10.5)
    font.color.rgb = RGBColor(0x33, 0x33, 0x33)

    sections = doc.sections
    section = sections[0]
    section.top_margin = Cm(1.5)
    section.bottom_margin = Cm(1.5)
    section.left_margin = Cm(2)
    section.right_margin = Cm(2)

    kw = analyze_job_description(job_text) if job_text else {}
    es_soporte, es_desarrollo, es_redes, es_salud = rank_experience_for_job(kw) if kw else (False, False, False, False)

    # Custom summary based on job
    if es_salud:
        custom_summary = "Ingeniero de Sistemas con experiencia en soporte a equipos médicos Siemens, administración de PACS Horos y redes MikroTik en el sector salud. Combino conocimientos de infraestructura TI hospitalaria con desarrollo de software a medida (Python, PHP, SQL) para optimizar procesos y garantizar la continuidad operativa de sistemas críticos de diagnóstico."
    elif es_desarrollo:
        custom_summary = "Ingeniero de Sistemas con experiencia en desarrollo de software (Python, PHP, Java, C#) y administración de bases de datos SQL. Actualmente combino desarrollo freelance con labores de análisis de sistemas en Maxiimágenes. Capacidad para crear soluciones web y de escritorio, integrar APIs y optimizar infraestructuras tecnológicas."
    elif es_redes:
        custom_summary = "Ingeniero de Sistemas con experiencia en administración de redes MikroTik, gestión de infraestructura TI y soporte técnico. Experiencia en sectores salud y石油, garantizando conectividad, seguridad y disponibilidad de sistemas críticos. Conocimientos complementarios en desarrollo de software y bases de datos."
    elif es_soporte:
        custom_summary = "Ingeniero de Sistemas con experiencia en soporte técnico integral, mantenimiento de equipos, redes MikroTik y administración de sistemas. Capacidad para diagnosticar y resolver incidencias de hardware y software, asegurando continuidad operativa. Experiencia en sectores salud y石油 complementada con conocimientos de desarrollo."
    else:
        custom_summary = BASE["summary"]

    # --- HEADER ---
    h = doc.add_paragraph()
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = h.add_run(BASE["name"])
    run.bold = True
    run.font.size = Pt(20)
    run.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)

    h2 = doc.add_paragraph()
    h2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = h2.add_run(f"{BASE['title']} | {BASE['phone']} | {BASE['email']}")
    run2.font.size = Pt(10)
    run2.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    h3 = doc.add_paragraph()
    h3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run3 = h3.add_run(BASE["location"])
    run3.font.size = Pt(10)
    run3.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    doc.add_paragraph().add_run().add_break()

    # --- SUMMARY ---
    _add_section_title(doc, "RESUMEN PROFESIONAL")
    p = doc.add_paragraph(custom_summary)
    p.space_after = Pt(4)

    # --- EXPERIENCE ---
    _add_section_title(doc, "EXPERIENCIA LABORAL")

    # Reorder experience based on job
    ordered_exp = list(BASE["experience"])
    if es_salud:
        ordered_exp = [BASE["experience"][0]] + [e for e in BASE["experience"][1:] if e["title"] != "Analista de Sistemas"]
    elif es_desarrollo:
        ordered_exp = [BASE["experience"][1]] + [BASE["experience"][0]] + [e for e in BASE["experience"][2:]]

    for exp in ordered_exp:
        # Title + company
        p = doc.add_paragraph()
        run = p.add_run(f"{exp['title']}")
        run.bold = True
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)

        # Company + dates
        p2 = doc.add_paragraph()
        run_c = p2.add_run(f"{exp['company']}")
        run_c.font.size = Pt(10)
        run_c.italic = True
        if exp.get("dates"):
            run_d = p2.add_run(f"  |  {exp['dates']}")
            run_d.font.size = Pt(10)
            run_d.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
        if exp.get("location"):
            run_l = p2.add_run(f"  |  {exp['location']}")
            run_l.font.size = Pt(10)
            run_l.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
        p2.space_after = Pt(2)

        for b in exp["bullets"]:
            bp = doc.add_paragraph(b, style="List Bullet")
            bp.space_before = Pt(0)
            bp.space_after = Pt(1)
            for run in bp.runs:
                run.font.size = Pt(10)

    # --- EDUCATION ---
    _add_section_title(doc, "EDUCACIÓN")
    for edu in BASE["education"]:
        p = doc.add_paragraph()
        run = p.add_run(edu["degree"])
        run.bold = True
        run.font.size = Pt(10.5)
        p2 = doc.add_paragraph(f"{edu['institution']} - {edu['location']}  |  {edu['year']}")
        p2.space_after = Pt(4)
        for run in p2.runs:
            run.font.size = Pt(10)

    # --- SKILLS ---
    _add_section_title(doc, "HABILIDADES TÉCNICAS")

    # Reorder skills based on job
    ordered_skills = list(BASE["skills"])
    if es_salud:
        ordered_skills = [s for s in BASE["skills"] if any(x in s.lower() for x in ["pacs", "siemens", "mikrotik", "soporte", "redes", "mantenimiento"])] + \
                         [s for s in BASE["skills"] if not any(x in s.lower() for x in ["pacs", "siemens", "mikrotik", "soporte", "redes", "mantenimiento"])]
    elif es_desarrollo:
        ordered_skills = [s for s in BASE["skills"] if any(x in s.lower() for x in ["python", "php", "java", "html", "css", "javascript", "sql", "api", "wordpress"])] + \
                         [s for s in BASE["skills"] if not any(x in s.lower() for x in ["python", "php", "java", "html", "css", "javascript", "sql", "api", "wordpress"])]

    for s in ordered_skills:
        p = doc.add_paragraph(s, style="List Bullet")
        p.space_before = Pt(0)
        p.space_after = Pt(1)
        for run in p.runs:
            run.font.size = Pt(10)

    # Save
    doc.save(output_path)
    print(f"  CV generado: {output_path}")
    return output_path

def _add_section_title(doc, text):
    p = doc.add_paragraph()
    p.space_before = Pt(8)
    p.space_after = Pt(4)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)
    # Add underline effect
    run2 = p.add_run("\n" + "━" * 50)
    run2.font.size = Pt(6)
    run2.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)

if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("  GENERADOR DE CV - Luis Castillo")
    print("=" * 70)

    output_dir = os.path.expanduser("~/Desktop")
    job_text = ""

    if len(sys.argv) > 1 and sys.argv[1] == "--puesto":
        job_text = " ".join(sys.argv[2:])
        focus = "custom"
        # Generate unique filename based on keywords
        words = job_text.lower().split()[:5]
        desc = "_".join(w for w in words if len(w) > 3)[:30] if words else "Personalizado"
        output_name = f"CV_Luis_Castillo_{desc}.docx"
    else:
        print("\n  Opciones:")
        print("  1. CV General (estándar)")
        print("  2. CV para Soporte Técnico / IT Support")
        print("  3. CV para Desarrollo / Programación")
        print("  4. CV para Redes / Infraestructura")
        print("  5. CV para Sector Salud / Equipos Médicos")
        print("  6. CV Personalizado (pega descripción del puesto)")
        print()

        choice = input("  Elige (1-6): ").strip()
        focus_map = {"1": "general", "2": "soporte", "3": "desarrollo",
                     "4": "redes", "5": "salud", "6": "custom"}
        focus = focus_map.get(choice, "general")

        if focus == "custom":
            print("  Pega la descripción del puesto (ENTER + Ctrl+Z + ENTER para terminar):")
            lines = []
            try:
                while True:
                    line = input()
                    lines.append(line)
            except EOFError:
                pass
            job_text = " ".join(lines)

        # Auto-generate filename
        name_map = {"general": "General", "soporte": "SoporteTecnico",
                    "desarrollo": "Desarrollador", "redes": "RedesInfraestructura",
                    "salud": "SectorSalud", "custom": "Personalizado"}
        output_name = f"CV_Luis_Castillo_{name_map.get(focus, 'CV')}.docx"

    output_path = os.path.join(output_dir, output_name)
    create_cv(output_path, focus, job_text)

    print(f"\n  Ruta: {output_path}")
    print("  Puedes abrirlo y editarlo en Word.")
