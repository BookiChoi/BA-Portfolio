# Online Retail — Business Growth Opportunity Analysis
# 온라인 리테일 — 비즈니스 성장 기회 분석

An end-to-end data analysis project exploring business growth opportunities in a UK-based online retail dataset.
The project covers question-driven **Exploratory Data Analysis (EDA)** and a modular **Load → Clean → Analyze → Visualize** pipeline implemented in Python.
UK 기반 온라인 리테일 데이터셋에서 비즈니스 성장 기회를 탐색하는 엔드-투-엔드 데이터 분석 프로젝트.
질문 중심의 **탐색적 데이터 분석(EDA)** 과 모듈형 **Load → Clean → Analyze → Visualize** 파이프라인을 Python으로 구현했다.

**Portfolio project by Booki Choi — July 2026**

---

## Business Questions / 비즈니스 질문

The five questions were first written down on 2026-07-08 (git history), after the dataset was added on 2026-07-06 and after an initial exploratory notebook (`notebooks/archived_eda.ipynb`, committed earlier the same day) had already looked at the data. They follow the logic:
5개 질문은 2026-07-08에 처음 기록됐다(git 기록). 데이터는 2026-07-06에 추가됐고, 같은 날 먼저 커밋된 초기 탐색 노트북(`notebooks/archived_eda.ipynb`)이 이미 데이터를 본 뒤였다. 질문은 아래 흐름을 따른다:

**WHERE → WHEN → WHAT → HOW MUCH → WHO**
**어디서 → 언제 → 무엇이 → 얼마에 → 누가**

| # | Question / 질문 | Key Finding / 핵심 발견 |
|---|----------------|----------------------|
| Q1 | Which countries generate the most revenue? / 어느 국가가 가장 많은 매출을 만드는가? | UK = 84.4% of revenue (£8.7M of £10.4M total). Top non-UK: Netherlands, Ireland, Germany, France |
| Q2 | How has monthly revenue changed over time? / 월별 매출은 어떻게 변해왔는가? | 82.6% revenue growth Dec 2010 → Nov 2011. November 2011 is the peak month |
| Q3 | Which products drive the most revenue? / 어떤 상품이 매출을 주도하는가? | Top 20% of products (803 of 4,019) generate **78.2%** of revenue. High revenue ≠ high frequency |
| Q4 | How are customer order values distributed? / 고객 주문 금액 분포는 어떻게 되는가? | Median order £304 vs mean £521 — heavily right-skewed. Orders above £5,000 (0.9% of orders) drive **16.7%** of revenue |
| Q5 | Who are the highest-value customers? / 가장 가치 있는 고객은 누구인가? | Top 20% of customers (866 of 4,331) generate **73.9%** of identified-customer revenue. VIP and non-VIP revenue both peak in November 2011 |

Figures above use the same-day cancellation rule described under *Data quality issues handled* (see also the sensitivity table near the end).
위 숫자는 *Data quality issues handled*의 같은 날 취소 상쇄 규칙을 적용한 값이다(문서 끝의 민감도 표 참고).

---

## Dataset / 데이터셋

