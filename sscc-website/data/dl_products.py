# DL케미칼 폴리부텐(D.POLYBUTENE)·EPO(D.SYNOL) 제품 정보
# 출처: dlchemical.co.kr/ko/biz/polybutene, /ko/biz/synthetic (2026-12-01 확인). 규격 수치는 DL케미칼 공개 자료 그대로.

CPB_ROWS = [
    ["PB300", "330", "27 (@40℃)", "140"],
    ["PB400", "400", "10", "130 (PM)"],
    ["PB680", "680", "80", "175"],
    ["PB700M", "775", "48", "155"],
    ["PB800", "750", "110", "185"],
    ["PB950", "930", "230", "205"],
    ["PB1300 / PB1300F", "1,280", "640", "230"],
    ["PB1400", "1,420", "820", "235"],
    ["PB2000", "2,180", "2,300", "190 (PM)"],
    ["PB2200M", "2,200", "3,260", "270"],
    ["PB2350", "2,400", "4,250", "275"],
    ["PB2400", "2,480", "4,740", "280"],
]
HRPB_ROWS = [
    ["HRPB550", "590", "30", "88"],
    ["HRPB750", "770", "90", "93"],
    ["HRPB1000", "980", "195", "94"],
    ["HRPB1300", "1,300", "440", "94"],
    ["HRPB2300", "2,200", "1,500", "94"],
]
EPO_ROWS = [  # grade, 40℃, 100℃, use key
    ["DS 40", "430", "40", "base"],
    ["DS 100", "1,360", "100", "base"],
    ["DS 600", "10,000", "600", "vm"],
    ["DS 1100", "20,000", "1,100", "vm"],
    ["DS 2000", "40,000", "2,000", "vm"],
]

