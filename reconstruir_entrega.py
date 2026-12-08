#!/usr/bin/env python3
"""Regenera los materiales de clase desde el código y evidencias originales.
Requiere herramientas de desarrollo (no necesarias para ejecutar APOLO):
Go, LibreOffice, ffmpeg, Python con playwright, python-pptx, python-docx, reportlab y Pillow.
No llama a Ollama ni modifica trazas históricas.
"""
import argparse
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
NAMES = {
    "Intake": "Recepción", "Contract Analyst": "Análisis contractual",
    "Risk Analyst": "Análisis de riesgos", "Legal Research": "Consulta jurídica",
    "Contract Drafting": "Redacción contractual", "Quality Control": "Control de calidad",
}

def translated(text):
    for old, new in NAMES.items():
        text = text.replace(old, new).replace(old.upper(), new.upper())
    return text

def run(*args):
    subprocess.run(args, cwd=ROOT, check=True)

def translate_office(path):
    # Replace labels only, preserving slide structure, links, fonts and unrelated content.
    tmp = path.with_suffix(path.suffix + ".tmp")
    with ZipFile(path) as src, ZipFile(tmp, "w") as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if info.filename.endswith(".xml") and info.filename.startswith(("ppt/slides/", "ppt/notesSlides/", "word/")):
                data = translated(data.decode("utf-8")).encode("utf-8")
            dst.writestr(info, data)
    tmp.replace(path)

def update_slides():
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    from PIL import Image, ImageOps
    path = ROOT / "Presentacion_Apolo_Law_Firm.pptx"
    translate_office(path)
    pres = Presentation(path)
    assert len(pres.slides) == 14
    # Replace the screenshot on the demo slide; keep its original size/position.
    slide = pres.slides[9]
    pictures = [s for s in slide.shapes if s.shape_type == MSO_SHAPE_TYPE.PICTURE]
    if pictures:
        pic = max(pictures, key=lambda s: s.width * s.height)
        from io import BytesIO
        image = Image.open(ROOT / "capturas_video/02_agente.png").convert("RGB")
        image = ImageOps.pad(image, pic.image.size, color="#F5F6FB")
        stream = BytesIO()
        image.save(stream, format="PNG")
        stream.seek(0)
        _, rid = slide.part.get_or_add_image_part(stream)
        pic._pic.blipFill.blip.embed = rid
    pres.save(path)
    # Verify the names remain visible in the editable deck.
    pres = Presentation(path)
    texts = "\n".join(s.text for slide in pres.slides for s in slide.shapes if s.has_text_frame)
    assert all(n in texts for n in NAMES.values())
    assert not any(n in texts for n in NAMES)
    translate_office(ROOT / "Memoria_Apolo_Law_Firm.docx")
    with tempfile.TemporaryDirectory() as tmp:
        for src in (path, ROOT / "Memoria_Apolo_Law_Firm.docx"):
            run("libreoffice", "-env:UserInstallation=file://" + tmp + "/profile",
                "--headless", "--convert-to", "pdf", "--outdir", tmp, str(src))
            pdf = Path(tmp) / (src.stem + ".pdf")
            assert pdf.stat().st_size > 10000
            shutil.copyfile(pdf, ROOT / pdf.name)

def video():
    import json
    from pathlib import Path
    frames = sorted((ROOT / "capturas_video").glob("*.png"))
    assert len(frames) == 10, frames
    durations = [6, 6, 7, 7, 7, 7, 7, 7, 8, 8]
    assert sum(durations) == 70
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        for i, (frame, duration) in enumerate(zip(frames, durations)):
            run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-loop", "1", "-i", str(frame), "-t", str(duration), "-r", "25",
                "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x0B0C2A,format=yuv420p",
                "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "24", str(td / f"{i:02}.mp4"))
        (td / "concat.txt").write_text("".join(f"file '{i:02}.mp4'\n" for i in range(len(frames))), encoding="utf-8")
        run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
            "-i", str(td / "concat.txt"), "-c", "copy", "-movflags", "+faststart", str(ROOT / "Demo_APOLO.mp4"))
    run("ffmpeg", "-v", "error", "-i", str(ROOT / "Demo_APOLO.mp4"), "-f", "null", "-")
    meta = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_format", "-of", "json", str(ROOT / "Demo_APOLO.mp4")]))
    assert abs(float(meta["format"]["duration"]) - 70) < 0.3

