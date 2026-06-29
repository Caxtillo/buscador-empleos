#!/usr/bin/env python3
"""
Abre búsquedas de empleo en el navegador para postularte rápido
"""
import webbrowser
import sys

jobs = {
    # === COMPUTRABAJO ===
    "1": ("Analista Soporte de Software (SQL) - Valencia", "https://ve.computrabajo.com/trabajo-de-analista-de-soporte-de-software-especialista-sql"),
    "2": ("Programador / Analista de Sistemas - Remoto $2500", "https://ve.computrabajo.com/trabajo-de-programador-analista-de-sistemas"),
    "3": ("Analista Soporte Técnico - GALAC SOFTWARE", "https://ve.computrabajo.com/trabajo-de-analista-soporte-tecnico"),
    "4": ("Analista sistemas - sector automotriz", "https://ve.computrabajo.com/trabajo-de-analista-de-sistemas"),
    "5": ("Supervisor Soporte Técnico - ONELINK $500", "https://ve.computrabajo.com/trabajo-de-supervisor-de-soporte-tecnico"),
    "6": ("Soporte Técnico POS Bilingüe - Remoto", "https://ve.computrabajo.com/trabajo-de-soporte-tecnico-pos-bilingue"),
    "7": ("Técnico soporte - Ingetel Connections Remoto", "https://ve.computrabajo.com/trabajo-de-tecnico-soporte"),
    "8": ("Coordinador Soporte Técnico - Fibex Telecom", "https://ve.computrabajo.com/trabajo-de-coordinador-de-soporte-tecnico"),

    # === LINKEDIN - OFERTAS ESPECÍFICAS ===
    "s1": ("Soporte Técnico y Programación - RodeRotas (Guárico)", "https://ve.linkedin.com/jobs/view/soporte-t%C3%A9cnico-y-programaci%C3%B3n-at-roderotas-4405490097"),
    "s2": ("Soporte Técnico y Programación - RodeRotas (Caicara, Monagas)", "https://ve.linkedin.com/jobs/view/soporte-t%C3%A9cnico-y-programaci%C3%B3n-at-roderotas-4405479853"),
    "s3": ("Soporte Técnico - Del Sur Banco (Anzoátegui)", "https://ve.linkedin.com/jobs/view/soporte-t%C3%A9cnico-at-del-sur-banco-universal-c-a-4428119800"),
    "s4": ("Coordinador Soporte Técnico - Fibex Telecom (Valencia)", "https://ve.linkedin.com/jobs/view/coordinador-de-soporte-t%C3%A9cnico-at-fibex-telecom-4418444282"),
    "s5": ("Especialista Soporte Técnico - Ventux LLC (Remoto)", "https://ve.linkedin.com/jobs/view/especialista-en-soporte-t%C3%A9cnico-at-ventux-llc-4431734129"),
    "s6": ("Ejecutivo Soporte Técnico - Org. Pitágoras (Barquisimeto)", "https://ve.linkedin.com/jobs/view/ejecutivo-de-soporte-t%C3%A9cnico-at-organizaci%C3%B3n-pit%C3%A1goras-4426896357"),
    "s7": ("Especialista Soporte Tecnológico - Del Sur (Pto La Cruz)", "https://ve.linkedin.com/jobs/view/especialista-en-soporte-tecnol%C3%B3gico-puerto-la-cruz-at-del-sur-banco-universal-c-a-4412933220"),
    "s8": ("ITSO - Cashea (Maracaibo/Valencia/Lechería/Barquisimeto)", "https://ve.linkedin.com/jobs/view/itso-maracaibo-at-cashea-4407667526"),
    "s9": ("Analista Soporte TI - BairesDev (Remoto)", "https://ve.linkedin.com/jobs/view/analista-de-soporte-de-ti-trabajo-remoto-ref%23258103-at-bairesdev-4192198815"),
    "s10": ("Especialista TI - Org. El Tunal (Barquisimeto)", "https://ve.linkedin.com/jobs/view/especialista-en-ti-barquisimeto-at-organizaci%C3%B3n-el-tunal-4430766472"),
    "s11": ("Pasante de IT - Cashea (Caracas)", "https://ve.linkedin.com/jobs/view/pasante-de-it-at-cashea-4408951488"),
    "s12": ("Analista Movilidad - Empresas Polar (Caracas)", "https://ve.linkedin.com/jobs/view/analista-movilidad-at-empresas-polar-4420166039"),
    "s13": ("Especialista Servidores - Del Sur (Pto La Cruz)", "https://ve.linkedin.com/jobs/view/especialista-de-servidores-en-nuestra-sede-de-puerto-la-cruz-at-del-sur-banco-universal-c-a-4402529952"),

    # === LINKEDIN - PYTHON/DEV REMOTO ===
    "d1": ("Python Developer - Hire Feed (Remoto) - NUEVO 4h", "https://ve.linkedin.com/jobs/view/python-developer-remote-at-hire-feed-4434482260"),
    "d2": ("Python Full Stack Developer - BairesDev (Remoto)", "https://ve.linkedin.com/jobs/view/python-full-stack-developer-ref%23294598-at-bairesdev-4426550547"),
    "d3": ("Full Stack Developer - Pengcorp (Remoto) - NUEVO 2h", "https://ve.linkedin.com/jobs/view/full-stack-software-developer-at-pengcorp-ltd-4434116732"),
    "d4": ("Backend Developer - Hire Feed (Remoto) - NUEVO 4h", "https://ve.linkedin.com/jobs/view/backend-developer-remote-at-hire-feed-4434477477"),
    "d5": (".Net Fullstack - Azkait (Remoto - Venezuela)", "https://ve.linkedin.com/jobs/view/desarrollador-net-fullstack-remoto-venezuela-at-azkait-4424479484"),
    "d6": ("Full Stack Engineer AI - Oowlish (Remoto)", "https://ve.linkedin.com/jobs/view/full-stack-engineer-ai-driven-products-at-oowlish-4434423428"),
    "d7": ("Full-Stack Developer React+NestJS - BairesDev (Remoto)", "https://ve.linkedin.com/jobs/view/full-stack-developer-react-%2B-nestjs-remote-work-ref%23296282-at-bairesdev-4432472099"),
    "d8": ("Senior PHP Developer - BairesDev (Remoto)", "https://ve.linkedin.com/jobs/view/senior-php-developer-symfony-codeigniter-remote-work-ref%23295917-at-bairesdev-4432470183"),

    # === LINKEDIN - SECTOR PETRÓLEO (SLB en Maturín) ===
    "p1": ("Well Engineer - SLB (Maturín) - Actively Hiring", "https://ve.linkedin.com/jobs/view/well-engineer-at-slb-4429252184"),
    "p2": ("Reservoir Engineer - SLB (Maturín) - Actively Hiring", "https://ve.linkedin.com/jobs/view/reservoir-engineer-at-slb-4428295732"),
    "p3": ("Field Operations Coordinator - Weatherford (Anaco)", "https://ve.linkedin.com/jobs/view/field-operations-coordinator-%E2%80%93-completions-at-weatherford-4432423840"),

    # === LINKEDIN - SEARCHES ===
    "l1": ("LinkedIn: Soporte Tecnico Venezuela", "https://www.linkedin.com/jobs/search?keywords=soporte+tecnico&location=Venezuela"),
    "l2": ("LinkedIn: Analista Sistemas Venezuela", "https://www.linkedin.com/jobs/search?keywords=analista+sistemas&location=Venezuela"),
    "l3": ("LinkedIn: Python Developer Remoto", "https://www.linkedin.com/jobs/search?keywords=python+developer&location=Venezuela&f_WT=2"),

    # === COMPUTRABAJO CATEGORY PAGES ===
    "c1": ("Ct: Soporte Técnico", "https://ve.computrabajo.com/trabajo-de-soporte-tecnico"),
    "c2": ("Ct: Analista Sistemas", "https://ve.computrabajo.com/trabajo-de-analista-de-sistemas"),
    "c3": ("Ct: Soporte TI", "https://ve.computrabajo.com/trabajo-de-soporte-ti"),
    "c4": ("Ct: Ofertas en Monagas", "https://ve.computrabajo.com/trabajo-de-analista-de-sistemas-en-monagas"),
    "c5": ("Ct: Soporte Técnico en Monagas", "https://ve.computrabajo.com/trabajo-de-soporte-tecnico-en-monagas"),

    # === INDEED ===
    "i1": ("Indeed: Soporte Tecnico Venezuela", "https://ve.indeed.com/jobs?q=soporte+tecnico&l=Venezuela"),
    "i2": ("Indeed: Analista Sistemas Venezuela", "https://ve.indeed.com/jobs?q=analista+sistemas&l=Venezuela"),
}

print("\n" + "=" * 70)
print("  ABRIR EMPLEOS EN NAVEGADOR")
print("=" * 70)
print()
print("  LINKS DIRECTOS:")
print("  " + "-" * 66)

for key, (title, url) in sorted(jobs.items()):
    print(f"  [{key}] {title}")
    print(f"       {url}")
    print()

print()

if len(sys.argv) > 1:
    choices = sys.argv[1:]
    for choice in choices:
        if choice in jobs:
            title, url = jobs[choice]
            print(f"  Abriendo [{choice}]: {title}")
            webbrowser.open(url)
        elif choice == "todos":
            for key in ["2", "4", "5", "3", "1", "l2", "l1", "c3", "c1"]:
                if key in jobs:
                    title, url = jobs[key]
                    print(f"  Abriendo: {title}")
                    webbrowser.open(url)
else:
    print("  Uso: python abrir_empleos.py <opcion1> <opcion2> ...")
    print("  Ej: python abrir_empleos.py 2 4 5 l1 l2 c3")
    print("  O:  python abrir_empleos.py todos")
