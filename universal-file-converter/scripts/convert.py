#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""universal-file-converter 转换引擎（本地离线，只读输入，不改输入文件）。
退出码：0=全部成功 1=存在失败 2=参数/路径不支持或被拒绝。"""
import argparse, csv, io, json, os, re, shutil, sqlite3, sys, tarfile, time, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

REPORT = []

def log(status, path, detail=""):
    REPORT.append((status, str(path), detail))
    print("[%s] %s %s" % (status, path, detail))

def opt(name):
    try:
        return __import__(name)
    except Exception:
        return None

# ---------- 依赖探测 ----------
PYMUPDF = opt("pymupdf") or opt("fitz")
PIL = opt("PIL")
PSDTOOLS = opt("psd_tools")
FONTTOOLS = opt("fontTools")
PYSH_P = opt("shapefile")  # pyshp
STRIPTF = opt("striprtf")
DOCX = opt("docx")
OPENPYXL = opt("openpyxl")
PPTX = opt("pptx")
YAML = opt("yaml")
TNEF = opt("tnefparse")
EXTRACTMSG = opt("extract_msg")
PY7ZR = opt("py7zr")
HEIF = opt("pillow_heif")

IMG_FMTS = {"png", "jpg", "jpeg", "webp", "bmp", "tif", "tiff", "gif", "ico", "tga", "pcx"}
PDF_SYNC_FMTS = {"pdf", "png", "jpg", "jpeg", "webp", "tiff", "txt", "md", "html", "pptx"}
DATA_FMTS = {"json", "csv", "yaml", "xml", "toml", "md"}
SUB_FMTS = {"srt", "vtt", "ass", "txt"}
FONT_FMTS = {"ttf", "otf", "woff", "woff2"}
ENCODINGS = {"utf-8", "gbk", "big5", "gb18030"}
MEDIA_EXT = {".mp4", ".mov", ".avi", ".mkv", ".webm", ".wmv", ".flv", ".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac"}
ONLINE_EXT = {".gsp", ".wps", ".et"}
REFUSE_PAIRS = {("png", "svg"), ("jpg", "svg"), ("jpeg", "svg"), ("webp", "svg"), ("bmp", "svg"), ("gif", "svg")}
REFUSE_EXT = {".dwg", ".dng", ".cr2", ".nef", ".arw", ".raf"}

def ffmpeg_ok():
    return shutil.which("ffmpeg") is not None

def ensure_out(p):
    p = Path(p); p.mkdir(parents=True, exist_ok=True); return p

def write_report(out_dir):
    p = Path(out_dir) / "converted_report.csv"
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["status", "input", "detail"])
        for r in REPORT: w.writerow(r)

# ---------- 图片 ----------
def conv_image(src, to, out_dir, dpi=None):
    if not PIL: return log("DEGRADED", src, "缺少 Pillow（pip install pillow）")
    from PIL import Image
    if HEIF: HEIF.register_heif_opener()
    im = Image.open(src)
    fmt = "JPEG" if to in ("jpg", "jpeg") else to.upper()
    if fmt == "JPEG" and im.mode in ("RGBA", "P", "LA"):
        im = im.convert("RGB")
    if fmt == "ICO":
        im.save(ensure_out(out_dir) / (Path(src).stem + ".ico"), sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])
    else:
        kwargs = {"quality": 92} if fmt in ("JPEG", "WEBP") else {}
        im.save(ensure_out(out_dir) / (Path(src).stem + "." + to), **kwargs)
    log("OK", src, "-> " + to)

def images_to_pdf(srcs, out_dir):
    if not PIL: return log("DEGRADED", srcs, "缺少 Pillow")
    from PIL import Image
    ims = [Image.open(s).convert("RGB") for s in srcs]
    if not ims: return log("FAIL", srcs, "无有效图片")
    dest = ensure_out(out_dir) / "merged.pdf"
    ims[0].save(dest, "PDF", save_all=True, append_images=ims[1:])
    log("OK", srcs, "-> " + str(dest))

# ---------- PDF / AI ----------
def conv_pdf(src, to, out_dir, dpi=150, pages=None):
    if not PYMUPDF: return log("DEGRADED", src, "缺少 pymupdf（pip install pymupdf）")
    import pymupdf
    doc = pymupdf.open(src)
    rng = parse_pages(pages, doc.page_count)
    out = ensure_out(out_dir)
    if to in ("png", "jpg", "jpeg", "webp", "tiff"):
        for i in rng:
            pix = doc[i].get_pixmap(dpi=dpi)
            name = "%s_p%02d.%s" % (Path(src).stem, i + 1, "jpg" if to == "jpeg" else to)
            pix.save(out / name)
        log("OK", src, "-> %d page images" % len(rng))
    elif to == "txt":
        text = "\n\n--- 第 %d 页 ---\n\n"
        parts = [text % (i+1) + doc[i].get_text() for i in rng]
        (out / (Path(src).stem + ".txt")).write_text("".join(parts), encoding="utf-8")
        log("OK", src, "-> txt")
    elif to == "md":
        parts = ["## 第 %d 页\n\n%s" % (i+1, doc[i].get_text()) for i in rng]
        (out / (Path(src).stem + ".md")).write_text("\n\n".join(parts), encoding="utf-8")
        log("OK", src, "-> md")
    elif to == "html":
        parts = ["<h2>第 %d 页</h2><pre style='white-space:pre-wrap'>%s</pre>" % (i+1, doc[i].get_text()) for i in rng]
        (out / (Path(src).stem + ".html")).write_text("<html><meta charset='utf-8'><body>%s</body></html>" % "".join(parts), encoding="utf-8")
        log("OK", src, "-> html")
    elif to == "pptx":
        if not PPTX: return log("DEGRADED", src, "缺少 python-pptx（pip install python-pptx）")
        from pptx import Presentation
        from pptx.util import Emu
        prs = Presentation(); prs.slide_width = Emu(12192000); prs.slide_height = Emu(6858000)
        blank = prs.slide_layouts[6]
        for i in rng:
            pix = doc[i].get_pixmap(dpi=200)
            img = out / ("_tmp_%d.png" % i); pix.save(img)
            slide = prs.slides.add_slide(blank)
            slide.shapes.add_picture(str(img), 0, 0, width=prs.slide_width, height=prs.slide_height)
            img.unlink()
        prs.save(out / (Path(src).stem + ".pptx"))
        log("OK", src, "-> pptx")
    elif to == "pdf":
        log("SKIP", src, "pdf->pdf 无意义，如需合并请输入多个文件")
    else:
        log("REFUSED", src, "pdf 不支持转 " + to)

def parse_pages(spec, count):
    if not spec: return range(count)
    rng = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-"); rng += list(range(int(a)-1, min(int(b), count)))
        else:
            rng.append(int(part)-1)
    return [i for i in rng if 0 <= i < count]

def merge_pdfs(srcs, out_dir):
    if not PYMUPDF: return log("DEGRADED", srcs, "缺少 pymupdf")
    import pymupdf
    dest = pymupdf.open()
    for s in srcs: dest.insert_pdf(pymupdf.open(s))
    out = ensure_out(out_dir) / "merged.pdf"; dest.save(str(out)); dest.close()
    log("OK", srcs, "-> " + str(out))

def split_pdf(src, out_dir):
    if not PYMUPDF: return log("DEGRADED", src, "缺少 pymupdf")
    import pymupdf
    doc = pymupdf.open(src); out = ensure_out(out_dir)
    for i in range(doc.page_count):
        one = pymupdf.open(); one.insert_pdf(doc, from_page=i, to_page=i)
        one.save(str(out / ("%s_p%02d.pdf" % (Path(src).stem, i+1))))
    log("OK", src, "-> %d 个单页 PDF" % doc.page_count)

# ---------- 渲染（md/html → pdf/png，Playwright 本地） ----------
def render_html(src, to, out_dir):
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        return log("DEGRADED", src, "缺少 playwright（pip install playwright && playwright install chromium）")
    text = Path(src).read_text(encoding="utf-8", errors="ignore")
    if Path(src).suffix.lower() == ".md":
        try:
            import markdown as _md
            body = _md.markdown(text)
        except Exception:
            body = "<pre style='white-space:pre-wrap'>%s</pre>" % text
        text = "<html><meta charset='utf-8'><body style='font-family:sans-serif;max-width:760px;margin:32px auto'>%s</body></html>" % body
    out = ensure_out(out_dir)
    browser = None
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(channel="chrome")  # 优先系统 Chrome，免下载
        except Exception:
            browser = pw.chromium.launch()  # 回退内置 chromium
        pg = browser.new_page(); pg.set_content(text, wait_until="load")
        if to == "pdf":
            pg.pdf(path=str(out / (Path(src).stem + ".pdf")), format="A4")
        else:
            pg.screenshot(path=str(out / (Path(src).stem + ".png")), full_page=True)
        browser.close()
    log("OK", src, "-> " + to)

# ---------- Office ----------
def conv_docx(src, to, out_dir):
    if not DOCX: return log("DEGRADED", src, "缺少 python-docx")
    import docx
    d = docx.Document(src)
    paras = [p.text for p in d.paragraphs]
    if to == "txt":
        (ensure_out(out_dir) / (Path(src).stem + ".txt")).write_text("\n".join(paras), encoding="utf-8")
    elif to == "md":
        body = "\n\n".join((("# " + p) if i == 0 and p else p) for i, p in enumerate(paras))
        (ensure_out(out_dir) / (Path(src).stem + ".md")).write_text(body, encoding="utf-8")
    elif to == "html":
        body = "".join("<p>%s</p>" % escape(p) for p in paras)
        (ensure_out(out_dir) / (Path(src).stem + ".html")).write_text("<html><meta charset='utf-8'><body>%s</body></html>" % body, encoding="utf-8")
    else:
        return log("REFUSED", src, "docx 内容提取支持 txt/md/html；docx→pdf 版式转换需 LibreOffice（B 级）")
    log("OK", src, "-> " + to)

def conv_xlsx(src, to, out_dir):
    if not OPENPYXL: return log("DEGRADED", src, "缺少 openpyxl")
    import openpyxl
    wb = openpyxl.load_workbook(src, data_only=True)
    out = ensure_out(out_dir)
    if to == "csv":
        for ws in wb.worksheets:
            name = ws.title if len(wb.worksheets) > 1 else None
            fn = ("%s_%s.csv" % (Path(src).stem, name)) if name else (Path(src).stem + ".csv")
            with open(out / fn, "w", newline="", encoding="utf-8-sig") as f:
                csv.writer(f).writerows(ws.iter_rows(values_only=True))
    elif to == "json":
        data = {}
        for ws in wb.worksheets:
            data[ws.title] = [list(r) for r in ws.iter_rows(values_only=True)]
        (out / (Path(src).stem + ".json")).write_text(json.dumps(data, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    elif to == "md":
        lines = []
        for ws in wb.worksheets:
            lines.append("## %s" % ws.title)
            rows = list(ws.iter_rows(values_only=True))
            if rows:
                lines.append("| " + " | ".join(str(c) if c is not None else "" for c in rows[0]) + " |")
                lines.append("|" + "---|" * len(rows[0]))
                for r in rows[1:]:
                    lines.append("| " + " | ".join(str(c) if c is not None else "" for c in r) + " |")
        (out / (Path(src).stem + ".md")).write_text("\n".join(lines), encoding="utf-8")
    else:
        return log("REFUSED", src, "xlsx 支持 csv/json/md；xlsx→pdf 请用 --to pdf 走表格渲染（A 级）或 LibreOffice（B 级）")
    log("OK", src, "-> " + to)

def conv_pptx(src, to, out_dir):
    out = ensure_out(out_dir)
    if to in ("txt", "md"):
        if not PPTX: return log("DEGRADED", src, "缺少 python-pptx")
        from pptx import Presentation
        prs = Presentation(src); parts = []
        for n, slide in enumerate(prs.slides, 1):
            texts = [sh.text_frame.text for sh in slide.shapes if sh.has_text_frame]
            parts.append(("## 第 %d 页\n\n%s" if to == "md" else "--- 第 %d 页 ---\n%s") % (n, "\n".join(texts)))
        (out / (Path(src).stem + "." + to)).write_text("\n\n".join(parts), encoding="utf-8")
        log("OK", src, "-> " + to)
    elif to == "images":
        n = 0
        with zipfile.ZipFile(src) as z:
            for info in z.infolist():
                if info.filename.startswith("ppt/media/"):
                    (out / Path(info.filename).name).write_bytes(z.read(info.filename)); n += 1
        log("OK", src, "-> 提取 %d 张媒体文件" % n)
    else:
        log("REFUSED", src, "pptx 支持 txt/md/images；pptx→pdf 版式转换需 LibreOffice（B 级）")

def iwork_to_pdf(src, out_dir):
    with zipfile.ZipFile(src) as z:
        cand = [n for n in z.namelist() if "preview" in n.lower() and n.lower().endswith(".pdf")]
        if not cand:
            return log("FAIL", src, "未找到内嵌预览 PDF（文件未在 Apple 设备保存过预览）")
        data = z.read(cand[0])
        (ensure_out(out_dir) / (Path(src).stem + ".pdf")).write_bytes(data)
    log("OK", src, "-> pdf（内嵌预览提取）")

# ---------- 数据 ----------
def read_table(path):
    ext = Path(path).suffix.lower()
    if ext == ".csv":
        with open(path, encoding="utf-8-sig", errors="ignore") as f:
            rows = list(csv.reader(f))
        return rows[0] if rows else [], rows[1:]
    if ext == ".json":
        obj = json.loads(Path(path).read_text(encoding="utf-8", errors="ignore"))
        if isinstance(obj, list) and obj and isinstance(obj[0], dict):
            head = list(obj[0].keys())
            return head, [[r.get(k, "") for k in head] for r in obj]
        return None, obj
    raise ValueError("不支持源格式 " + ext)

def conv_data(src, to, out_dir):
    ext = Path(src).suffix.lower(); out = ensure_out(out_dir); stem = Path(src).stem
    if ext == ".sqlite" or ext == ".db":
        con = sqlite3.connect(src); tables = [r[0] for r in con.execute("select name from sqlite_master where type='table'")]
        if to == "csv":
            for t in tables:
                rows = con.execute("select * from %s" % t).fetchall()
                with open(out / ("%s_%s.csv" % (stem, t)), "w", newline="", encoding="utf-8-sig") as f:
                    w = csv.writer(f); w.writerow([d[0] for d in con.execute("select * from %s limit 0" % t).description]); w.writerows(rows)
        elif to == "json":
            data = {}
            for t in tables:
                cur = con.execute("select * from %s" % t)
                data[t] = [dict(zip([d[0] for d in cur.description], r)) for r in cur.fetchall()]
            (out / (stem + ".json")).write_text(json.dumps(data, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
        else:
            return log("REFUSED", src, "sqlite 支持 csv/json")
        log("OK", src, "-> " + to)
        return
    if ext == ".json":
        obj = json.loads(Path(src).read_text(encoding="utf-8", errors="ignore"))
        if to == "csv":
            head, rows = read_table(src)
            if head is None: return log("FAIL", src, "JSON 非对象数组，无法转 CSV")
            with open(out / (stem + ".csv"), "w", newline="", encoding="utf-8-sig") as f:
                w = csv.writer(f); w.writerow(head); w.writerows(rows)
        elif to == "yaml":
            if not YAML: return log("DEGRADED", src, "缺少 pyyaml")
            (out / (stem + ".yaml")).write_text(YAML.safe_dump(obj, allow_unicode=True, sort_keys=False), encoding="utf-8")
        elif to == "xml":
            def build(o, tag="root"):
                if isinstance(o, dict):
                    return "".join(build(v, k) for k, v in o.items())
                if isinstance(o, list):
                    return "".join(build(v, "item") for v in o)
                return "<%s>%s</%s>" % (tag, escape(str(o)), tag)
            (out / (stem + ".xml")).write_text("<?xml version='1.0' encoding='utf-8'?>%s" % build(obj), encoding="utf-8")
        elif to == "md":
            head, rows = read_table(src)
            if head:
                lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
                lines += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
                (out / (stem + ".md")).write_text("\n".join(lines), encoding="utf-8")
            else:
                (out / (stem + ".md")).write_text("```json\n%s\n```" % json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
        elif to == "toml":
            def dump(o, ind=0):
                out_l = []
                if isinstance(o, dict):
                    for k, v in o.items():
                        if isinstance(v, (dict, list)): out_l.append("[%s]\n%s" % (k, dump(v)))
                        else: out_l.append("%s = %s" % (k, json.dumps(v, ensure_ascii=False)))
                return "\n".join(out_l)
            (out / (stem + ".toml")).write_text(dump(obj) or "\n".join("%s = %s" % (k, json.dumps(v, ensure_ascii=False)) for k, v in obj.items()), encoding="utf-8")
        elif to == "txt":
            (out / (stem + ".txt")).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
        else: return log("REFUSED", src, "json 支持 csv/yaml/xml/toml/md/txt")
        return log("OK", src, "-> " + to)
    if ext == ".csv":
        head, rows = read_table(src)
        if to == "json":
            objs = [dict(zip(head, r)) for r in rows]
            (out / (stem + ".json")).write_text(json.dumps(objs, ensure_ascii=False, indent=1), encoding="utf-8")
        elif to in ("yaml",):
            if not YAML: return log("DEGRADED", src, "缺少 pyyaml")
            (out / (stem + ".yaml")).write_text(YAML.safe_dump([dict(zip(head, r)) for r in rows], allow_unicode=True, sort_keys=False), encoding="utf-8")
        elif to == "md":
            lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
            lines += ["| " + " | ".join(r) + " |" for r in rows]
            (out / (stem + ".md")).write_text("\n".join(lines), encoding="utf-8")
        elif to == "xml":
            body = "".join("<row>%s</row>" % "".join("<%s>%s</%s>" % (escape(h), escape(v), escape(h)) for h, v in zip(head, r)) for r in rows)
            (out / (stem + ".xml")).write_text("<?xml version='1.0' encoding='utf-8'?><data>%s</data>" % body, encoding="utf-8")
        else: return log("REFUSED", src, "csv 支持 json/yaml/md/xml")
        return log("OK", src, "-> " + to)
    if ext in (".yaml", ".yml") and YAML:
        obj = YAML.safe_load(Path(src).read_text(encoding="utf-8", errors="ignore"))
        if to == "json": (out / (stem + ".json")).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
        elif to == "csv":
            head, rows = read_table_from_obj(obj)
            if head is None: return log("FAIL", src, "yaml 结构无法转表格")
            with open(out / (stem + ".csv"), "w", newline="", encoding="utf-8-sig") as f:
                w = csv.writer(f); w.writerow(head); w.writerows(rows)
        else: return log("REFUSED", src, "yaml 支持 json/csv")
        return log("OK", src, "-> " + to)
    if ext == ".xml":
        root = ET.parse(src).getroot()
        def to_obj(e):
            kids = list(e)
            if not kids: return e.text or ""
            return {k.tag: to_obj(k) for k in kids}
        obj = to_obj(root)
        if to == "json": (out / (stem + ".json")).write_text(json.dumps({root.tag: obj}, ensure_ascii=False, indent=1), encoding="utf-8")
        else: return log("REFUSED", src, "xml 支持 json")
        return log("OK", src, "-> " + to)
    if ext == ".toml":
        try: import tomllib
        except Exception: return log("DEGRADED", src, "需要 Python 3.11+（tomllib）")
        obj = tomllib.loads(Path(src).read_text(encoding="utf-8", errors="ignore"))
        if to == "json": (out / (stem + ".json")).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
        else: return log("REFUSED", src, "toml 支持 json")
        return log("OK", src, "-> " + to)
    log("REFUSED", src, "%s -> %s 未收录" % (ext, to))

def read_table_from_obj(obj):
    if isinstance(obj, list) and obj and isinstance(obj[0], dict):
        head = list(obj[0].keys()); return head, [[str(r.get(k, "")) for k in head] for r in obj]
    return None, None

# ---------- 字幕 ----------
SRT_TIME = re.compile(r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})")

def parse_subs(src):
    ext = Path(src).suffix.lower(); text = Path(src).read_text(encoding="utf-8", errors="ignore")
    cues = []
    if ext == ".srt":
        blocks = re.split(r"\n\s*\n", text.strip())
        for b in blocks:
            lines = b.strip().splitlines()
            if len(lines) >= 3 and "-->" in lines[1]:
                a, t = lines[1].split("-->"); cues.append((a.strip(), t.strip(), "\n".join(lines[2:])))
    elif ext == ".vtt":
        blocks = re.split(r"\n\s*\n", text.strip())
        for b in blocks:
            lines = b.strip().splitlines()
            for i, l in enumerate(lines):
                if "-->" in l:
                    cues.append((l.split("-->")[0].strip(), l.split("-->")[1].strip(), "\n".join(lines[i+1:]))); break
    elif ext == ".ass":
        for l in text.splitlines():
            if l.startswith("Dialogue:"):
                p = l.split(",", 9); cues.append((p[1] + ":00", p[2] + ":00", p[9]))
    return cues

def conv_sub(src, to, out_dir):
    cues = parse_subs(src); out = ensure_out(out_dir); stem = Path(src).stem
    if not cues: return log("FAIL", src, "未解析到字幕内容")
    if to == "txt":
        (out / (stem + ".txt")).write_text("\n".join(c[2] for c in cues), encoding="utf-8")
    elif to == "srt":
        body = "".join("%d\n%s --> %s\n%s\n\n" % (i+1, a.replace(".", ","), t.replace(".", ","), x) for i, (a, t, x) in enumerate(cues))
        (out / (stem + ".srt")).write_text(body, encoding="utf-8")
    elif to == "vtt":
        body = "WEBVTT\n\n" + "".join("%s --> %s\n%s\n\n" % (a.replace(",", "."), t.replace(",", "."), x) for a, t, x in cues)
        (out / (stem + ".vtt")).write_text(body, encoding="utf-8")
    elif to == "ass":
        body = "[Script Info]\nScriptType: v4.00+\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour\nStyle: Default,Microsoft YaHei,54,&H00FFFFFF\n\n[Events]\nFormat: Layer, Start, End, Text\n"
        body += "".join("Dialogue: 0,%s,%s,%s\n" % (a.replace(",", "."), t.replace(",", "."), x.replace("\n", "\\N")) for a, t, x in cues)
        (out / (stem + ".ass")).write_text(body, encoding="utf-8")
    else: return log("REFUSED", src, "字幕支持 srt/vtt/ass/txt")
    log("OK", src, "-> " + to)

# ---------- GIS ----------
def conv_gis(src, to, out_dir):
    ext = Path(src).suffix.lower(); out = ensure_out(out_dir); stem = Path(src).stem
    feats = []
    NS = {"gpx": "http://www.topografix.com/GPX/1/1", "kml": "http://www.opengis.net/kml/2.2"}
    try:
        if ext == ".gpx":
            root = ET.parse(src).getroot()
            for trk in root.findall(".//gpx:trk", NS):
                for seg in trk.findall(".//gpx:trkseg", NS):
                    coords = [[float(p.get("lon")), float(p.get("lat"))] for p in seg.findall("gpx:trkpt", NS)]
                    feats.append({"type": "Feature", "properties": {"name": (trk.findtext("gpx:name", "", NS) or "")}, "geometry": {"type": "LineString", "coordinates": coords}})
            for wpt in root.findall(".//gpx:wpt", NS):
                feats.append({"type": "Feature", "properties": {"name": wpt.findtext("gpx:name", "", NS) or ""}, "geometry": {"type": "Point", "coordinates": [float(wpt.get("lon")), float(wpt.get("lat"))]}})
        elif ext == ".kml":
            root = ET.parse(src).getroot()
            for pm in root.findall(".//kml:Placemark", NS):
                txt = pm.findtext(".//kml:coordinates", "", NS)
                for line in txt.split():
                    pts = [[float(x) for x in c.split(",")[:2]] for c in line.strip().split() if c]
                    if len(pts) == 1:
                        feats.append({"type": "Feature", "properties": {"name": pm.findtext("kml:name", "", NS) or ""}, "geometry": {"type": "Point", "coordinates": pts[0]}})
                    elif pts:
                        feats.append({"type": "Feature", "properties": {"name": pm.findtext("kml:name", "", NS) or ""}, "geometry": {"type": "LineString", "coordinates": pts}})
        elif ext == ".shp":
            if not PYSH_P: return log("DEGRADED", src, "缺少 pyshp（pip install pyshp）")
            sf = PYSH_P.Reader(src)
            for sr, shp in zip(sf.iterShapes(), sf.iterRecords()):
                g = {"Point": "Point", "PolyLine": "LineString", "Polygon": "Polygon"}.get(sr.shapeTypeName, "Point")
                coords = list(sr.points) if g != "Polygon" else [list(sr.points[0])]
                feats.append({"type": "Feature", "properties": dict(zip([f[0] for f in sf.fields[1:]], shp)), "geometry": {"type": g, "coordinates": coords}})
        else:
            return log("REFUSED", src, "GIS 支持 gpx/kml/shp")
    except Exception as e:
        return log("FAIL", src, "解析失败：%s" % e)
    fc = json.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False)
    if to == "geojson": (out / (stem + ".geojson")).write_text(fc, encoding="utf-8")
    elif to == "csv":
        with open(out / (stem + ".csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f); w.writerow(["type", "name", "coordinates"])
            for ft in feats: w.writerow([ft["geometry"]["type"], ft["properties"].get("name", ""), json.dumps(ft["geometry"]["coordinates"])])
    elif to == "json": (out / (stem + ".json")).write_text(fc, encoding="utf-8")
    else: return log("REFUSED", src, "GIS 支持 geojson/csv/json")
    log("OK", src, "-> %s（%d 个要素）" % (to, len(feats)))

# ---------- 日历/通讯录/邮件 ----------
def conv_vcf(src, to, out_dir):
    text = Path(src).read_text(encoding="utf-8", errors="ignore")
    cards, cur = [], None
    for line in text.splitlines():
        line = line.strip()
        if line.upper() == "BEGIN:VCARD": cur = {}
        elif line.upper() == "END:VCARD" and cur is not None: cards.append(cur); cur = None
        elif cur is not None and ":" in line:
            k, v = line.split(":", 1); cur[k.split(";")[0].upper()] = v
    out = ensure_out(out_dir); stem = Path(src).stem
    if to == "csv":
        with open(out / (stem + ".csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f); w.writerow(["姓名", "电话", "邮箱", "组织"])
            for c in cards: w.writerow([c.get("FN", ""), c.get("TEL", ""), c.get("EMAIL", ""), c.get("ORG", "")])
    elif to == "json": (out / (stem + ".json")).write_text(json.dumps(cards, ensure_ascii=False, indent=1), encoding="utf-8")
    else: return log("REFUSED", src, "vcf 支持 csv/json")
    log("OK", src, "-> %s（%d 个联系人）" % (to, len(cards)))

def conv_ics(src, to, out_dir):
    text = Path(src).read_text(encoding="utf-8", errors="ignore")
    evs, cur = [], None
    for line in text.splitlines():
        line = line.strip()
        if line == "BEGIN:VEVENT": cur = {}
        elif line == "END:VEVENT" and cur is not None: evs.append(cur); cur = None
        elif cur is not None and ":" in line:
            k, v = line.split(":", 1); cur[k.split(";")[0].upper()] = v
    out = ensure_out(out_dir); stem = Path(src).stem
    if to == "csv":
        with open(out / (stem + ".csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f); w.writerow(["主题", "开始", "结束", "地点", "描述"])
            for e in evs: w.writerow([e.get("SUMMARY", ""), e.get("DTSTART", ""), e.get("DTEND", ""), e.get("LOCATION", ""), e.get("DESCRIPTION", "")])
    elif to == "json": (out / (stem + ".json")).write_text(json.dumps(evs, ensure_ascii=False, indent=1), encoding="utf-8")
    else: return log("REFUSED", src, "ics 支持 csv/json")
    log("OK", src, "-> %s（%d 个事件）" % (to, len(evs)))

def conv_email(src, to, out_dir):
    ext = Path(src).suffix.lower(); out = ensure_out(out_dir); stem = Path(src).stem
    if ext == ".eml":
        import email
        from email import policy
        msg = email.message_from_bytes(Path(src).read_bytes(), policy=policy.default)
        body = msg.get_body(preferencelist=("plain", "html"))
        content = body.get_content() if body else ""
        info = "From: %s\nTo: %s\nSubject: %s\nDate: %s\n\n" % (msg["From"], msg["To"], msg["Subject"], msg["Date"])
        (out / (stem + ".txt")).write_text(info + content, encoding="utf-8")
        log("OK", src, "-> txt")
    elif ext == ".msg":
        if not EXTRACTMSG: return log("DEGRADED", src, "缺少 extract-msg（pip install extract-msg）")
        m = EXTRACTMSG.open(src)
        (out / (stem + ".txt")).write_text("From: %s\nSubject: %s\n\n%s" % (m.sender, m.subject, m.body), encoding="utf-8")
        log("OK", src, "-> txt")
    elif ext == ".dat":
        if not TNEF: return log("DEGRADED", src, "缺少 tnefparse（pip install tnefparse）")
        from tnefparse import TNEF
        t = TNEF(Path(src).read_bytes()); n = 0
        for a in t.attachments:
            (out / a.name).write_bytes(a.data); n += 1
        log("OK", src, "-> 提取 %d 个附件" % n)
    else:
        log("REFUSED", src, "邮件支持 eml/msg/winmail.dat")

# ---------- 字体 / 编码 / 归档 / EPUB / 其他 ----------
def conv_font(src, to, out_dir):
    if not FONTTOOLS: return log("DEGRADED", src, "缺少 fonttools（pip install fonttools）")
    from fontTools.ttLib import TTFont
    f = TTFont(src)
    if to == "woff2":
        try: f.flavor = "woff2"
        except Exception: return log("DEGRADED", src, "woff2 需要 brotli（pip install brotli）")
    else:
        f.flavor = to if to in ("woff",) else None
    f.save(ensure_out(out_dir) / (Path(src).stem + "." + to))
    log("OK", src, "-> " + to)

def conv_encoding(src, to, out_dir):
    raw = Path(src).read_bytes()
    for enc in ("utf-8-sig", "gbk", "big5", "gb18030", "utf-16"):
        try: text = raw.decode(enc); break
        except Exception: continue
    else: return log("FAIL", src, "无法识别文本编码")
    (ensure_out(out_dir) / (Path(src).stem + ".txt")).write_text(text, encoding=to)
    log("OK", src, "-> %s 编码" % to)

def conv_archive(src, to, out_dir):
    ext = Path(src).suffix.lower(); out = ensure_out(out_dir)
    if to in ("extract", "unzip"):
        if ext == ".zip":
            zipfile.ZipFile(src).extractall(out / Path(src).stem); log("OK", src, "-> 解压 zip")
        elif ext in (".tar", ".gz", ".tgz"):
            tarfile.open(src).extractall(out / Path(src).stem); log("OK", src, "-> 解压 tar/gz")
        elif ext == ".7z":
            if not PY7ZR: return log("DEGRADED", src, "缺少 py7zr（pip install py7zr）")
            PY7ZR.SevenZipFile(src).extractall(out / Path(src).stem); log("OK", src, "-> 解压 7z")
        elif ext == ".rar": return log("DEGRADED", src, "rar 需系统安装 unrar（B 级）")
        else: return log("REFUSED", src, "不支持的归档格式")
    elif to == "zip":
        with zipfile.ZipFile(out / "archived.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.write(src, Path(src).name)
        log("OK", src, "-> archived.zip")
    else: log("REFUSED", src, "归档支持 extract/zip")

def conv_epub(src, to, out_dir):
    out = ensure_out(out_dir); stem = Path(src).stem
    with zipfile.ZipFile(src) as z:
        htmls = sorted(n for n in z.namelist() if n.lower().endswith((".xhtml", ".html")))
        if to == "txt":
            parts = []
            for n in htmls:
                raw = z.read(n).decode("utf-8", errors="ignore")
                txt = re.sub(r"<[^>]+>", "\n", raw)
                txt = re.sub(r"\n{2,}", "\n", txt).strip()
                if txt: parts.append(txt)
            (out / (stem + ".txt")).write_text("\n\n".join(parts), encoding="utf-8"); log("OK", src, "-> txt")
        elif to == "html":
            (out / (stem + ".html")).write_text(z.read(htmls[0]).decode("utf-8", errors="ignore") if htmls else "", encoding="utf-8"); log("OK", src, "-> html（首章节）")
        elif to == "pdf":
            tmp = out / "_epub_tmp"; tmp.mkdir(exist_ok=True)
            first = tmp / "book.html"
            first.write_text(z.read(htmls[0]).decode("utf-8", errors="ignore") if htmls else "<html></html>", encoding="utf-8")
            render_html(first, "pdf", out); shutil.rmtree(tmp, ignore_errors=True)
            REPORT.pop(); log("OK", src, "-> pdf（首章节渲染）")
        else: log("REFUSED", src, "epub 支持 txt/html/pdf")

def conv_psd_ai(src, to, out_dir):
    ext = Path(src).suffix.lower()
    if ext == ".psd":
        if not PSDTOOLS: return log("DEGRADED", src, "缺少 psd-tools（pip install psd-tools）")
        from psd_tools import PSDImage
        psd = PSDImage.open(src)
        img = psd.composite()
        img.save(ensure_out(out_dir) / (Path(src).stem + ".png"))
        log("OK", src, "-> png")
    elif ext == ".ai":
        conv_pdf(src, to if to in ("png", "jpg", "pdf") else "png", out_dir, dpi=300)

def conv_rtf_md(src, to, out_dir):
    ext = Path(src).suffix.lower(); out = ensure_out(out_dir); stem = Path(src).stem
    if ext == ".rtf":
        text = Path(src).read_text(encoding="utf-8", errors="ignore")
        if STRIPTF: text = STRIPTF.striprtf(text)
        else: text = re.sub(r"\\[a-z]+-?\d* ?|[{\\}]", " ", text)
        (out / (stem + ".txt")).write_text(re.sub(r"\n{3,}", "\n\n", text), encoding="utf-8")
        log("OK", src, "-> txt")
    elif ext == ".md":
        render_html(src, to, out_dir)
    else:
        log("REFUSED", src, "未收录")

def escape(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

# ---------- 路由 ----------
def route_one(src, to, out_dir, args):
    ext = Path(src).suffix.lower().lstrip(".")
    tl = to.lower()
    if Path(src).suffix.lower() in REFUSE_EXT:
        return log("REFUSED", src, "CAD 原生/RAW 格式明确不支持（C 级）")
    if (ext, tl) in REFUSE_PAIRS:
        return log("REFUSED", src, "位图转矢量（如 %s→svg）为有损伪装转换，明确拒绝（C 级）" % ext)
    if Path(src).suffix.lower() in ONLINE_EXT:
        if not args.confirm_online:
            return log("REFUSED", src, "私有格式需联网转换（上传第三方服务）。确认后加 --confirm-online 由 AI 引导执行（B+ 级）")
        return log("DEGRADED", src, "联网通道需 AI 引导走浏览器自动化完成，本脚本不直接联网（B+ 级）")
    if Path(src).suffix.lower() in MEDIA_EXT:
        if not ffmpeg_ok(): return log("DEGRADED", src, "音视频转换需安装 ffmpeg 并加入 PATH（B 级）")
        return log("DEGRADED", src, "检测到 ffmpeg 可用，请由 AI 生成具体 ffmpeg 命令执行（B 级）")
    if tl in ENCODINGS:
        return conv_encoding(src, tl, out_dir)
    if tl == "extract": tl = "extract"
    if ext in IMG_FMTS or (ext == "heic" and HEIF) or ext == "heic":
        if ext == "heic" and not HEIF: return log("DEGRADED", src, "HEIC 需要 pillow-heif（pip install pillow-heif）（B 级）")
        if tl == "pdf": return images_to_pdf([src], out_dir)
        if tl in IMG_FMTS: return conv_image(src, tl, out_dir)
        return log("REFUSED", src, "图片支持互转与转 pdf，目标 %s 不支持" % tl)
    if ext in ("pdf", "ai"):
        if tl == "pdf" and False: pass
        if ext == "ai": return conv_psd_ai(src, tl, out_dir)
        return conv_pdf(src, tl, out_dir, args.dpi, args.pages)
    if ext == "psd":
        if tl in ("png", "jpg"): return conv_psd_ai(src, tl, out_dir)
        return log("REFUSED", src, "psd 支持 png/jpg")
    if ext in ("pages", "key", "numbers"):
        if tl == "pdf": return iwork_to_pdf(src, out_dir)
        return log("REFUSED", src, "iWork 支持 pdf（内嵌预览提取）")
    if ext == "docx": return conv_docx(src, tl, out_dir)
    if ext == "xlsx": return conv_xlsx(src, tl, out_dir)
    if ext == "pptx": return conv_pptx(src, tl, out_dir)
    if ext == "rtf": return conv_rtf_md(src, tl, out_dir)
    if ext == "epub": return conv_epub(src, tl, out_dir)
    if ext in ("md", "html", "htm"):
        if tl in ("pdf", "png"): return render_html(src, tl, out_dir)
        if tl == "txt": 
            text = Path(src).read_text(encoding="utf-8", errors="ignore")
            (ensure_out(out_dir) / (Path(src).stem + ".txt")).write_text(re.sub(r"<[^>]+>|[#*`>\-\[\]()]|\n{3,}", lambda m: "\n" if "\n" in m.group() else " ", text).strip(), encoding="utf-8")
            return log("OK", src, "-> txt")
        return log("REFUSED", src, "%s 支持 pdf/png/txt" % ext)
    if ext in ("json", "csv", "yaml", "yml", "xml", "toml", "sqlite", "db"):
        return conv_data(src, tl, out_dir)
    if ext in ("srt", "vtt", "ass"):
        return conv_sub(src, tl, out_dir)
    if ext in ("gpx", "kml", "shp"):
        return conv_gis(src, tl, out_dir)
    if ext == "vcf": return conv_vcf(src, tl, out_dir)
    if ext == "ics": return conv_ics(src, tl, out_dir)
    if ext in ("eml", "msg", "dat"): return conv_email(src, tl, out_dir)
    if ext in ("ttf", "otf", "woff", "woff2"): return conv_font(src, tl, out_dir)
    if ext in ("zip", "tar", "gz", "tgz", "7z", "rar"): return conv_archive(src, tl, out_dir)
    log("REFUSED", src, "未收录的输入格式 .%s（详见 references/matrix.md）" % ext)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", action="append", required=True)
    ap.add_argument("--to", required=True)
    ap.add_argument("--output", default=None)
    ap.add_argument("--dpi", type=int, default=150)
    ap.add_argument("--pages", default=None, help="如 1-3,5")
    ap.add_argument("--mode", default=None, choices=["merge", "split"])
    ap.add_argument("--confirm-online", action="store_true")
    args = ap.parse_args()
    inputs = args.input
    out_dir = args.output or str(Path(inputs[0]).parent / "converted")
    to = args.to.lower().strip()
    # 合并/拆分模式优先
    if args.mode == "merge" and to == "pdf":
        srcs = [s for s in inputs if Path(s).suffix.lower() == ".pdf"]
        if len(srcs) >= 2: merge_pdfs(srcs, out_dir)
        elif all(Path(s).suffix.lower().lstrip(".") in IMG_FMTS for s in inputs): images_to_pdf(inputs, out_dir)
        else: log("FAIL", inputs, "merge 需要多个 pdf 或多张图片")
    elif args.mode == "split" and to == "pdf":
        for s in inputs: split_pdf(s, out_dir)
    else:
        for s in inputs:
            if not Path(s).exists():
                log("FAIL", s, "输入文件不存在"); continue
            route_one(s, to, out_dir, args)
    write_report(out_dir)
    ok = sum(1 for r in REPORT if r[0] == "OK")
    fail = sum(1 for r in REPORT if r[0] in ("FAIL",))
    degraded = sum(1 for r in REPORT if r[0] == "DEGRADED")
    refused = sum(1 for r in REPORT if r[0] == "REFUSED")
    print("\n汇总：成功 %d | 失败 %d | 依赖缺失 %d | 拒绝 %d | 报告 %s" % (ok, fail, degraded, refused, Path(out_dir) / "converted_report.csv"))
    if refused:
        sys.exit(2)
    sys.exit(1 if fail else 0)

if __name__ == "__main__":
    main()
