import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "NanumGothic"
plt.rcParams["axes.unicode_minus"] = False

st.set_page_config(page_title="등굣길 그래프 탐구", page_icon="📈", layout="centered")

st.title("📈 등굣길 그래프 탐구")
st.write("시간에 따라 학교까지 남은 거리가 어떻게 변하는지 살펴봅시다.")

st.info(
    "상황: 집에서 학교까지 1,000m입니다. 출발 후 걷다가 잠시 쉬고, "
    "다시 걸어 학교에 도착합니다. 아래 슬라이더로 중간 상황을 바꿔 보세요."
)

st.subheader("1. 그래프의 상황 바꾸기")
col1, col2 = st.columns(2)
with col1:
    d5 = st.slider("5분 후 남은 거리 (m)", 0, 1000, 700, 50)
with col2:
    d10 = st.slider("10분 후 남은 거리 (m)", 0, 1000, 700, 50)

times = np.array([0, 5, 10, 15])
distances = np.array([1000, d5, d10, 0])

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(times, distances, marker="o", linewidth=3)
ax.set_title("시간에 따른 학교까지 남은 거리")
ax.set_xlabel("시간(분)")
ax.set_ylabel("남은 거리(m)")
ax.set_xticks(np.arange(0, 16, 1))
ax.set_yticks([0, 200, 400, 600, 800, 1000])
ax.set_xlim(-0.5, 15.5)
ax.set_ylim(-50, 1100)
ax.grid(True, alpha=0.3)
st.pyplot(fig, width="stretch")
plt.close(fig)

st.subheader("2. 그래프를 해석해 봅시다")
st.write(f"- 0분: 남은 거리 {1000}m")
st.write(f"- 5분: 남은 거리 {d5}m")
st.write(f"- 10분: 남은 거리 {d10}m")
st.write("- 15분: 남은 거리 0m (학교 도착)")

if d5 < 1000:
    st.success("0~5분 구간: 남은 거리가 감소합니다. 학교를 향해 이동한 상황으로 해석할 수 있어요.")
elif d5 == 1000:
    st.warning("0~5분 구간: 남은 거리가 변하지 않습니다. 이동하지 않은 상황일 수 있어요.")

if d5 == d10:
    st.success("5~10분 구간: 그래프가 수평입니다. 남은 거리가 일정하므로 잠시 멈춰 있는 상황으로 해석할 수 있어요.")
elif d5 > d10:
    st.info("5~10분 구간: 남은 거리가 감소합니다. 계속 이동한 상황으로 해석할 수 있어요.")
else:
    st.info("5~10분 구간: 남은 거리가 증가합니다. 학교에서 멀어지는 방향으로 이동했을 가능성이 있어요.")

if d10 > 0:
    st.success("10~15분 구간: 남은 거리가 0m로 감소합니다. 학교를 향해 이동해 도착한 상황입니다.")
else:
    st.info("10분에 이미 남은 거리가 0m입니다. 학교에 도착한 상황입니다.")

st.divider()
st.subheader("3. 생각 확인하기")
q1 = st.radio(
    "그래프가 수평인 구간은 무엇을 의미할까요?",
    ["남은 거리가 줄어든다", "남은 거리가 변하지 않는다", "남은 거리가 늘어난다"],
    index=None
)
if q1:
    if q1 == "남은 거리가 변하지 않는다":
        st.success("정답이에요! 시간이 지나도 남은 거리가 일정하다는 뜻이에요.")
    else:
        st.warning("그래프의 세로값이 그대로 유지되는 구간인지 다시 살펴보세요.")

q2 = st.radio(
    "세로축은 무엇을 나타내나요?",
    ["시간(분)", "학교까지 남은 거리(m)", "걸은 사람 수"],
    index=None
)
if q2:
    if q2 == "학교까지 남은 거리(m)":
        st.success("맞아요! 세로축은 학교까지 남은 거리입니다.")
    else:
        st.warning("세로축의 이름을 다시 확인해 보세요.")

st.caption("수업 활동용: 슬라이더를 움직여 그래프가 어떻게 달라지는지 관찰하고, 활동지에 해석을 적어 보세요.")

