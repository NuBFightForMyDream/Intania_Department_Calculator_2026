# ข้อมูลทั้งหมดของเครื่องคำนวณ แก้ตัวเลขที่ไฟล์นี้ (สูตรอยู่ใน calculator.py)
# แก้แล้วตรวจได้ด้วยคำสั่ง: python3 calculator.py


# แต้มของแต่ละเกรด เรียงตามปุ่มบนหน้าเว็บ
GRADES = [
    ("A", 4.0),
    ("B+", 3.5),
    ("B", 3.0),
    ("C+", 2.5),
    ("C", 2.0),
    ("D+", 1.5),
    ("D", 1.0),
    ("F", 0.0),
    ("W", 0.0),
]


# วิชา: (ชื่อย่อ, รหัสวิชา, หน่วยกิต, ชื่อเต็ม)
# ลำดับในนี้คือลำดับของคอลัมน์ใน COURSE_WEIGHTS
COURSES = [
    ("compprog", "2110101", 3, "Computer Programming"),
    ("explore",  "2100111", 3, "Exploring Engineering World"),
    ("material", "2109101", 3, "Engineering Materials"),
    ("drawing",  "2103106", 3, "Engineering Drawing"),
    ("cal1",     "2301107", 3, "Calculus I"),
    ("cal2",     "2301108", 3, "Calculus II"),
    ("phy1",     "2304103", 3, "General Physics I"),
    ("phy2",     "2304104", 3, "General Physics II"),
    ("genchem",  "2302127", 3, "General Chemistry"),
    ("labchem",  "2302163", 1, "General Chemistry Lab"),
    ("labphy1",  "2304183", 1, "General Physics Lab I"),
    ("labphy2",  "2304184", 1, "General Physics Lab II"),
    ("eng1",     "5500111", 3, "Experimental English I"),
    ("eng2",     "5500112", 3, "Experimental English II"),
]


# ลำดับการเรียน: (ชื่อย่อ, ข้อความบนปุ่ม, วิชาเทอม 1, วิชาเทอม 2)
TRACKS = [
    ("drawing", "Eng Drawing",
     ["cal1", "phy1", "drawing", "genchem", "labchem", "labphy1", "eng1"],
     ["cal2", "phy2", "compprog", "material", "explore", "labphy2", "eng2"]),
    ("compprog", "Comp Prog",
     ["cal1", "phy1", "compprog", "material", "explore", "labphy1", "eng1"],
     ["cal2", "phy2", "drawing", "genchem", "labchem", "labphy2", "eng2"]),
]


# ภาควิชา: (ตัวย่อ, ชื่อไทย, ชื่ออังกฤษแบบสั้น, ชื่ออังกฤษเต็ม)
DEPARTMENTS = [
    ("CP",  "คอมพิวเตอร์", "Computer", "Computer Engineering"),
    ("EE",  "ไฟฟ้า", "Electrical", "Electrical Engineering"),
    ("IE",  "อุตสาหการ", "Industrial", "Industrial Engineering"),
    ("ME",  "เครื่องกล", "Mechanical", "Mechanical Engineering"),
    ("CE",  "โยธา", "Civil", "Civil Engineering"),
    ("MT",  "โลหการ", "Metallurgy", "Metallurgical Engineering"),
    ("CHE", "เคมี", "Chemical", "Chemical Engineering"),
    ("PE",  "ปิโตรเลียม", "Petroleum", "Petroleum Engineering"),
    ("ENV", "สิ่งแวดล้อม", "Environment", "Environmental Engineering"),
    ("SV",  "สำรวจ", "Survey", "Survey Engineering"),
    ("AE",  "ยานยนต์", "Automotive", "Automotive Engineering"),
]


# น้ำหนักของแต่ละวิชาในแต่ละภาค
COURSE_WEIGHTS = {
    #       comp  expl  mate  draw  cal1  cal2  phy1  phy2  chem  labc  labp1 labp2 eng1  eng2
    "CP":  [9,    3,    3,    3,    3,    3,    3,    3,    3,    1,    1,    1,    3,    3],
    "EE":  [3,    3,    3,    3,    6,    6,    3,    6,    3,    1,    1,    1,    3,    3],
    "IE":  [5,    1,    4,    4,    5,    5,    2,    2,    2,    1,    1,    1,    3,    3],
    "ME":  [3,    3,    3,    3,    3,    3,    3,    3,    3,    1,    1,    1,    3,    3],
    "CE":  [3,    3,    3,    3,    3,    3,    3,    3,    3,    1,    1,    1,    3,    3],
    "MT":  [3,    3,    3,    3,    3,    3,    3,    3,    3,    1,    1,    1,    3,    3],
    "CHE": [3,    3,    3,    3,    3,    3,    3,    3,    3,    1,    1,    1,    3,    3],
    "PE":  [4,    3,    3,    3,    3,    3,    3,    3,    3,    1,    1,    1,    4,    4],
    "ENV": [3,    3,    3,    3,    3,    3,    3,    3,    3,    2,    2,    2,    3,    3],
    "SV":  [6,    3,    3,    3,    6,    6,    3,    3,    3,    1,    1,    1,    3,    3],
    "AE":  [3,    3,    3,    3,    3,    3,    3,    3,    3,    1,    1,    1,    3,    3],
}


