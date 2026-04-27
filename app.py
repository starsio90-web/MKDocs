import streamlit as st
import pandas as pd
import plotly.express as px
import os

# 1. 데이터 불러오기 (절대 경로 설정)
file_path = r"D:\project\교육자료\clean_sales_data.csv"

@st.cache_data
def load_data():
    return pd.read_csv(file_path)

df = load_data()

# 페이지 설정
st.set_page_config(layout="wide", page_title="매출 대시보드")
st.title("📊 매출 분석 대시보드")

# 2. 사이드바: 도시 선택
cities = ["전체"] + sorted(df['도시'].unique().tolist())
selected_city = st.sidebar.selectbox("도시 선택", cities)

# 필터링 적용
filtered_df = df if selected_city == "전체" else df[df['도시'] == selected_city]

# 3. 데이터 크기 및 미리보기
st.subheader("데이터 개요")
st.write(f"데이터 크기: {filtered_df.shape[0]}행, {filtered_df.shape[1]}열")
st.dataframe(filtered_df.head())

# 4. 도시별 매출 합계 (표 & 막대그래프)
st.subheader("도시별 매출 합계")
city_sales = filtered_df.groupby('도시')['주문금액'].sum().reset_index()
col1, col2 = st.columns(2)
with col1:
    st.dataframe(city_sales)
with col2:
    fig_city = px.bar(city_sales, x='도시', y='주문금액', color='도시')
    st.plotly_chart(fig_city, use_container_width=True)

# 5. 상품별 매출 TOP 10
st.subheader("상품별 매출 TOP 10")
top10_products = filtered_df.groupby('상품명')['주문금액'].sum().sort_values(ascending=False).head(10).reset_index()
col3, col4 = st.columns(2)
with col3:
    st.dataframe(top10_products)
with col4:
    fig_prod = px.bar(top10_products, x='주문금액', y='상품명', orientation='h', color='주문금액')
    st.plotly_chart(fig_prod, use_container_width=True)

# 6. 결제방식별 매출 파이 차트
st.subheader("결제방식별 매출 비율")
payment_sales = filtered_df.groupby('결제방식')['주문금액'].sum().reset_index()
fig_pie = px.pie(payment_sales, values='주문금액', names='결제방식', hole=0.3)
st.plotly_chart(fig_pie, use_container_width=True)