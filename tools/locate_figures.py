# 从参考PDF中定位包含目标插图的页码(按关键词匹配图注/正文)
import sys, re, os, glob
from pypdf import PdfReader

BASE = r"c:\Users\home\Desktop\无人机振动问题\文献与参考"

def find_pdf(name):
    """在 参考/ 及其子文件夹中递归查找 PDF(2026-12-18 分类后文件移入 01-04 子文件夹)"""
    hits = glob.glob(os.path.join(BASE, "**", name), recursive=True)
    return hits[0] if hits else os.path.join(BASE, name)

TARGETS = {
    "FAA_HFH_第4章_旋翼与传动系统.pdf": ["swashplate", "swash plate", "freewheel", "clutch", "rotor system", "transmission"],
    "Verbeke_2016_ISMA_多旋翼机架振动分析.pdf": ["mode shape", "measurement", "test setup", "FRF"],
    "Reichert_1980_ERF_直升机振动控制综述.pdf": ["absorber", "isolator", "vibration", "bifilar"],
    "Marr_ERF_液弹性摆振阻尼器.pdf": ["damper", "fluidlastic", "elastomeric"],
    "TofanNegru_2024_Drones_机臂气动外形减振.pdf": ["adapter", "amplitude", "displacement", "NACA"],
    "Turhan_2026_Drones_转速差声学效应.pdf": ["beat", "spectrum", "spectra", "wavelet"],
    "Ghalamchi_2018_ICUAS_桨叶故障振动诊断.pdf": ["spectrum", "frequency", "FFT"],
    "Moreira_2024_Aerospace_非轴向入流瞬态载荷.pdf": ["wind tunnel", "setup", "inflow"],
    "Yan_2024_Aerospace_1P载荷BEMT算法.pdf": ["1P", "blade element", "inflow"],
    "Robinson_R66_维护手册18章_轨迹与配平.pdf": ["track", "balance", "weight"],
    "英军AP3456_第12卷_直升机.pdf": ["swashplate", "flapping", "drag hinge", "damper"],
    "NASA_2013_Datta_减速旋翼JAHS期刊版.pdf": ["wind tunnel", "rotor"],
}

for fname, kws in TARGETS.items():
    try:
        r = PdfReader(find_pdf(fname))
    except Exception as e:
        print(f"!! {fname}: {e}")
        continue
    print(f"\n=== {fname} ({len(r.pages)} pages) ===")
    hits = {}
    for i, p in enumerate(r.pages):
        try:
            t = p.extract_text() or ""
        except Exception:
            continue
        tl = t.lower()
        # 找图注
        figs = re.findall(r"(Figure\s+\d+[\.\d]*[^\n]{0,70}|Fig\.\s*\d+[^\n]{0,60})", t)
        for kw in kws:
            if kw.lower() in tl:
                hits.setdefault(i, set()).add(kw)
        if figs and any(kw.lower() in tl for kw in kws):
            print(f"  p{i+1}: kws={sorted(hits[i])}")
            for f in figs[:6]:
                print(f"      {f.strip()[:80]}")
