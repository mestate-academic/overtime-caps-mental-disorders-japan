# -*- coding: utf-8 -*-
"""Renders the tables of the manuscript and Online Resource 1 as Word files with one table per page,
landscape pages, fixed column widths (no wrapping of years or short cells) and rows that do not split.
Usage: python3 code/render_tables_docx.py   (run from the repository root; needs python-docx)"""
import re, sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

PAGE_W = 29.7 - 2 * 1.8          # usable width, cm (A4 landscape, 1.8 cm margins)
FONT = 'Times New Roman'

def runs(par, text, size=10, bold=False):
    """Inline markdown: **bold**, *italic*, ^superscript^."""
    for tok in re.split(r'(\*\*.+?\*\*|\^.+?\^|\*.+?\*)', text):
        if not tok: continue
        r = par.add_run(); r.font.size = Pt(size); r.font.name = FONT; r.bold = bold
        r._element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
        if tok.startswith('**'): r.text = tok[2:-2]; r.bold = True
        elif tok.startswith('^'): r.text = tok[1:-1]; r.font.superscript = True
        elif tok.startswith('*'): r.text = tok[1:-1]; r.italic = True
        else: r.text = tok

def para(doc, text, size=10, after=6, keep=False, page_break=False):
    p = doc.add_paragraph(); pf = p.paragraph_format
    pf.space_after = Pt(after); pf.space_before = Pt(0); pf.keep_with_next = keep; pf.page_break_before = page_break
    runs(p, text, size); return p

def border(cell, **kw):
    tcPr = cell._element.get_or_add_tcPr(); b = tcPr.find(qn('w:tcBorders'))
    if b is None: b = OxmlElement('w:tcBorders'); tcPr.append(b)
    for edge, val in kw.items():
        el = OxmlElement(f'w:{edge}'); el.set(qn('w:val'), val); el.set(qn('w:sz'), '6'); el.set(qn('w:color'), '000000'); b.append(el)

def table(doc, rows, size=9):
    if len(rows[0]) > 12: size = 8.5
    rows = [[c.replace('–', '\u2060–\u2060') if i == 0 else c for c in r] for i, r in enumerate(rows)]   # no line break at a dash in headers
    two = any(' // ' in h for h in rows[0])                      # two-level header: "Group // Sub"
    grp = [h.split(' // ')[0] if ' // ' in h else '' for h in rows[0]]
    hdr = [h.split(' // ')[1] if ' // ' in h else h for h in rows[0]]; body = rows[1:]; n = len(hdr)
    if two: rows = [grp, hdr] + body
    nh = 2 if two else 1
    # column widths from the longest unbreakable content: text columns get the remaining width
    def clean(s): return re.sub(r'\*\*|\^|\*|\u2060', '', s).replace('&nbsp;', ' ')
    body_ = body
    data = [r for r in body_ if any(r[1:])]                       # rows other than group headings
    blen = [max((len(clean(r[j])) for r in data), default=0) for j in range(n)]
    hword = [max((len(x) for x in clean(hdr[j]).split()), default=0) for j in range(n)]
    numeric = [j > 0 and all(re.fullmatch(r'[\d\s.,–−\-/()%<to]*|Yes|No|–', clean(r[j])) for r in data) for j in range(n)]
    cpc = 0.185 * size / 9                                        # approximate width of one character, cm
    w = []
    for j in range(n):
        if numeric[j]: w.append(max(1.3, max(blen[j] * cpc, hword[j] * cpc * 1.18) + 0.5))   # never wrap numbers, years or Yes/No (header is bold)
        else: w.append(min(max(blen[j], hword[j], min(len(clean(hdr[j])), 30)) * cpc + 0.5, 9.5 if j == 0 else 7.0))
    if sum(w) > PAGE_W:                                           # shrink text columns first, then everything
        over = sum(w) - PAGE_W; tc = [j for j in range(n) if not numeric[j]]; room = sum(max(w[j] - 3.0, 0) for j in tc)
        if room > 0:
            k = min(1.0, over / room)
            for j in tc: w[j] -= max(w[j] - 3.0, 0) * k
        if sum(w) > PAGE_W: w = [x * PAGE_W / sum(w) for x in w]
    t = doc.add_table(rows=len(rows), cols=n); t.alignment = WD_TABLE_ALIGNMENT.LEFT; t.autofit = False
    tblPr = t._tbl.tblPr
    for tag, attrs in [('w:tblW', {'w:w': str(int(sum(w) * 567)), 'w:type': 'dxa'}), ('w:tblLayout', {'w:type': 'fixed'})]:
        old = tblPr.find(qn(tag))
        if old is not None: tblPr.remove(old)
        el = OxmlElement(tag)
        for k_, v_ in attrs.items(): el.set(qn(k_), v_)
        tblPr.append(el)
    for j, col in enumerate(t.columns): col.width = Cm(w[j])
    for i, r in enumerate(rows):
        span = i >= nh and r[0] != '' and all(c == '' for c in r[1:])    # group heading row in the body
        tr = t.rows[i]._tr; trPr = tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))                          # a row never breaks across pages
        if i < nh: trPr.append(OxmlElement('w:tblHeader'))               # header repeats if the table continues
        for j in range(n):
            c = t.cell(i, j); c.width = Cm(w[j]); p = c.paragraphs[0]; pf = p.paragraph_format
            pf.space_after = Pt(1.5); pf.space_before = Pt(1.5); pf.keep_with_next = i < len(rows) - 1
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if (j == 0 or not numeric[j]) else WD_ALIGN_PARAGRAPH.RIGHT
            if two and i == 0: p.alignment = WD_ALIGN_PARAGRAPH.CENTER if grp[j] else p.alignment
            txt = r[j]; indent = txt.startswith('&nbsp;')
            if two and i == 0 and not grp[j]: txt = hdr[j]               # single-level label goes in the merged cell
            if two and i == 1 and not grp[j]: txt = ''
            runs(p, txt.replace('&nbsp;', '').strip(), size, bold=(i < nh))
            if indent: pf.left_indent = Cm(0.4)
            if i == 0: border(c, top='single')
            if i == nh - 1: border(c, bottom='single')
            if i == len(rows) - 1: border(c, bottom='single')
        if span:
            m = t.cell(i, 0).merge(t.cell(i, n - 1)); m.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT
    if two:
        j = 0
        while j < n:
            if grp[j]:
                k = j
                while k + 1 < n and grp[k + 1] == grp[j]: k += 1
                if k > j:
                    for q in range(j + 1, k + 1): t.cell(0, q).paragraphs[0].clear()
                    t.cell(0, j).merge(t.cell(0, k))
                border(t.cell(0, j), bottom='single'); j = k + 1
            else:
                t.cell(0, j).merge(t.cell(1, j)); j += 1
    return t

