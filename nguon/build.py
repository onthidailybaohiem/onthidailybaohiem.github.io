"""Dựng lại index.html từ nguon/src.html + 2 file dữ liệu câu hỏi.
Chạy từ thư mục gốc của kho:  python nguon/build.py
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'nguon' / 'src.html').read_text(encoding='utf-8')

def blob(name, bank):
    d = json.loads((root / 'nguon' / name).read_text(encoding='utf-8'))
    s = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f'<script type="application/json" id="d{bank}">{s}</script>\n'

assert src.count('<!--DATA-->') == 1, 'src.html phải có đúng 1 chỗ <!--DATA-->'
out = src.replace('<!--DATA-->', blob('qs-201.json', '201') + blob('qs-713.json', '713'))
(root / 'index.html').write_text(out, encoding='utf-8')
print('Đã ghi index.html:', len(out.encode('utf-8')), 'byte')
