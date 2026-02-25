import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")
st.title('🧮 廣告助推預算計算機')
st.write("透過各市場最新的廣告 Benchmark CPM，快速試算貼文加推所需的總預算與平均日預算。")

# 內建 CPM 數據
cpm_data = {
    'Region': ['JP', 'KR', 'TW', 'ID', 'MY', 'PH', 'SG', 'TH', 'VN', 'BR', 'DE', 'GB', 'MX', 'US'],
    'FB/IG CPM': [0.86, 0.74, 0.72, 0.08, 0.39, 0.22, 1.27, 0.35, 0.38, 0.20, 1.55, 1.58, 0.34, 2.40],
    'TikTok CPM': [0.64, 0.52, None, 0.12, 0.23, 0.18, None, 0.36, 0.14, 0.29, 0.83, 0.89, 0.20, 2.25]
}
df_cpm = pd.DataFrame(cpm_data)

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. 市場與平台選擇")
    
    c1, c2 = st.columns(2)
    region = c1.selectbox("選擇市場 (Region)", df_cpm['Region'])
    platform = c2.selectbox("選擇平台 (Platform)", ["Instagram / Facebook / Threads", "TikTok"])
    
    region_data = df_cpm[df_cpm['Region'] == region].iloc[0]
    if platform == "TikTok":
        base_cpm = region_data['TikTok CPM']
        cpm_source = "TikTok CPM"
    else:
        base_cpm = region_data['FB/IG CPM']
        cpm_source = "FB/IG CPM"
        
    if pd.isna(base_cpm):
        st.warning(f"⚠️ {region} 市場目前沒有 {platform} 的資料，以下試算預設 CPM 將帶入 0。")
        base_cpm = 0.0
        
    st.success(f"📍 已自動載入 **{region}** 的基準 CPM ({cpm_source}): **${base_cpm:.2f} USD**")

with col2:
    st.subheader("2. 預算與走期設定")
    target_imp = st.number_input("預期增加曝光量 (Target Extra Impressions)", min_value=0, value=100000, step=10000)
    duration = st.number_input("曝光走期 (Campaign Duration - Days)", min_value=1, value=7, step=1)

st.divider()

total_budget = (target_imp / 1000) * base_cpm
daily_budget = total_budget / duration

st.subheader("📊 試算結果")

r1, r2, r3 = st.columns(3)
r1.metric("目標增加曝光", f"{target_imp:,.0f} 次")
r2.metric("曝光走期", f"{duration} 天")
r3.metric("基準 CPM", f"${base_cpm:.2f} USD")

st.markdown(
    f"""
    <div style="background-color:#f0f2f6;padding:20px;border-radius:10px;text-align:center;margin-top:20px;">
        <div style="display: flex; justify-content: space-around;">
            <div>
                <h3 style="margin-bottom:0px;color:#333;">💰 建議總預算 (Total Budget)</h3>
                <h1 style="color:#ff4b4b;font-size:3.5em;margin-top:10px;margin-bottom:10px;">${total_budget:.2f} <span style="font-size:0.4em;color:#666;">USD</span></h1>
            </div>
            <div>
                <h3 style="margin-bottom:0px;color:#333;">📅 平均日預算 (Daily Budget)</h3>
                <h1 style="color:#0083B8;font-size:3.5em;margin-top:10px;margin-bottom:10px;">${daily_budget:.2f} <span style="font-size:0.4em;color:#666;">USD</span></h1>
            </div>
        </div>
        <p style="color:#666;font-size:0.9em;margin-top:15px;">(對標依據: {region} {platform} 內建基準 CPM ${base_cpm:.2f} 計算)</p>
    </div>
    """, 
    unsafe_allow_html=True
)
