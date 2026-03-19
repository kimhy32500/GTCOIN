# 📈 가상자산 단기 변동성 추출

* 과거 시세 데이터를 분석하여 데이터에 기반한 종목을 추출하는 도구입니다.

# 🔍 주요 기능

데이터 분석: Pandas와 NumPy를 활용한 대용량 시세 데이터 분석
패턴 감지: RSI(상대강도지수) 및 이동평균선 밀집도를 결합한 단기 돌파 알고리즘 적용
시각화: 분석 결과를 표(Table) 형식으로 정리하여 한눈에 파악 가능한 인터페이스 제공

# 🛠 사용 기술 (Tech Stack)

Language: Python 3.12
Libraries: Pandas, NumPy, Requests

# 📂 구성 파일

.
├── play_GTCOIN.py      # [실행 파일] 전체 프로세스를 제어하고 실행함
├── pjt_GTCOIN.py       # [모듈] 차트 분석 및 패턴 감지 알고리즘
├── requirements.txt    # 설치가 필요한 라이브러리 목록
├── Project_Detail.pdf  # 프로젝트 상세 설명서
└── README.md           # 프로젝트 설명서