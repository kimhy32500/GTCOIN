import streamlit as st
import pandas as pd
import pyupbit
import time
from datetime import datetime

# UI 설정
st.set_page_config(page_title="코인 단기 돌파 분석기", layout="wide")

def main():
    st.title("⚡ 단기 중립(1-3일) 돌파 분석 시스템")
    st.caption("차트 패턴 분석을 통해 에너지 응축 후 상방 돌파 가능성이 높은 종목을 추출합니다.")

    # 사이드바 설정
    st.sidebar.header("📊 분석 설정")
    st.sidebar.info("전략: RSI 중립 구간 유지 후 62 돌파 + 이동평균선 밀집도 분석")
    scan_button = st.sidebar.button("전 종목 분석 시작", use_container_width=True)

    if scan_button:
        st.divider()
        try:
            # 대상 종목 수집 (KRW 마켓)
            tickers = pyupbit.get_tickers(fiat="KRW")
            final_results = []

            # 진행 상황 표시용 레이아웃
            status_text = st.empty()
            prog_bar = st.progress(0)

            for i, ticker in enumerate(tickers):
                status_text.text(f"🔍 분석 중 ({i+1}/{len(tickers)}): {ticker}")
                try:
                    # 일봉 데이터 가져오기 (60일치)
                    df = pyupbit.get_ohlcv(ticker, interval="day", count=60)
                    if df is None or len(df) < 20: 
                        continue

                    # [핵심 로직 1] RSI 지표 계산
                    delta = df['close'].diff()
                    up, down = delta.copy(), delta.copy()
                    up[up < 0] = 0
                    down[down > 0] = 0
                    au = up.rolling(window=14).mean()
                    ad = down.abs().rolling(window=14).mean()
                    df['rsi'] = 100 - (100 / (1 + (au / ad)))

                    # [핵심 로직 2] 변동성 응축 및 돌파 조건
                    check_days = 3
                    short_term_rsi = df['rsi'].iloc[-(check_days + 1):-1]
                    is_short_neutral = short_term_rsi.between(40, 62).all()
                    is_now_greedy = df['rsi'].iloc[-1] > 62

                    if is_short_neutral and is_now_greedy:
                        # [핵심 로직 3] 이동평균선 밀집도 계산
                        ma5 = df['close'].rolling(5).mean().iloc[-1]
                        ma20 = df['close'].rolling(20).mean().iloc[-1]
                        ma60 = df['close'].rolling(60).mean().iloc[-1]
                        
                        density = max(ma5, ma20, ma60) / min(ma5, ma20, ma60)

                        final_results.append({
                            "종목": ticker,
                            "현재가": int(df['close'].iloc[-1]), 
                            "RSI 지수": round(df['rsi'].iloc[-1], 1),
                            "이평밀집도(%)": round((density-1)*100, 2), 
                            "상태": "⚡ 급등전조" if density < 1.04 else "관심필요"
                        })

                    time.sleep(0.05)
                    prog_bar.progress((i + 1) / len(tickers))
                    
                except Exception:
                    continue

            status_text.empty()
            prog_bar.empty()

            if final_results:
                st.success(f"✅ 분석 완료! 총 {len(final_results)}개의 유망 종목을 발견했습니다.")
                df_res = pd.DataFrame(final_results)
                display_df = df_res.style.format({
                    "현재가": "{:,.0f}원",
                    "이평밀집도(%)": "{:.2f}%",
                    "RSI 지수": "{:.1f}"
                })
                st.dataframe(display_df, width=1200, hide_index=True)
            else:
                st.info("현재 분석 조건에 부합하는 종목이 없습니다.")

        except Exception as e:
            st.error(f"⚠️ 시스템 오류 발생: {e}")

if __name__ == "__main__":
    main()