# คะแนนต่ำสุดที่เข้าภาคได้ในแต่ละปี เรียงจากปีเก่าสุด (Y1 , 2561) ไปปีล่าสุด (Y8 , 2568)
# None = ยังไม่มีข้อมูล ปีนั้นจะไม่ถูกนำมาคิด
MIN_SCORES = {
    #       Y1      Y2      Y3      Y4      Y5      Y6      Y7      Y8
    "CP":  [125,    136,    140,    141.5,  153,    115,    139.5,  113],
    "EE":  [107,    118.5,  121,    110,    124,    87.5,   120,    (1.1 * 123.5)],
    "IE":  [98,     107,    115.5,  112,    116.5,  98.5,   100,    113],
    "ME":  [100,    99,     102.5,  88,     93.5,   79.5,   90,     93],
    "CE":  [78.5,   87.5,   90,     74.5,   76,     7.5,    66,     65.5],
    "MT":  [35,     58.5,   35,     64,     49.5,   39,     45,     54],
    "CHE": [77.5,   63,     41.5,   34,     66.5,   57.5,   73,     87],
    "PE":  [94.5,   90,     87.5,   74,     97.5,   74.5,   88.5,   86],
    "ENV": [82,     76.5,   90,     80.5,   81.5,   77.5,   77,     83],
    "SV":  [69,     66.5,   84.5,   101,    35.5,   55.5,   103,    93.5],
    "AE":  [76.5,   88,     87.5,   71.5,   76,     70.5,   77.5,   82],
}


# น้ำหนักของแต่ละปี ตำแหน่งตรงกับ MIN_SCORES และแต่ละภาคต้องรวมกันได้ 1
# ถ้าเพิ่ม Y8 ให้ลดน้ำหนักปีอื่นลงด้วย
YEAR_WEIGHTS = {
    #       Y1      Y2      Y3      Y4      Y5      Y6      Y7      Y8
    "CP":  [0.25,      0.025,   0.025,   0.025,   0.05,    0.3,      0.025,   0.3],
    "EE":  [0.025,   0.1,    0.1,    0.025,   0.1,   0,      0.1,    0.55],
    "IE":  [0.025,    0.025,    0.2,    0.2,    0.2,    0.025,    0.025,    0.3],
    "ME":  [0.2,   0.1,   0.2,   0.025,   0.15,   0.025,   0.15,    0.15],
    "CE":  [0.075,   0.075,   0.075,   0.075,   0.075,   0,      0.3125,   0.3125],
    "MT":  [0.04,  0.3,    0.04,  0.2,    0.04,    0.04,  0.04,    0.3],
    "CHE": [0.15,    0.1,    0.05,      0.05,      0.125,   0.125,   0.15,    0.25],
    "PE":  [0.12,   0.12,   0.12,    0.12,  0.12,   0.12,  0.12,    0.16],
    "ENV": [0.25,   0.033,   0.2,   0.1,   0.1,   0.033,   0.033,    0.25],
    "SV":  [0.06, 0.06, 0.06,    0.2,    0.06,      0.06,  0.2,    0.3],
    "AE":  [0.07,  0.2,    0.2,    0.07,  0.07,   0.07,  0.07,   0.25],
}
# หมายเหตุ: EE ปี Y8 ใน MIN_SCORES คือ 123.5 บวกเพิ่มอีก 10% (1.1 * 123.5)
# ตัวเลขสองตารางนี้ต้องตรงกับ minscore_dict และ weighted_minscore_dict ใน main_calculator.py


# ผลประเมินตาม % โอกาส: (โอกาสตั้งแต่เท่าไร, ข้อความ) เรียงจากมากไปน้อย, None = ต่ำกว่านั้นทั้งหมด
# head = หัวข้อใหญ่, tip = คำแนะนำต่อท้าย, row = ประโยคในตาราง
LEVELS = [
    (120, {
        "th": {"head": "มีโอกาสติดสูงมาก",
               "tip": "",
               "row": "คะแนนเลยที่คาดการณ์พอสมควร มีโอกาสติดสูงมาก"},
        "en": {"head": "Very high chance",
               "tip": "",
               "row": "Well above the expected score, very high chance"},
    }),
    (85, {
        "th": {"head": "มีโอกาสติดสูง",
               "tip": "",
               "row": "คะแนนค่อนข้างเซฟ มีโอกาสติดสูง"},
        "en": {"head": "High chance",
               "tip": "",
               "row": "Fairly safe score, high chance"},
    }),
    (60, {
        "th": {"head": "มีลุ้น แต่ยังไม่เซฟ",
               "tip": "ต้องดู Ranking ประกอบ",
               "row": "คะแนนไม่ค่อยเซฟ มีลุ้นได้ แต่ต้องดู Ranking ประกอบ"},
        "en": {"head": "Possible, but not safe",
               "tip": "Check the ranking too.",
               "row": "Not very safe, possible but check the ranking"},
    }),
    (30, {
        "th": {"head": "เสี่ยงหลุดสูง",
               "tip": "ลองดูภาคอื่นไว้ด้วย",
               "row": "คะแนนไม่เซฟเลย มีความเสี่ยงหลุดสูง"},
        "en": {"head": "High risk of missing out",
               "tip": "Look at other departments too.",
               "row": "Not safe, high risk of missing out"},
    }),
    (None, {
        "th": {"head": "ควรหาภาคอื่นสำรอง",
               "tip": "ตอนนี้ยังเสี่ยงเกินไป",
               "row": "หาภาคอื่นสำรองเถอะ สุ่มเสี่ยงเกินไป"},
        "en": {"head": "Find a backup department",
               "tip": "This one is too risky right now.",
               "row": "Too risky, find a backup department"},
    }),
]
