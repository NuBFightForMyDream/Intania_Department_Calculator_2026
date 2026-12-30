# สูตรคำนวณคะแนนเลือกภาค (ตัวเลขอยู่ใน data.py)
# หน้าเว็บรันไฟล์นี้ในเบราว์เซอร์ด้วย MicroPython จึงใช้ได้เฉพาะ Python พื้นฐาน ไม่มี numpy / pandas
# ตรวจข้อมูลและดูผลตัวอย่าง: python3 calculator.py

import json

from data import (COURSES, COURSE_WEIGHTS, DEPARTMENTS, GRADES, LEVELS,
                  MIN_SCORES, TRACKS, YEAR_WEIGHTS)

POINTS = dict(GRADES)                             # {"A": 4.0, "B+": 3.5, ...}
COURSE_IDS = [course[0] for course in COURSES]    # ["compprog", "explore", ...]
CODES = [dept[0] for dept in DEPARTMENTS]         # ["CP", "EE", ...]


# ---------- สูตร ----------

def usable_years(code):
    """คู่ (คะแนนต่ำสุด, น้ำหนักปี) เฉพาะปีที่กรอกครบทั้งสองค่า"""
    pairs = zip(MIN_SCORES[code], YEAR_WEIGHTS[code])
    return [(score, weight) for score, weight in pairs if score is not None and weight is not None]


def weighted_min_score(code):
    """คะแนนที่คาดว่าต้องใช้ แบบถ่วงน้ำหนักรายปี"""
    total = 0
    for score, weight in usable_years(code):    # บวกทีละปีแทน sum() เพื่อให้ทศนิยมตรงกันทุกที่ที่รัน
        total += score * weight
    return total


def average_min_score(code):
    """คะแนนที่คาดว่าต้องใช้ แบบเฉลี่ยทุกปีเท่ากัน"""
    scores = [score for score, weight in usable_years(code)]
    return sum(scores) / len(scores)


def max_score(code):
    """คะแนนเต็มของภาค (ได้ A ทุกวิชา)"""
    return sum(COURSE_WEIGHTS[code]) * POINTS["A"]


def chance(score, min_score):
    """% โอกาส = 100 + ส่วนต่างจากคะแนนที่คาด (คิดเป็น %) x 4"""
    return 100 + (score - min_score) / min_score * 400


def level_for(percent):
    """ข้อความผลประเมินของ % โอกาสนี้"""
    for start, text in LEVELS:
        if start is None or percent >= start:
            return text


def calculate_department(code, grades):
    """ผลของภาคเดียว, grades เช่น {"cal1": "B+"} วิชาที่ยังไม่กรอกไม่ต้องใส่"""
    score = 0          # คะแนนที่มีแล้ว
    weight_left = 0    # น้ำหนักรวมของวิชาที่ยังไม่กรอก
    for course, weight in zip(COURSE_IDS, COURSE_WEIGHTS[code]):
        if course in grades:
            score += POINTS[grades[course]] * weight
        else:
            weight_left += weight

    target = weighted_min_score(code)
    percent = chance(score, target)
    return {
        "score": score,
        "best_score": score + weight_left * POINTS["A"],                         # ถ้าที่เหลือได้ A หมด
        "gap": score - target,                                                   # บวก = เกิน, ลบ = ขาด
        "need": (target - score) / weight_left if weight_left else None,         # เกรดเฉลี่ยที่ต้องได้ในวิชาที่เหลือ
        "chance": percent,
        "chance_average": chance(score, average_min_score(code)),
        "level": level_for(percent),
    }


# ---------- ตรวจข้อมูล ----------

def check_data():
    """คืนรายการสิ่งที่ควรแก้ใน data.py (ว่าง = เรียบร้อย)"""
    problems = []
    for code in CODES:
        scores, weights = MIN_SCORES[code], YEAR_WEIGHTS[code]
        if len(COURSE_WEIGHTS[code]) != len(COURSES):
            problems.append(f"{code}: COURSE_WEIGHTS มี {len(COURSE_WEIGHTS[code])} ค่า ต้องมี {len(COURSES)}")
        if len(scores) != len(weights):
            problems.append(f"{code}: MIN_SCORES มี {len(scores)} ปี แต่ YEAR_WEIGHTS มี {len(weights)} ปี")
        for year, (score, weight) in enumerate(zip(scores, weights), 1):
            if (score is None) != (weight is None):
                missing = "คะแนน" if score is None else "น้ำหนัก"
                problems.append(f"{code}: Y{year} ยังไม่มี{missing} ปีนี้จึงยังไม่ถูกนำมาคิด")
        total = sum(weight for score, weight in usable_years(code))
        if abs(total - 1) > 0.04:
            problems.append(f"{code}: น้ำหนักรายปีรวมได้ {total:.3f} ควรเป็น 1")
    return problems


# ---------- ส่วนที่หน้าเว็บเรียกใช้ (คุยกันเป็น JSON) ----------

def page_data():
    return json.dumps({
        "grades": [grade for grade, points in GRADES],
        "courses": [{"id": c[0], "code": c[1], "credit": c[2], "name": c[3]} for c in COURSES],
        "tracks": [{"id": t[0], "label": t[1], "terms": [t[2], t[3]]} for t in TRACKS],
        "departments": [{
            "code": code, "th": th, "en": en, "en_full": en_full,
            "weights": dict(zip(COURSE_IDS, COURSE_WEIGHTS[code])),
            "max_score": max_score(code),
            "min_weighted": weighted_min_score(code),
            "min_average": average_min_score(code),
        } for code, th, en, en_full in DEPARTMENTS],
        "years": min(len(usable_years(code)) for code in CODES),
        "problems": check_data(),
    })


def calculate(grades_json):
    grades = json.loads(grades_json)
    return json.dumps({code: calculate_department(code, grades) for code in CODES})


# ---------- รันตรง ๆ ใน Terminal ----------

if __name__ == "__main__":
    example = {course: "B+" for course in COURSE_IDS}
    print("ตัวอย่าง: ได้ B+ ทุกวิชา\n")
    print("ภาค    คะแนน   คาดว่าต้องใช้   แบบเฉลี่ย   โอกาส    ผล")
    for code in CODES:
        r = calculate_department(code, example)
        print(f"{code:<4}  {r['score']:6.1f}  {weighted_min_score(code):12.1f}  {average_min_score(code):10.1f}"
              f"  {r['chance']:6.1f}%   {r['level']['th']['head']}")
    problems = check_data()
    print("\nข้อมูลเรียบร้อยดี" if not problems else "\nควรแก้ใน data.py:")
    for problem in problems:
        print(" -", problem)
