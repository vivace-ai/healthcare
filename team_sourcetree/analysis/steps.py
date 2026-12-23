# 걸음수 담당: 팀원 A
# 이 파일만 고칩니다. 다른 사람 파일은 열어 보기만 합니다.
import pandas as pd


def steps_summary(df):
    """걸음수를 한 문장으로 요약해 돌려준다."""
    # 🎯 하고 싶은 것: 전체 평균 걸음수와, 가장 많이 걷는 연령대를 찾는다
    # 🧭 생각 순서: ① 걸음수 열의 평균 → ② 연령대로 묶어 걸음수 평균 → ③ 가장 큰 값의 연령대 이름
    # 💡 힌트: df["걸음수"].mean() / df.groupby("연령대")["걸음수"].mean() / .idxmax()

    # ① 전체 평균 걸음수를 구해 mean_steps 에 담는다
    mean_steps = df["걸음수"].mean()
    # ② 연령대별 평균 걸음수를 구해 by_age 에 담는다
    by_age = df.groupby("연령대")["걸음수"].mean()
    # ③ 가장 많이 걷는 연령대 이름을 top_age 에 담는다
    top_age = by_age.idxmax()
    # ④ 문장으로 만들어 돌려준다 (f-string, 숫자는 :,.0f 로 쉼표와 반올림)
    return f"하루 평균 {mean_steps:,.0f}걸음, 가장 많이 걷는 연령대는 {top_age}"


def steps_extra(df):
    """추가 분석: 요일별 평균 걸음수를 보고 가장 적게 걷는 요일을 찾는다"""
    # ✋ 노션 「추가 분석 코드 붙여 넣기」의 코드를 이 아래 줄 자리에 붙여 넣는다
    return None  # 붙여 넣을 때 이 줄을 지우고 그 자리에 넣는다
