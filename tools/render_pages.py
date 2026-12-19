# 渲染参考PDF的指定页为PNG插图
import os
import glob
import pypdfium2 as pdfium

BASE = r"c:\Users\home\Desktop\无人机振动问题\文献与参考"
OUT = r"c:\Users\home\Desktop\无人机振动问题\交付物\图"
os.makedirs(OUT, exist_ok=True)

def find_pdf(name):
    """在 参考/ 及其子文件夹中递归查找 PDF(2026-12-18 分类后文件移入 01-04 子文件夹)"""
    hits = glob.glob(os.path.join(BASE, "**", name), recursive=True)
    return hits[0] if hits else os.path.join(BASE, name)

PAGES = {
    "FAA_HFH_第4章_旋翼与传动系统.pdf": ("FAA", [5, 6, 7, 8, 9, 12]),
    "Verbeke_2016_ISMA_多旋翼机架振动分析.pdf": ("Verbeke", [2, 3, 6, 8]),
    "Reichert_1980_ERF_直升机振动控制综述.pdf": ("Reichert", [3, 5, 8, 13, 14]),
    "Marr_ERF_液弹性摆振阻尼器.pdf": ("Marr", [4, 5]),
    "TofanNegru_2024_Drones_机臂气动外形减振.pdf": ("Tofan", [5, 6, 9, 16]),
    "Turhan_2026_Drones_转速差声学效应.pdf": ("Turhan", [5, 9, 10, 11]),
    "Ghalamchi_2018_ICUAS_桨叶故障振动诊断.pdf": ("Ghalamchi", [4, 5, 6]),
}

for fname, (short, pages) in PAGES.items():
    path = find_pdf(fname)
    if not os.path.exists(path):
        print("missing:", fname); continue
    pdf = pdfium.PdfDocument(path)
    for p in pages:
        if p - 1 >= len(pdf):
            continue
        img = pdf[p - 1].render(scale=2.0).to_pil()
        out = os.path.join(OUT, f"{short}_p{p:02d}.png")
        img.save(out)
        print("saved", out, img.size)
    pdf.close()
print("done")
