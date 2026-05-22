import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import seaborn as sns
import plotly.express as px
import pandas as pd
import numpy as np
from pathlib import Path

# 로컬 폰트 불러오기
FONT_PATH = Path(__file__).resolve().parent.parent / "fonts" / "NotoSansKR-Regular.ttf"
if FONT_PATH.exists():
    fm.fontManager.addfont(str(FONT_PATH))
    plt.rcParams["font.family"] = "Noto Sans KR"
    plt.rcParams["axes.unicode_minus"] = False
else:
    st.warning("fonts/NotoSansKR-Regular.ttf 파일을 찾을 수 없습니다. 한글 폰트가 적용되지 않을 수 있습니다.")

st.set_page_config(page_title="그래프 예시", page_icon="📊")
st.title("📊 그래프 예시")
st.write("matplotlib, seaborn, plotly를 활용한 예시 그래프입니다.")

# 데이터 준비
판매데이터 = pd.DataFrame({
    "월": ["1월", "2월", "3월", "4월", "5월", "6월"],
    "매출": [120, 150, 130, 180, 170, 190],
})

카테고리데이터 = pd.DataFrame({
    "제품": ["사과", "바나나", "우유", "과자"],
    "점유율": [35, 25, 20, 20],
})

점수데이터 = pd.DataFrame({
    "점수": np.random.normal(75, 10, 200).clip(0, 100),
})

st.header("1. matplotlib 막대 그래프")
fig1, ax1 = plt.subplots()
ax1.bar(판매데이터["월"], 판매데이터["매출"], color="#4C72B0")
ax1.set_title("월별 매출")
ax1.set_xlabel("월")
ax1.set_ylabel("매출 (단위: 만원)")
ax1.grid(axis="y", linestyle="--", alpha=0.5)
st.pyplot(fig1)

st.header("2. seaborn 히스토그램")
fig2, ax2 = plt.subplots()
sns.histplot(점수데이터, x="점수", kde=True, color="#55A868", ax=ax2)
ax2.set_title("시험 점수 분포")
ax2.set_xlabel("점수")
ax2.set_ylabel("학생 수")
st.pyplot(fig2)

st.header("3. plotly 파이 차트")
fig3 = px.pie(카테고리데이터, names="제품", values="점유율", title="제품 점유율")
fig3.update_traces(textposition='inside', textinfo='percent+label')
fig3.update_layout(legend_title_text="제품")
st.plotly_chart(fig3, use_container_width=True)

st.header("4. plotly 선 그래프")
fig4 = px.line(판매데이터, x="월", y="매출", title="월별 매출 추이", markers=True)
fig4.update_layout(xaxis_title="월", yaxis_title="매출 (단위: 만원)")
st.plotly_chart(fig4, use_container_width=True)
