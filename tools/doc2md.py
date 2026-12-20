#!/usr/bin/env python3
"""Convert the working document's XML export to Markdown: the full record and the lean paper."""
import sys, re, datetime
import xml.etree.ElementTree as ET

AUTHOR = "Michael \u201cT-Rex\u201d Kadie, TSSFAA (T-Rex Successful, Slightly Famous, Autistic Adult)"

def segs(node, marks=()):
    """Yield (text, marks) for inline content; marks is a tuple of ('b',), ('c',), ('l', href), ('fn', id)."""
    out = []
    def rec(e, m):
        if e.tag == 'footnote':
            out.append(('', m + (('fn', e.get('footnote')),)))
        elif e.tag == 'date':
            d = datetime.date.fromisoformat(e.get('value'))
            out.append((d.strftime('%b ') + str(d.day) + d.strftime(', %Y'), m))
        elif e.tag == 'mention':
            out.append((AUTHOR, m))
        else:
            m2 = m
            if e.tag == 'bold': m2 = m + (('b',),)
            elif e.tag == 'code': m2 = m + (('c',),)
            elif e.tag == 'link': m2 = m + (('l', e.get('href')),)
            if e.text: out.append((e.text, m2))
            for c in e:
                rec(c, m2)
                if c.tail: out.append((c.tail, m2))
    for c in node:
        rec(c, marks)
        if c.tail and c.tail.strip(): out.append((c.tail, marks))
    return out

def esc(t, table):
    t = t.replace('\\', '\\\\').replace('*', '\\*').replace('<', '&lt;').replace('>', '&gt;')
    t = t.replace('\n', ' ')
    if table: t = t.replace('|', '\\|')
    return t

class Conv:
    def __init__(self):
        self.fn_order = []      # footnote ids in order of first reference
    def inline(self, para, table=False):
        s = segs(para)
        # merge adjacent with same marks
        merged = []
        for t, m in s:
            if merged and merged[-1][1] == m and not any(x[0] == 'fn' for x in m):
                merged[-1] = (merged[-1][0] + t, m)
            else:
                merged.append((t, m))
        res = ''
        for t, m in merged:
            fn = [x for x in m if x[0] == 'fn']
            if fn:
                fid = fn[0][1]
                if fid not in self.fn_order: self.fn_order.append(fid)
                res += '[^%d]' % (self.fn_order.index(fid) + 1)
                continue
            if not t: continue
            lead = t[:len(t) - len(t.lstrip())]; trail = t[len(t.rstrip()):] if t.strip() else ''
            core = t.strip()
            if not core:
                res += t; continue
            if ('c',) in m:
                core = '`' + core.replace('`', "'") + '`'
            else:
                core = esc(core, table)
            link = [x for x in m if x[0] == 'l']
            if link: core = '[' + core + '](' + link[0][1] + ')'
            if ('b',) in m: core = '**' + core + '**'
            res += lead + core + trail
        return res.strip()
    def block(self, e, out, notes):
        if e.tag == 'paragraph':
            if e.get('footnote'):
                notes[e.get('footnote')] = e
                return
            t = self.inline(e)
            h = e.get('heading')
            if h: out.append('#' * int(h) + ' ' + t)
            elif t: out.append(t)
        elif e.tag == 'list':
            lines = []
            n = 0
            for li in e:
                n += 1
                mark = '%d. ' % n if e.get('kind') == 'ordered' else ('- [ ] ' if e.get('kind') == 'check' else '- ')
                first = True
                for c in li:
                    if c.tag == 'paragraph':
                        t = self.inline(c)
                        lines.append((mark if first else ' ' * len(mark)) + t if first else '\n' + ' ' * len(mark) + t)
                        first = False
                    elif c.tag == 'list':
                        sub = []; self.block(c, sub, notes)
                        lines.append('\n'.join(' ' * len(mark) + l for l in '\n'.join(sub).split('\n')))
            out.append('\n'.join(lines))
        elif e.tag == 'table':
            rows = []
            for r in e:
                rows.append(['<br>'.join(x for x in (self.inline(p, True) for p in c if p.tag == 'paragraph') if x) for c in r])
            if not rows: return
            w = max(len(r) for r in rows)
            rows = [r + [''] * (w - len(r)) for r in rows]
            lines = ['| ' + ' | '.join(rows[0]) + ' |', '|' + '---|' * w]
            lines += ['| ' + ' | '.join(r) + ' |' for r in rows[1:]]
            out.append('\n'.join(lines))

def convert(blocks, header_note):
    c = Conv(); out = []; notes = {}
    for e in blocks: c.block(e, out, notes)
    return c, out, notes

def render(blocks, all_notes, header_note):
    c = Conv(); out = []; notes = {}
    for e in blocks: c.block(e, out, notes)
    body = out[:1] + [header_note] + out[1:]
    fl = []
    for i, fid in enumerate(c.fn_order):
        p = all_notes.get(fid)
        fl.append('[^%d]: %s' % (i + 1, c2.inline(p) if p is not None else '(note missing)'))
    return '\n\n'.join(body) + ('\n\n' + '\n\n'.join(fl) if fl else '') + '\n'

if __name__ == '__main__':
    xml_path, tail_path, full_out, lean_out = sys.argv[1:5]
    root = ET.fromstring(open(xml_path).read())
    tail = ET.fromstring('<doc>' + open(tail_path).read() + '</doc>')
    blocks = [e for e in root if e.tag != 'gap'] + list(tail)
    seen = set(); uniq = []
    for e in blocks:
        k = (e.get('id') or '').split('.')[-1]
        if k in seen: continue
        seen.add(k); uniq.append(e)
    blocks = uniq
    all_notes = {e.get('footnote'): e for e in blocks if e.tag == 'paragraph' and e.get('footnote')}
    c2 = Conv()
    body = [e for e in blocks if not (e.tag == 'paragraph' and e.get('footnote'))]
    def title(e):
        return ''.join(e.itertext()).strip() if e.tag == 'paragraph' and e.get('heading') else None
    full_note = ('*Generated from the author\u2019s working document; this is the full record. '
                 'The lean paper is [communication-standards-paper.md](communication-standards-paper.md). '
                 'To propose a change, open an issue or use the contact given under Discussion.*')
    lean_note = ('*Generated from the author\u2019s working document; this is the lean paper. '
                 'Appendices F to H (the Dec 11 review, the history and the source check) and the revision history '
                 'are in the full record, [communication-standards-review.md](communication-standards-review.md).*')
    open(full_out, 'w').write(render(body, all_notes, full_note))
    lean = []; skip = False
    for e in body:
        t = title(e)
        if t is not None and e.get('heading') == '2':
            skip = t.startswith(('Appendix F', 'Appendix G', 'Appendix H', 'Revision history'))
        if not skip: lean.append(e)
    open(lean_out, 'w').write(render(lean, all_notes, lean_note))
    print('blocks', len(body), 'lean', len(lean), 'notes', len(all_notes))