def render(md_path, out_path, title=None, skip_heading=None):
    doc = Document(); s = doc.sections[0]
    s.orientation = WD_ORIENT.LANDSCAPE; s.page_width, s.page_height = Cm(29.7), Cm(21.0)
    s.left_margin = s.right_margin = Cm(1.8); s.top_margin = s.bottom_margin = Cm(1.8)
    lines = open(md_path, encoding='utf-8').read().split('\n'); i = 0; first = True; nfloat = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith('|'):
            block = []
            while i < len(lines) and lines[i].startswith('|'): block.append(lines[i]); i += 1
            raw = [b for b in block if not re.fullmatch(r'\|[\s:\-|]+\|?', b.strip())]
            rows = [[c.strip() for c in b.strip().strip('|').split('|')] for b in raw]
            for r, b in zip(rows, raw):
                if re.match(r'\|\s{3,}\S', b): r[0] = '&nbsp;' + r[0]      # sub-category rows are indented
            table(doc, rows); doc.add_paragraph().paragraph_format.space_after = Pt(2); continue
        if l.startswith('!['):
            img = re.search(r'\((.+?)\)', l).group(1); img = img.replace('../', '')
            p = doc.add_paragraph(); p.paragraph_format.page_break_before = nfloat > 0; p.paragraph_format.keep_with_next = True; nfloat += 1
            p.add_run().add_picture(img, width=Cm(21.5)); i += 1; continue
        if l.startswith('#'):
            if not (skip_heading and l.lstrip('# ').strip() == skip_heading): para(doc, '**' + l.lstrip('# ').strip() + '**', 13, 8)
            i += 1; continue
        if l.strip():
            is_caption = re.match(r'\*\*Table S?\d+[a-z]?\*\*', l) is not None
            is_figcap = re.match(r'\*\*Fig\. S?\d+\*\*', l) is not None
            if is_caption:
                para(doc, l, 10, 4, keep=True, page_break=nfloat > 0); nfloat += 1
            else:
                para(doc, l, 9 if not is_figcap else 10, 6)
        i += 1
    doc.save(out_path)

if __name__ == '__main__':
    import subprocess
    s = open('manuscript/Manuscript_IAOEH_v12.md', encoding='utf-8').read()
    tables = s.split('## Tables\n', 1)[1].split('## Figure captions', 1)[0]
    open('/tmp/_tables.md', 'w', encoding='utf-8').write(tables)
    render('/tmp/_tables.md', 'manuscript/Tables_IAOEH_v12.docx')
    render('manuscript/OnlineResource1_IAOEH.md', 'manuscript/OnlineResource1_IAOEH.docx')
