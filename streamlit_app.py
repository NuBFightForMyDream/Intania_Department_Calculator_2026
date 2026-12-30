# จุดเริ่มของเว็บบน Streamlit
#   /     หน้าใหม่ (โฟลเดอร์ new_version)
#   /old  หน้าเก่า (main_calculator.py)
# รันในเครื่อง : streamlit run streamlit_app.py

import base64
import json
import re
from pathlib import Path

import streamlit as st

NEW_VERSION = Path(__file__).parent / "new_version"

# ชื่อและคำอธิบายที่ Google ใช้แสดงในผลค้นหา ขึ้นปีใหม่ให้แก้ตรงนี้
TITLE = "Intania Department Calculator 2026"
ABOUT = ("โปรแกรมคำนวณคะแนนเลือกภาควิชา วิศวฯ จุฬาฯ กรอกเกรดปี 1 แล้วดูทันทีว่าคะแนนถึงภาคไหนบ้างใน 11 ภาค "
         "เทียบกับคะแนนต่ำสุดย้อนหลัง 8 ปี (2561-2568). "
         "Enter your first-year grades and see which Chula Engineering departments your score can reach.")


def new_version_html():
    """รวมไฟล์ของหน้าใหม่เป็น HTML ก้อนเดียว เพราะหน้าเว็บที่ฝังใน Streamlit โหลดไฟล์จากโฟลเดอร์เองไม่ได้"""
    def text(name):
        return (NEW_VERSION / name).read_text(encoding="utf-8")

    def data_url(name, kind):
        content = base64.b64encode((NEW_VERSION / name).read_bytes()).decode()
        return f"data:{kind};base64,{content}"

    bundle = {
        "data.py": text("data.py"),
        "calculator.py": text("calculator.py"),
        "micropython.mjs": data_url("vendor/micropython/micropython.mjs", "text/javascript"),
        "micropython.wasm": data_url("vendor/micropython/micropython.wasm", "application/wasm"),
        "old_version_url": "/old",
    }
    script = "<script>window.BUNDLE = " + json.dumps(bundle).replace("</", "<\\/") + ";</script>"

    # ฝังฟอนต์ไว้ในหน้าเลย เพราะเครื่องที่ Streamlit ใช้ถ่ายรูปพรีวิวลิงก์ไม่มีฟอนต์ไทย ถ้ารอโหลดจากเน็ต ตัวไทยจะกลายเป็นกล่อง
    fonts = re.sub(r"url\((.+?)\)", lambda m: f"url({data_url('vendor/fonts/' + m[1], 'font/woff2')})", text("vendor/fonts/fonts.css"))
    fonts_link = '<link rel="stylesheet" href="vendor/fonts/fonts.css">'

    html = text("index.html").replace(fonts_link, f"<style>{fonts}</style>", 1)
    return html.replace("</head>", script + "\n</head>", 1)


def show_new_version():
    # ให้หน้าใหม่เต็มจอ ไม่มีขอบและแถบด้านบนของ Streamlit
    st.html("""<style>
        [data-testid="stHeader"] { display: none; }
        [data-testid="stMain"] { overflow: hidden; }
        [data-testid="stMainBlockContainer"] { padding: 0; max-width: none; }
        [data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"] { gap: 0; }
        .about { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
        [data-testid="stMainBlockContainer"] iframe { display: block; width: 100%; height: 100vh; height: 100dvh; border: 0; }
    </style>""")
    # หน้าใหม่อยู่ในกรอบ (iframe) จึงบอก Google และโปรแกรมอ่านหน้าจอไว้ตรงนี้ด้วยว่าหน้านี้คืออะไร
    st.html(f'<div class="about"><h1>{TITLE}</h1><p>{ABOUT}</p></div>')
    if hasattr(st, "iframe"):    # Streamlit รุ่นใหม่
        st.iframe(new_version_html(), height=900)
    else:                        # Streamlit รุ่นเก่า เช่น 1.51
        from streamlit.components.v1 import html
        html(new_version_html(), height=900, scrolling=True)


st.set_page_config(page_title=TITLE, page_icon="⚙️", layout="wide")

new_page = st.Page(show_new_version, title="New Version", default=True)
old_page = st.Page("main_calculator.py", title="Old Version", url_path="old")
page = st.navigation([new_page, old_page], position="hidden")

if page == old_page:
    st.page_link(new_page, label="Switch to New Version", icon="✨")

page.run()
