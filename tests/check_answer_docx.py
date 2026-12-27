import sys
import zipfile
import xml.etree.ElementTree as ET

with zipfile.ZipFile(sys.argv[1]) as z:
    names = set(z.namelist())
    assert '[Content_Types].xml' in names and 'word/document.xml' in names
    assert not any('altChunk' in p or p.endswith('.html') for p in names)
    root = ET.fromstring(z.read('word/document.xml'))

ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
text = ''.join(n.text or '' for n in root.findall('.//w:t', ns))
assert 'ĐÁP ÁN' in text, text[:200]
assert all(code in text for code in ('113','114','115','116')), text[:300]
assert len(root.findall('.//w:tbl', ns)) >= 4, 'answer grid must be native Word tables'
assert '12,5' in text, 'short answer missing'
print('PASS standalone answer DOCX: real OOXML, all 4 codes, table grids, short answer')
