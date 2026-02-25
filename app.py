import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")
st.title('🧮 CPM助推計算機')
st.write("已直接將最新的廣告投放 Benchmark CPM (如 FB/IG 或 TikTok) 寫入系統中，無須再手動上傳檔案。")

# 內建 CPM 數據
cpm_data = {
    'Region': ['JP', 'KR', 'TW', 'ID', 'MY', 'PH', 'SG', 'TH', 'VN', 'BR', 'DE', 'GB', 'MX', 'US'],
    'FB/IG CPM': [0.86, 0.74, 0.72, 0.08, 0.39, 0.22, 1.27, 0.35, 0.38, 0.20, 1.55, 1.58, 0.34, 2.40],
    'TikTok CPM': [0.64, 0.52, None, 0.12, 0.23, 0.18, None, 0.36, 0.14, 0.29, 0.83, 0.89, 0.20, 2.25]
}
df_cpm = pd.DataFrame(cpm_data)

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. 基礎數據與市場選擇")
    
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
    
    avg_imp = st.number_input("預期平均曝光量 (Average Impressions)", min_value=0, value=50000, step=1000)
    avg_eng_pct = st.number_input("預期平均互動率 (Average Engagement Rate %)", min_value=0.0, max_value=100.0, value=3.5, step=0.1)
    avg_eng = avg_eng_pct / 100

with col2:
    st.subheader("2. 變數微調")
    partnership_discount = st.slider("業配文流量折損率 (Partnership Discount %)", 0, 100, 40, step=5) / 100
    eng_multiplier = st.slider("高互動溢價權重 (Engagement Premium Weight)", 0.0, 10.0, 2.0, step=0.5)

st.divider()

adj_imp = avg_imp * (1 - partnership_discount)
base_value = (adj_imp / 1000) * base_cpm
premium_ratio = (avg_eng * eng_multiplier)
final_cost = base_value * (1 + premium_ratio)

st.subheader("📊 試算結果")

r1, r2, r3 = st.columns(3)
r1.metric("預估實際曝光 (扣除折損)", f"{adj_imp:,.0f} 次")
r2.metric("純流量基礎價值", f"${base_value:.2f} USD")
r3.metric("高互動溢價加成", f"+{premium_ratio*100:.1f}%")

st.markdown(
    f"""
    <div style="background-color:#f0f2f6;padding:20px;border-radius:10px;text-align:center;margin-top:20px;">
        <h3 style="margin-bottom:0px;color:#333;">💡 建議合理報價 (Suggested Fair Cost)</h3>
        <h1 style="color:#ff4b4b;font-size:3.5em;margin-top:10px;margin-bottom:10px;">${final_cost:.2f} <span style="font-size:0.4em;color:#666;">USD</span></h1>
        <p style="color:#666;font-size:0.9em;">(對標依據: {region} {platform} 內建基準 CPM ${base_cpm:.2f} 計算)</p>
    </div>
    """, 
    unsafe_allow_html=True
)