| Attribute / 항목 | Detail / 내용 |
|-----------------|--------------|
| Source / 출처 | [UCI Machine Learning Repository — Online Retail](https://archive.ics.uci.edu/ml/datasets/online+retail) |
| Period / 기간 | December 2010 – December 2011 |
| Raw rows / 원본 행 수 | 541,909 transactions |
| Cleaned rows / 정제 후 행 수 | 528,997 (after the 7 cleaning rules below) / 아래 7개 정제 규칙 적용 후 |
| Columns / 컬럼 | InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country |
| Countries / 국가 수 | 38 in the raw data; 36 after removing `Unspecified` and `European Community` / 원본 38개, 정제 후 36개 |
| Revenue basis / 매출 기준 | Gross (Quantity × UnitPrice). Cancellation rows are excluded, and sales that a cancellation reverses exactly on the same day are removed / 총매출. 취소 행은 제외하고, 같은 날 정확히 취소된 판매도 제거 |

**Data quality issues handled / 처리한 데이터 품질 문제:**
- Sales reversed exactly by a same-day cancellation (same customer, product, opposite quantity, same price) → the sale rows are removed. This rule was added after the EDA, when the largest order in the data (£168,469.60) turned out to be cancelled for the same amount 12 minutes later / 같은 날 정확히 취소된 판매(같은 고객·상품, 반대 수량, 같은 단가) → 판매 행 제거. 데이터에서 가장 큰 주문(£168,469.60)이 12분 뒤 같은 금액으로 취소된 것을 확인한 뒤 EDA 이후에 추가한 규칙
- Cancellations (`C`-prefix `InvoiceNo`) → removed via `Quantity <= 0` filter / 취소 행 제거
- Accounting adjustments (`A`-prefix `InvoiceNo`) → removed explicitly / 회계 분개 행 명시적 제거
- Zero / negative `UnitPrice` → removed / 0 이하 단가 제거
- Non-standard country names: `EIRE → Ireland`, `RSA → South Africa` / 비표준 국가명 정규화
- Non-country values: `Unspecified`, `European Community` → removed / 비국가 값 제거
- ~24.9% of rows have no `CustomerID` — confirmed as guest purchases, retained for Q1–Q4, excluded for Q5 / CustomerID 없는 행은 게스트 구매로 확인. Q1~Q4는 포함, Q5는 제외

**Rows changed or removed by each rule, in `clean()` order / `clean()` 실행 순서별 규칙 적용 결과:**

| # | Rule / 규칙 | Rows / 행 수 |
|---|------------|-------------|
| 1 | Normalise country names (`EIRE` → Ireland, `RSA` → South Africa) / 국가명 정규화 | 8,254 changed, 0 removed / 8,254행 변경 |
| 2 | Remove non-country rows (`Unspecified`, `European Community`) / 비국가 행 제거 | 507 removed |
| 3 | Remove sales reversed exactly by a same-day cancellation / 같은 날 정확히 상쇄된 판매 제거 | 600 removed (171 invoices, £294,683 = 2.77% of gross revenue) |
| 4 | Remove `Quantity <= 0` (cancellations, returns) / 수량 0 이하 제거 | 10,623 removed |
| 5 | Remove `UnitPrice <= 0` / 단가 0 이하 제거 | 1,181 removed |
| 6 | Remove letter-prefix non-sales invoices (`A`) / 비판매 인보이스 제거 | 1 removed |
| 7 | Create `Revenue = Quantity × UnitPrice` / 매출 컬럼 생성 | 0 removed |
| | **Result / 결과** | **541,909 → 528,997** |

> **Note:** The dataset is UK-biased. Findings reflect the behaviour of a UK-centric retailer and should not be generalised to global markets.
> **주의:** 데이터셋이 UK 중심으로 편향되어 있다. 분석 결과를 글로벌 시장에 그대로 적용하는 것은 적절하지 않다.

---

## Project Structure / 프로젝트 구조

```
online-retail-growth-analysis/
│
├── README.md
├── main.py                         # Pipeline entry point / 파이프라인 진입점 (CLI)
│
├── data/
│   ├── .gitkeep
│   └── online_retail.xlsx          # Raw dataset — not tracked in git / 원본 데이터 (git 미추적)
│
├── outputs/                        # Generated charts and CSVs / 생성된 차트 및 요약 CSV
│   ├── q1_uk_vs_others.png
│   ├── q1_country_revenue.png / .csv
│   ├── q2_monthly_revenue.png
│   ├── q2_monthly_revenue_bar.png / .csv
│   ├── q3_pareto.png
│   ├── q3_top_products.png / .csv
│   ├── q3_product_segments.png
│   ├── q4_order_value_histogram.png
│   ├── q4_order_value_boxplot.png
│   ├── q4_large_order_impact.csv
│   ├── q5_top_customers.png / (q5_top_customers.csv: local only, not tracked)
│   ├── q5_customer_segments.png
│   ├── q5_customer_revenue_hist.png
│   └── q5_vip_seasonal.png
│
├── pipeline/                       # Core pipeline package / 핵심 파이프라인 패키지
│   ├── load.py                     # I/O only — load .xlsx or .csv / 데이터 로드 전용
│   ├── clean.py                    # All cleaning rules with WHY comments / 정제 규칙 (WHY 주석 포함)
│   ├── analyze.py                  # Pure functions — no printing, no plotting / 순수 함수
│   └── visualize.py                # Returns Figure objects — no plt.show() / Figure 객체 반환
│
├── notebooks/
│   ├── business_eda.ipynb          # Question-driven EDA notebook / 질문 중심 EDA 노트북
│   └── archived_eda.ipynb          # Earlier EDA version (archived) / 이전 EDA 버전 (보관용)
│
└── tests/
    └── test_clean_cancel_offset.py # Cancellation-offset rule tests (synthetic data) / 취소 상쇄 규칙 테스트
```

> Tests cover only the cancellation-offset cleaning rule (`tests/test_clean_cancel_offset.py`, synthetic data). Run them from this folder with `python -m pytest -q` (plain `pytest` cannot import `pipeline`). Dependencies are managed at the repo root (`requirements.txt`, `requirements-dev.txt`).
> 테스트는 취소 상쇄 정제 규칙만 다룬다(`tests/test_clean_cancel_offset.py`, 합성 데이터). 이 폴더에서 `python -m pytest -q`로 실행한다(그냥 `pytest`로는 `pipeline`을 import하지 못한다). 의존성은 레포 루트의 `requirements.txt`, `requirements-dev.txt`로 관리한다.
>
> `.gitignore` is managed at the **BA-Portfolio repo root** (monorepo).
> `.gitignore`는 **BA-Portfolio 레포 루트**에서 관리한다 (모노레포).

---

## Pipeline Architecture / 파이프라인 구조

```
load_raw()        load.py       Read .xlsx / .csv → raw DataFrame
                                .xlsx 또는 .csv 로드 → 원본 DataFrame
    ↓
clean()           clean.py      Apply 7 global cleaning rules → cleaned DataFrame
                                7개 전역 정제 규칙 적용 → 정제된 DataFrame
get_customer_df()               Q5-only subset (CustomerID NaN removed)
                                Q5 전용 서브셋 (CustomerID NaN 제거)
    ↓
analyze_*()       analyze.py    One function per business question → DataFrame or dict
                                비즈니스 질문당 함수 하나 → DataFrame 또는 dict 반환
    ↓
plot_*()          visualize.py  One function per chart → matplotlib Figure
                                차트당 함수 하나 → matplotlib Figure 반환
    ↓
main.py                         Save 13 PNGs + 5 CSVs to outputs/ (4 CSVs tracked, 1 local only)
                                13개 PNG + 5개 CSV를 outputs/ 에 저장 (CSV 4개 추적, 1개 로컬 전용)
```

**Design principles / 설계 원칙:**
- `analyze.py` functions are side-effect-free — no printing, no plotting, independently unit-testable
  `analyze.py` 함수는 부작용 없음 — 출력·시각화 없이 독립적으로 단위 테스트 가능
- `visualize.py` functions return `Figure` objects and never call `plt.show()` — the caller controls rendering
  `visualize.py` 함수는 `Figure` 객체를 반환하며 `plt.show()`를 호출하지 않음 — 렌더링은 호출자가 결정
- Each cleaning rule in `clean.py` has a `WHY:` comment explaining the business reason
  `clean.py` 의 각 정제 규칙에는 비즈니스 이유를 설명하는 `WHY:` 주석이 있음

---

## Installation / 설치

```bash
cd BA-Portfolio                  # repo root / 레포 루트

python -m venv .venv             # Python 3.12 (.python-version)
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt  # run from repo root / 루트에서 실행

cd Projects/online-retail-growth-analysis
```

Place the raw dataset at `data/online_retail.xlsx`.
원본 데이터를 `data/online_retail.xlsx` 위치에 넣는다.

---

## Usage / 실행

**Run the full pipeline / 전체 파이프라인 실행:**

```bash
MPLBACKEND=Agg python main.py
```

**Custom paths / 경로 직접 지정:**

```bash
MPLBACKEND=Agg python main.py --data data/online_retail.xlsx --output outputs/
```

All 13 charts and 5 summary CSVs are saved to `outputs/`. 4 summary CSVs are tracked in git; `q5_top_customers.csv` has a `CustomerID` column and is local only (untracked, listed in `.gitignore`).
13개 차트와 5개 요약 CSV가 `outputs/` 에 저장된다. 요약 CSV 4개는 git으로 추적하고, 고객 ID 열(`CustomerID`)이 있는 `q5_top_customers.csv`는 로컬 전용이다(미추적, `.gitignore`).

---

## Outputs / 출력 파일

| File / 파일 | Description / 설명 |
|------------|-------------------|
| `q1_uk_vs_others.png` | Donut chart: UK (84.4%) vs Other Countries / UK vs 기타 국가 도넛 차트 |
| `q1_country_revenue.png` | Bar chart: all non-UK countries by revenue / 비-UK 전체 국가 매출 막대그래프 |
| `q1_country_revenue.csv` | Revenue and share % for all non-UK countries / 국가별 매출 및 비중 |
| `q2_monthly_revenue.png` | Line chart: monthly revenue Dec 2010 – Dec 2011 / 월별 매출 라인 차트 |
| `q2_monthly_revenue_bar.png` | Bar chart: same data, easier per-month comparison / 월별 매출 막대 차트 |
| `q2_monthly_revenue.csv` | Monthly revenue table / 월별 매출 테이블 |
| `q3_pareto.png` | Pareto chart: top 20% products → 78.2% of revenue / 파레토 차트 |
| `q3_top_products.png` | Top 20 products by revenue with frequency rank / 매출 Top 20 상품 |
| `q3_top_products.csv` | Top 20 products table / 상위 상품 테이블 |
| `q3_product_segments.png` | 4-quadrant scatter: revenue vs frequency per product / 상품 4분면 산점도 |
| `q4_order_value_histogram.png` | Order value distribution (capped at p99 = £4,792) / 주문 금액 히스토그램 |
| `q4_order_value_boxplot.png` | Box plot: order value spread / 주문 금액 박스플롯 |
| `q4_large_order_impact.csv` | Revenue share from orders above £500 / £1K / £5K / £10K / 대형 주문 영향 |
| `q5_top_customers.png` | Top 20 customers by revenue with order count / 매출 Top 20 고객 |
| `q5_top_customers.csv` (local only, not tracked) | Top 20 customers table, includes `CustomerID` / 상위 고객 테이블(고객 ID 열 포함) |
| `q5_customer_segments.png` | 4-quadrant scatter: VIP / Big Spender / Loyal / Casual / 고객 4분면 산점도 |
| `q5_customer_revenue_hist.png` | Customer revenue distribution (capped at p99) / 고객 매출 분포 히스토그램 |
| `q5_vip_seasonal.png` | VIP vs Non-VIP monthly revenue normalised 0–100 (both peak in Nov 2011) / VIP vs 일반 계절성 비교(둘 다 2011년 11월 최대) |

---

## Key Cross-Question Insights / 교차 인사이트

**1. November is the peak month for both VIP and non-VIP customers / VIP와 일반 고객 모두 11월에 매출이 가장 크다**
Overall revenue peaks in November 2011 (Q2). After the same-day cancellation rule, VIP and non-VIP customers also both have their highest monthly revenue in November 2011 (13.1% and 15.3% of each group's revenue). The cause of the peak was not tested. Before the rule, one large order cancelled on the same day made December 2011 look like the non-VIP peak.
전체 매출은 2011년 11월이 최대다(Q2). 같은 날 취소 상쇄 규칙 적용 후 VIP와 일반 고객도 모두 2011년 11월 월매출이 가장 크다(각 집단 매출의 13.1%, 15.3%). 피크의 원인은 검정하지 않았다. 규칙 적용 전에는 같은 날 취소된 대형 주문 한 건 때문에 2011년 12월이 일반 고객의 피크로 보였다.

**2. Concentration risk repeats at every level / 집중 리스크가 모든 레벨에서 반복된다**
- Q1: 1 country (UK) = 84.4% of revenue / 1개국 = 매출의 84.4%
- Q3: Top 20% of products = 78.2% of revenue / 상위 20% 상품 = 매출의 78.2%
- Q5: Top 20% of customers = 73.9% of identified-customer revenue / 상위 20% 고객 = ID가 있는 고객 매출의 73.9%

The business is structurally dependent on a small group at every dimension.
비즈니스가 모든 차원에서 소수에게 구조적으로 의존하고 있다.

**3. Large orders (Q4) and the Big Spender segment (Q5) / 대형 주문(Q4)과 Big Spender 구간(Q5)**
Orders above £5,000 (182 orders, 0.9%) account for 16.7% of revenue; orders above the 99th percentile (£4,792; 199 orders, 1.0%) account for 17.5%.
The data has no customer-type column, so whether these are wholesale or B2B buyers is an inference from order size, not a finding. The link between these orders and the High Rev / Low Freq "Big Spender" segment was not computed.
£5,000 초과 주문(182건, 0.9%)이 매출의 16.7%, 99분위(£4,792) 초과 주문(199건, 1.0%)이 17.5%를 차지한다.
고객 유형 열이 없어 이들이 도매·B2B 구매자인지는 주문 금액에서 나온 추정일 뿐 확인된 사실이 아니다. 이 주문들과 고매출·저빈도 "Big Spender" 구간의 연결은 계산하지 않았다.

---

## Cancellation rule sensitivity / 취소 상쇄 규칙 민감도

`clean(df, cancel_offset=...)` can be run with no cancellation rule (A), the default same-day rule (B), or matching across all days (C). B is used everywhere above.
`clean(df, cancel_offset=...)`는 규칙 없음(A), 기본 같은 날 규칙(B), 날짜 무관 짝짓기(C)로 실행할 수 있다. 위의 모든 숫자는 B 기준이다.

| Metric / 지표 | A: none (`None`) | **B: same day (default)** | C: any day (`"any_day"`) |
|---|---|---|---|
| Cleaned rows / 정제 후 행 | 529,597 | **528,997** | 526,810 |
| Q1 UK share / 영국 비중 | 84.64% | **84.38%** | 84.37% |
| Q2 Dec 2010 / Nov 2011 / Dec 2011 | £823,746 / £1,508,531 / £638,793 | **£821,870 / £1,500,763 / £469,785** | £814,999 / £1,494,487 / £469,435 |
| Q2 growth Dec 2010 → Nov 2011 | 83.1% | **82.6%** | 83.4% |
| Q3 top 20% products / share | 804 of 4,020 / 78.7% | **803 of 4,019 / 78.2%** | 802 of 4,012 / 78.2% |
| Q4 orders / median / mean | 19,942 / £303.85 / £534.03 | **19,873 / £303.78 / £521.05** | 19,804 / £302.86 / £517.40 |
| Q4 orders > £5,000 (share of revenue) | 184 (18.56%) | **182 (16.72%)** | 178 (16.47%) |
| Q5 customers / top 20% share | 4,333 / 74.6% | **4,331 / 73.9%** | 4,322 / 73.8% |
| Peak month VIP / non-VIP | Nov 2011 / **Dec 2011** | **Nov 2011 / Nov 2011** | Nov 2011 / Nov 2011 |

The same-day rule also lowers January 2011 revenue (£691,365 → £613,607), because another large order that month was cancelled on the same day; `q2_monthly_revenue.csv` and the Q2 charts already reflect this.
같은 날 상쇄 규칙은 2011년 1월 매출도 낮춘다(£691,365 → £613,607). 그 달에도 같은 날 취소된 대형 주문이 있었기 때문이며, `q2_monthly_revenue.csv`와 Q2 차트에 이미 반영돼 있다.

**Limitations of the rule / 규칙의 한계**
- Cancellations without a `CustomerID` (383 rows) cannot be paired. / `CustomerID`가 없는 취소(383행)는 짝지을 수 없다.
- Partial cancellations (a different quantity or price) are not removed; 6,117 cancellation rows with a `CustomerID` have no exact earlier sale on any day. / 수량이나 단가가 다른 부분 취소는 지우지 않는다. `CustomerID`가 있는 취소 6,117행은 날짜와 관계없이 정확히 대응하는 이전 판매가 없다.
- Cancellations of orders placed before the data starts (Dec 2010) cannot be paired. / 데이터 시작(2010년 12월) 이전 주문의 취소는 짝지을 수 없다.
- The rule was added after the analysis, once the largest order turned out to be a same-day cancellation; it was not part of the original EDA plan. / 이 규칙은 분석 뒤, 가장 큰 주문이 같은 날 취소된 주문임을 확인하고 추가했다. 원래 EDA 계획에는 없었다.
- (Segmentation) The product quadrants split at the median with `>=` (notebook cell 74), while customer VIP status uses `>` (above the median, cell 114); the thresholds differ, and changing them changes the segment sizes. / (구간 나누기) 상품 4분면은 중앙값 이상(`>=`, 셀 74), 고객 VIP는 중앙값 초과(`>`, 셀 114)로 나눠 기준이 다르며, 기준을 바꾸면 구간 크기가 달라진다.

---

## Tech Stack / 기술 스택

- Python 3.12
- pandas, openpyxl
- matplotlib, seaborn