TXT = {
    "ko": {
        "name": "폴리부텐·EPO",
        "summary": "2018년부터 DL케미칼(구 대림) 대리점으로 폴리부텐(D.POLYBUTENE)과 EPO(D.SYNOL)를 공급합니다. DL케미칼 폴리부텐은 생산능력 22만 톤(2025년 기준)의 세계 1위 제품입니다.",
        "intro": [
            "폴리부텐(C-PB): 무독성·무자극이며 열·약품·자외선에 안정적입니다. 산업용 윤활유, 타이어 실란트, 2행정 엔진오일, 점·접착제와 실란트, 전기절연유, 껌 베이스, 화장품, 고분자 개질제, 스트레치 랩 필름에 쓰입니다.",
            "고반응성 폴리부텐(HRPB): 윤활유·연료 첨가제를 만들 때 염소화 공정이 필요 없어 생산 효율이 높고 염소가 남지 않습니다. 연료 첨가제, 윤활유 첨가제, 폭약용 유화제에 쓰입니다.",
            "EPO(D.SYNOL): DL케미칼의 메탈로센 촉매 기술로 만든 에틸렌-프로필렌 합성유입니다. 전단·산화 안정성과 저온 특성이 뛰어나며 REACH·NSF(H-1, HX-1) 인증을 받았습니다. 기어오일, 유압유, 그리스, 고무 프로세스유, 케이블 젤리, 소포제에 쓰입니다.",
        ],
        "t_cpb": "폴리부텐 (C-PB)", "c_cpb": ["제품명", "분자량(Mn)", "점도(cSt @100℃)", "인화점(℃, COC)"],
        "t_hrpb": "고반응성 폴리부텐 (HRPB)", "c_hrpb": ["제품명", "분자량(Mn)", "점도(cSt @100℃)", "비닐리덴 함량(wt%)"],
        "t_epo": "EPO (D.SYNOL)", "c_epo": ["제품명", "점도(cSt @40℃)", "점도(cSt @100℃)", "주요 용도"],
        "use": {"base": "합성 기유(Group IV 대체), 기어유, 그리스, 케이블 젤리, 소포제", "vm": "점도 조절제, 기어유, 유압유, 그리스"},
        "pack": "포장: 드럼 200L(180kg), ISO 컨테이너 24KL(20톤)",
    },
    "en": {
        "name": "Polybutene & EPO",
        "summary": "A DL Chemical (formerly Daelim) distributor since 2018, supplying polybutene (D.POLYBUTENE) and EPO (D.SYNOL). DL Chemical's polybutene is the world's No. 1, with 220 KTA of capacity (2025).",
        "intro": [
            "Polybutene (C-PB): non-toxic and non-irritating, stable to heat, chemicals and UV. Used in industrial lubricants, tire sealants, 2-stroke engine oil, adhesives and sealants, electrical insulating oil, gum base, cosmetics, polymer modifiers and stretch wrap film.",
            "High-reactive polybutene (HRPB): no chlorination step when making lubricant and fuel additives, so production is more efficient and chlorine-free. Used in fuel additives, lubricant additives and explosive emulsifiers.",
            "EPO (D.SYNOL): an ethylene-propylene synthetic oil made with DL Chemical's metallocene catalyst technology. Excellent shear and oxidation stability and low-temperature performance, REACH and NSF (H-1, HX-1) listed. Used in gear oils, hydraulic fluids, greases, rubber process oils, cable jelly and antifoams.",
        ],
        "t_cpb": "Polybutene (C-PB)", "c_cpb": ["Grade", "Mn", "Viscosity (cSt @100°C)", "Flash point (°C, COC)"],
        "t_hrpb": "High-reactive polybutene (HRPB)", "c_hrpb": ["Grade", "Mn", "Viscosity (cSt @100°C)", "Vinylidene (wt%)"],
        "t_epo": "EPO (D.SYNOL)", "c_epo": ["Grade", "Viscosity (cSt @40°C)", "Viscosity (cSt @100°C)", "Main uses"],
        "use": {"base": "Synthetic base oil (Group IV alternative), gear oil, grease, cable jelly, antifoam", "vm": "Viscosity modifier, gear oil, hydraulic fluid, grease"},
        "pack": "Packaging: 200 L drum (180 kg), 24 KL ISO container (20 MT)",
    },
    "zh": {
        "name": "聚丁烯及 EPO",
        "summary": "自2018年起担任 DL Chemical（原大林）代理商，供应聚丁烯（D.POLYBUTENE）和 EPO（D.SYNOL）。DL Chemical 聚丁烯产能22万吨（2025年），位居全球第一。",
        "intro": [
            "聚丁烯（C-PB）：无毒、无刺激，对热、化学品和紫外线稳定。用于工业润滑油、轮胎密封剂、二冲程发动机油、胶黏剂与密封胶、电气绝缘油、胶基、化妆品、高分子改性剂及缠绕膜。",
            "高活性聚丁烯（HRPB）：制造润滑油及燃油添加剂时无需氯化工序，生产效率高且不含氯。用于燃油添加剂、润滑油添加剂和炸药乳化剂。",
            "EPO（D.SYNOL）：采用 DL Chemical 茂金属催化技术生产的乙烯-丙烯合成油，剪切稳定性、氧化稳定性和低温性能优异，通过 REACH 及 NSF（H-1、HX-1）认证。用于齿轮油、液压油、润滑脂、橡胶操作油、电缆油膏和消泡剂。",
        ],
        "t_cpb": "聚丁烯（C-PB）", "c_cpb": ["牌号", "分子量（Mn）", "黏度（cSt @100°C）", "闪点（°C，COC）"],
        "t_hrpb": "高活性聚丁烯（HRPB）", "c_hrpb": ["牌号", "分子量（Mn）", "黏度（cSt @100°C）", "亚乙烯基含量（wt%）"],
        "t_epo": "EPO（D.SYNOL）", "c_epo": ["牌号", "黏度（cSt @40°C）", "黏度（cSt @100°C）", "主要用途"],
        "use": {"base": "合成基础油（替代 Group IV）、齿轮油、润滑脂、电缆油膏、消泡剂", "vm": "黏度调节剂、齿轮油、液压油、润滑脂"},
        "pack": "包装：200 L 桶（180 kg）、24 KL ISO 罐箱（20 吨）",
    },
}


def category(lang, base):
    t = TXT[lang]
    c = dict(base)
    c["name"], c["summary"], c["intro"] = t["name"], t["summary"], t["intro"]
    c["tables"] = [
        {"title": t["t_cpb"], "desc": t["pack"], "cols": t["c_cpb"], "rows": CPB_ROWS},
        {"title": t["t_hrpb"], "cols": t["c_hrpb"], "rows": HRPB_ROWS},
        {"title": t["t_epo"], "cols": t["c_epo"], "rows": [[g, a, b, t["use"][u]] for g, a, b, u in EPO_ROWS]},
    ]
    return c
