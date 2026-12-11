import sys
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document(sys.argv[1])
BR=RGBColor(0x1f,0x3a,0x5f)
def font(st,size=None,bold=None,color=None,name='Calibri'):
    st.font.name=name
    rpr=st.element.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
    if rf is None: rf=OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),name)
    for a in ('w:asciiTheme','w:hAnsiTheme','w:cstheme','w:eastAsiaTheme'):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    if size: st.font.size=Pt(size)
    if bold is not None: st.font.bold=bold
    if color: st.font.color.rgb=color
S0=d.styles
class _S:
    def __getitem__(self,n):
        for x in S0:
            if x.name==n: return x
        raise KeyError(n)
    def __iter__(self): return iter(S0)
    def add_style(self,*a): return S0.add_style(*a)
S=_S()
for n in ['Normal','Body Text','First Paragraph','Compact']:
    if n in [s.name for s in S]: font(S[n],10)
font(S['Title'],26,True,BR); font(S['Subtitle'],13,False,RGBColor(0x5b,0x66,0x73))
font(S['Heading 1'],18,True,BR); S['Heading 1'].paragraph_format.page_break_before=True
font(S['Heading 2'],13,True,BR); font(S['Heading 3'],11.5,True,RGBColor(0x24,0x32,0x4a)); font(S['Heading 4'],10.5,True,RGBColor(0x24,0x32,0x4a))
for n in ['Source Code']:
    if n in [s.name for s in S]: font(S[n],8,name='Consolas')
names=[s.name for s in S]
cols={'Danger':'FDECEE','Warning':'FFF4E2','Caution':'FFFBE3','Note':'EAF2FB','Important':'EEF1F6'}
bcol={'Danger':'B3121F','Warning':'D97A00','Caution':'E0B400','Note':'2A6FB0','Important':'1F3A5F'}
for k,v in cols.items():
    st=S.add_style('Callout '+k, WD_STYLE_TYPE.PARAGRAPH); st.base_style=S['Normal']
    ppr=st.element.get_or_add_pPr()
    shd=OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),v); ppr.append(shd)
    bdr=OxmlElement('w:pBdr'); l=OxmlElement('w:left'); l.set(qn('w:val'),'single'); l.set(qn('w:sz'),'36'); l.set(qn('w:space'),'6'); l.set(qn('w:color'),bcol[k]); bdr.append(l); ppr.insert(0,bdr)
    st.paragraph_format.left_indent=Inches(0.15)
# table style: borders + header shading
if 'Table' in names:
    t=S['Table']; tpr=t.element.find(qn('w:tblPr'))
    b=OxmlElement('w:tblBorders')
    for e in ('top','bottom','insideH'):
        x=OxmlElement('w:'+e); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),'C9D2DC'); b.append(x)
    tpr.append(b)
for sec in d.sections:
    sec.page_width=Inches(8.5); sec.page_height=Inches(11)
    for m in ('left_margin','right_margin'): setattr(sec,m,Inches(0.8))
    sec.top_margin=sec.bottom_margin=Inches(0.8)
d.save(sys.argv[2])
