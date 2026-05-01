import streamlit as st
import time
from datetime import datetime

# --- 1. 活動開始時間設定 (2026/05/20 10:00 AM) ---
START_TIME = datetime(2026, 5, 20, 2, 0, 0)

# --- 2. 關卡資料配置 ---
QUESTS = [
    {
        "stage": "第一關 - 致敬經典",
        "loc": "1747年,我用12名水手證明了維生素C的重要性。請前往辦公室中能量補給站找尋通關密語。",
        "q": "James Lind 醫師當初是針對哪種疾病進行對照試驗?",
        "options": ["請選擇", "壞血病", "感冒", "腸胃炎"],
        "ans": "壞血病",
        "pwd": "24147",
        "clue": "答對了!臨床試驗的開端正是為了病患。請前往平時產出文件、充滿碳粉味的地方。"
    },
    {
        "stage": "第二關 - 法規大挑戰",
        "loc": "請前往平時產出文件、充滿碳粉味的地方找尋通關密語。",
        "q": "根據 GCP 規範,受試者簽署知情同意書(ICF)的日期,必須在執行任何臨床試驗程序之前或後?",
        "options": ["請選擇", "試驗程序之前", "試驗程序之後"],
        "ans": "試驗程序之前",
        "pwd": "24536",
        "clue": "專業!嚴謹的流程是我們的堅持。下一關,請前往那個『隨時準備出發去site visit』的辦公室角落。"
    },
    {
        "stage": "第三關 - 臨床試驗的靈魂角色",
        "loc": "請前往那個出發的辦公室角落找尋通關密語。",
        "q": "「我不是在醫院,就是在前往醫院的路上。我細心地檢視病歷、各種原始資料與試驗收集的數據, 確保每一筆 Data 都有跡可循、醫院人員能依照計畫書正確地執行試驗。」我是誰?",
        "options": ["請選擇", "CAR", "CRA", "CRC"],
        "ans": "CRA",
        "pwd": "19345",
        "clue": "答對了!CRA是臨床試驗data的守護者。而我們所有工作的核心,最終都是為了那群等待希望的病患。請前往辦公室中,最能代表我們核心價值的會議室。"
    },
    {
        "stage": "第四關 - 數據背後的溫度",
        "loc": "請前往最能代表我們核心價值的會議室附近找尋通關密語",
        "q": "為了落實以病患為中心的理念,Abbvie台灣積極參與由TRPMA所發起的臨床研究意向登記平台,讓有意願參與臨床試驗的民眾能夠主動表達意向,與合適的試驗計畫接軌;同時協助藥廠和試驗醫院更精準地觸及潛在受試者。這個平台的名稱是?",
        "options": ["請選擇", "有樂事", "有樂試", "試試看"],
        "ans": "有樂試",
        "pwd": "24977",
        "clue": "辛苦了,各位挑戰者!最後一哩路,請前往最能代表我們『跨部門協作、團結一心』精神的會議室。"
    },
    {
        "stage": "第五關 - 最後一哩路",
        "loc": "請前往最能代表團結一心精神的會議室附近找尋通關密語",
        "q": "臨床試驗成功後,負責審核藥品上市許可、核發『藥品許可證』的是哪一個機關?",
        "options": ["請選擇", "TFDA", "TSMC"],
        "ans": "TFDA",
        "pwd": "18868",
        "clue": "任務圓滿達成!"
    }
]

# --- 3. 狀態初始化 ---
if 'stage' not in st.session_state:
    st.session_state.stage = -2
    st.session_state.user_name = ""
    st.session_state.user_dept = ""
    st.session_state.start_time = 0

st.title("🕵️ 520 Treasure Hunt")

# --- 4. 遊戲流程控管 ---

# 階段 -2: 倒數計時
if st.session_state.stage == -2:
    now = datetime.now()
    if now < START_TIME:
        st.header("⏳ 任務準備中...")
        st.write("尋寶大賽尚未開始，請特工稍安勿躁。")
        diff = START_TIME - now
        hours, remainder = divmod(diff.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        st.metric("距離活動開始還有", f"{diff.days}天 {hours}時 {minutes}分 {seconds}秒")
        time.sleep(1)
        st.rerun()
    else:
        st.success("🚀 活動已正式開始！")
        if st.button("進入報到頁面"):
            st.session_state.stage = -1
            st.rerun()

# 階段 -1: 特務報到
elif st.session_state.stage == -1:
    st.header("🔑 特務身分確認")
    name = st.text_input("請輸入您的姓名：")
    dept = st.text_input("請輸入您的所屬部門：")
    if st.button("啟動任務並開始計時"):
        if name.strip() and dept.strip():
            st.session_state.user_name = name
            st.session_state.user_dept = dept
            st.session_state.start_time = time.time()
            st.session_state.stage = 0
            st.rerun()
        else:
            st.warning("⚠️ 請確認姓名與部門皆已填寫！")

# 階段 0-4: 尋寶關卡
elif st.session_state.stage < len(QUESTS):
    current = QUESTS[st.session_state.stage]
    st.subheader(current['stage'])
    st.info(f"📍 線索：{current['loc']}")
    ans_choice = st.radio(f"問題：{current['q']}", current['options'], key=f"ans_{st.session_state.stage}")
    pwd_input = st.text_input(f"請輸入 5 位數字通關密語：", key=f"pwd_{st.session_state.stage}")
    if st.button("驗證解鎖", key=f"btn_{st.session_state.stage}"):
        if ans_choice == current['ans'] and pwd_input == current['pwd']:
            st.success("✅ 驗證成功！")
            st.write(current['clue'])
            time.sleep(6)
            st.session_state.stage += 1
            st.rerun()
        else:
            st.error("哎呀答錯了!請重新確認答案或現場密碼。")

# 最終階段: 任務達成
else:
    total_time = int(time.time() - st.session_state.start_time)
    st.balloons()
    st.header("🎊 任務圓滿達成!")
    st.write(f"特務 **{st.session_state.user_name}** ({st.session_state.user_dept})，任務完成！")
    st.metric("總通關耗時", f"{total_time // 60} 分 {total_time % 60} 秒")
    st.info("📸 請截圖此畫面作為排名憑證!")