def guide():
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from xml.sax.saxutils import escape
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle("GuideTitle", fontName="Helvetica-Bold", fontSize=23, leading=27, textColor=colors.HexColor("#0B0C2A"), spaceAfter=12))
    styles.add(ParagraphStyle("GuideHead", fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=colors.HexColor("#4051FF"), spaceBefore=12, spaceAfter=6))
    styles.add(ParagraphStyle("GuideText", fontSize=10.5, leading=15, textColor=colors.HexColor("#0B0C2A"), spaceAfter=7))
    styles.add(ParagraphStyle("GuideCell", fontSize=9, leading=12, textColor=colors.HexColor("#0B0C2A")))
    def clean(s):
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        return escape(s).replace("**", "").replace("→", " > ")
    def p(s, style="GuideText"):
        return Paragraph(clean(s), styles[style])
    story, table = [], []
    def flush():
        if not table:
            return
        t = Table([[p(x, "GuideCell") for x in row] for row in table], colWidths=[88, 98, 147, 140], repeatRows=1, hAlign="LEFT")
        t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#ECEEFF")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("LINEBELOW", (0,0), (-1,-1), .5, colors.HexColor("#E3E6FF")), ("TOPPADDING", (0,0), (-1,-1), 7), ("BOTTOMPADDING", (0,0), (-1,-1), 7)]))
        story.extend([t, Spacer(1,8)])
        table.clear()
    for line in (ROOT / "docs/GUIA_CLASE.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            cells = [x.strip() for x in line.strip("|").split("|")]
            if not all(re.fullmatch(r"[-:]+", x) for x in cells):
                table.append(cells)
            continue
        flush()
        if line.startswith("# "): story.append(p(line[2:], "GuideTitle"))
        elif line.startswith("## "): story.append(p(line[3:], "GuideHead"))
        elif line: story.append(p(line))
    flush()
    SimpleDocTemplate(str(ROOT / "docs/Guia_del_equipo.pdf"), pagesize=A4, rightMargin=55, leftMargin=55, topMargin=46, bottomMargin=46, title="APOLO LAW FIRM — Guía de clase").build(story)

def packages():
    from empaquetar_mac import build as build_mac
    from launcher.compilar import build as build_windows, APP
    build_mac(ROOT / "descargables/APOLO_Mac.zip")
    path = ROOT / "descargables/APOLO_Windows.zip"
    with tempfile.TemporaryDirectory() as tmp:
        exe = build_windows(Path(tmp) / "APOLO_Windows.exe", "windows", "amd64").read_bytes()
        target = Path(tmp) / "windows.zip"
        with ZipFile(path) as old, ZipFile(target, "w", ZIP_DEFLATED, compresslevel=9) as new:
            for info in old.infolist():
                name = info.filename
                if name == "APOLO_Windows.exe": data = exe
                elif name == "SHA256_Windows.txt": data = (hashlib.sha256(exe).hexdigest() + "  APOLO_Windows.exe\n").encode()
                elif name.startswith("fuente/app/") and name.removeprefix("fuente/app/") in APP: data = (ROOT / name.removeprefix("fuente/app/")).read_bytes()
                else: data = old.read(name)
                new.writestr(info, data)
        shutil.copyfile(target, path)
    academic_package()

def academic_package():
    materials = [
        "Presentacion_Apolo_Law_Firm.pptx", "Presentacion_Apolo_Law_Firm.pdf",
        "Memoria_Apolo_Law_Firm.docx", "Memoria_Apolo_Law_Firm.pdf", "Demo_APOLO.mp4",
        "Demostracion_interactiva.html", "Instrucciones_agentes.txt", "esquemas_agentes.json",
        "docs/GUIA_CLASE.md", "docs/Guia_del_equipo.pdf", "docs/COTEJO_NHAD.md",
        "docs/VALIDACION.md", "docs/ESTADO_ENTREGA.md", "README.md",
        "evidencias/historico/inferencia_48112277383.json",
        "EMPEZAR_AQUI.txt", "LEEME_MAC.txt", "docs/COMANDOS_WINDOWS.txt",
        "CASO_CLASE_AL032.json", "Caso_AL-026.json", "docs/RESOLUCION_REFERENCIA_AL026.md",
        "descargables/APOLO_Mac.zip", "descargables/APOLO_Windows.zip",
    ]
    target = ROOT / "descargables/Entrega_Academica_APOLO.zip"
    frames = sorted((ROOT / "capturas_video").glob("*.png"))
    if frames:
        assert len(frames) == 10, "Capturas incompletas"
        captures = {"capturas/" + frame.name: frame.read_bytes() for frame in frames}
    else:
        with ZipFile(target) as old:
            captures = {name: old.read(name) for name in old.namelist()
                        if name.startswith("capturas/") and name.endswith(".png")}
        assert len(captures) == 10, "El ZIP anterior no contiene las diez capturas"
    tmp = target.with_suffix(".tmp")
    with ZipFile(tmp, "w", ZIP_DEFLATED, compresslevel=6) as z:
        for name in materials:
            z.write(ROOT / name, name)
        for name, data in sorted(captures.items()):
            z.writestr(name, data)
    with ZipFile(tmp) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == set(materials) | set(captures)
    tmp.replace(target)

def manifest():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    files = set(x for x in tracked if x and x != "MANIFIESTO_SHA256.txt")
    files.add("descargables/Entrega_Academica_APOLO.zip")
    (ROOT / "MANIFIESTO_SHA256.txt").write_text("".join(
        f"{hashlib.sha256((ROOT / p).read_bytes()).hexdigest()}  {p}\n"
        for p in sorted(files) if (ROOT / p).is_file()
    ), encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--solo-zip", action="store_true", help="Sin cambiar vídeo, presentación ni ejecutables")
    group.add_argument("--solo-software", action="store_true", help="Actualizar los instaladores y el ZIP, sin cambiar presentación ni vídeo")
    args = parser.parse_args()
    if args.solo_zip:
        academic_package()
    elif args.solo_software:
        packages()
    else:
        run("python", "capturar_video.py")
        update_slides()
        guide()
        video()
        packages()
    manifest()
    run("python", "test_paquetes.py")
    print("Paquete verificado; revisar visualmente los materiales antes de entregar.")
