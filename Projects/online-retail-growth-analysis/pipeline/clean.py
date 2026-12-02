"""Data cleaning pipeline.
데이터 정제 파이프라인.

All cleaning rules are derived from EDA findings in notebooks/business_eda.ipynb.
모든 정제 규칙은 notebooks/business_eda.ipynb의 EDA 결과에서 도출됐다.

Each rule is a small, focused function with a WHY comment explaining the
business/data reason for the transformation.
각 규칙은 작고 단일 목적의 함수이며, 변환 이유를 WHY 주석으로 설명한다.

Public API
----------
clean(df, cancel_offset)         -> df_clean  : global filters, safe for Q1–Q4
                                                (cancel_offset: "same_day" default, "any_day", or None)
get_customer_df(df_clean)        -> cust_df   : Q5-only subset (CustomerID required)
remove_non_product_descriptions  -> df        : Q3-only filter
remove_cancelled_sales(df, scope)-> df        : drop sale rows reversed exactly by a cancellation
                                                (used inside clean(); public for the EDA notebook)
"""

from __future__ import annotations

import logging

import pandas as pd

logger = logging.getLogger(__name__)

# Country name normalisation map: raw value → standardised name.
# Handles alternative names and abbreviations found in the dataset.
# 데이터셋에서 발견된 대체 국가명 및 약어를 표준 이름으로 매핑한다.
COUNTRY_NAME_MAP: dict[str, str] = {
    "EIRE": "Ireland",  # Irish-language name for Ireland / 아일랜드어 국가명
    "RSA": "South Africa",  # outdated abbreviation / 옛 약어
}

# Country values that are not real countries and should be removed.
# These rows cannot be attributed to any specific market.
# 실제 국가가 아닌 값들 — 특정 시장에 귀속시킬 수 없어 제거한다.
NON_COUNTRY_VALUES: frozenset[str] = frozenset(
    {
        "Unspecified",
        "European Community",
    }
)

# Non-product Description values identified during Q3 EDA (top-revenue list inspection).
# Internal charges, shipping fees, and accounting entries — not sellable items.
# Q3 EDA에서 상위 매출 목록 검토 중 발견된 비상품 Description 값들.
NON_PRODUCT_DESC: frozenset[str] = frozenset(
    {
        "DOTCOM POSTAGE",
        "POSTAGE",
        "CARRIAGE",
        "Manual",
        "AMAZON FEE",
        "Adjust bad debt",
    }
)


# ---------------------------------------------------------------------------
# Individual cleaning steps (private)
# 개별 정제 단계 (내부 함수)
# ---------------------------------------------------------------------------


CANCEL_OFFSET_SCOPES: tuple[str, ...] = ("same_day", "any_day")


def remove_cancelled_sales(df: pd.DataFrame, scope: str = "same_day") -> pd.DataFrame:
    """Remove sale rows that a later cancellation reverses exactly.
    이후 취소 행이 정확히 되돌린 판매 행을 제거한다.

    A sale row is matched to a cancellation row (InvoiceNo starting with 'C') when
    both have the same CustomerID and StockCode, the cancelled Quantity is the exact
    negative of the sale Quantity, the UnitPrice is equal, and the sale happened at or
    before the cancellation. With scope="same_day" the two must also fall on the same
    calendar date; scope="any_day" drops that condition. Each sale row is matched at
    most once, to the nearest earlier sale. Only the matched sale rows are removed;
    the cancellation rows themselves are removed later by the Quantity filter.
    판매 행과 취소 행('C' 접두사)이 같은 CustomerID·StockCode, 정확히 반대인 수량,
    같은 단가를 가지고 판매가 취소보다 먼저(같거나 이른 시각)일 때 짝짓는다.
    scope="same_day"는 같은 날짜만, "any_day"는 날짜 조건 없이 짝짓는다. 판매 행은
    한 번만, 가장 가까운 이전 판매와 짝지으며, 짝지어진 판매 행만 지운다
    (취소 행은 뒤의 Quantity 필터가 지운다).

    WHY: Revenue is reported on a gross basis, so a sale that was cancelled for the
    same amount stays in the totals. In this dataset the single largest order was
    cancelled for the same amount on the same day, and that one order alone moved the
    December 2011 monthly revenue, the Q4 large-order shares and the non-VIP monthly
    peak. Removing exact same-day reversals keeps orders that never really happened
    out of the analysis while leaving partial cancellations and guest rows (no
    CustomerID, so they cannot be matched) untouched.
    매출은 총매출 기준이라 같은 금액으로 취소된 판매도 합계에 남는다. 이 데이터에서는
    가장 큰 주문 한 건이 같은 날 같은 금액으로 취소됐는데, 그 한 건이 2011년 12월
    월매출, Q4 대형 주문 비중, 비VIP 월별 피크를 바꿨다. 같은 날 정확히 상쇄된 판매만
    지워 실제로 성립하지 않은 주문을 분석에서 뺀다. 부분 취소와 CustomerID가 없는
    행(짝지을 수 없음)은 그대로 둔다.

    Args:
        df: DataFrame that still contains the cancellation rows (run before the
            Quantity filter). / 취소 행이 아직 남아 있는 DataFrame (Quantity 필터 전).
        scope: "same_day" (default) or "any_day". / "same_day"(기본) 또는 "any_day".

    Returns:
        DataFrame without the matched sale rows. / 짝지어진 판매 행이 제거된 DataFrame.
    """
    if scope not in CANCEL_OFFSET_SCOPES:
        raise ValueError(f"scope must be one of {CANCEL_OFFSET_SCOPES}, got {scope!r}")

    is_cancel = df["InvoiceNo"].astype(str).str.startswith("C")
    known = df["CustomerID"].notna()
    keys = ["CustomerID", "StockCode", "Quantity", "UnitPrice"]
    cancels = df.loc[is_cancel & known, keys + ["InvoiceDate"]].copy()
    sales = df.loc[~is_cancel & known & (df["Quantity"] > 0), keys + ["InvoiceDate"]].copy()
    if cancels.empty or sales.empty:
        logger.info("remove_cancelled_sales(%s): removed 0 rows", scope)
        return df

    cancels["Quantity"] = -cancels["Quantity"]
    cancels["_cancel_row"] = cancels.index
    sales["_sale_row"] = sales.index
    cand = cancels.merge(sales, on=keys, suffixes=("_cancel", "_sale"))
    cand = cand[cand["InvoiceDate_sale"] <= cand["InvoiceDate_cancel"]]
    if scope == "same_day":
        cand = cand[cand["InvoiceDate_sale"].dt.normalize() == cand["InvoiceDate_cancel"].dt.normalize()]
    # Earliest cancellation first; for each one, the nearest earlier sale first.
    # 이른 취소부터, 각 취소에 대해 가장 가까운 이전 판매부터 짝짓는다.
    cand = cand.sort_values(
        ["InvoiceDate_cancel", "_cancel_row", "InvoiceDate_sale", "_sale_row"],
        ascending=[True, True, False, True],
    )

    used_cancels: set = set()
    used_sales: set = set()
    for cancel_row, sale_row in zip(cand["_cancel_row"], cand["_sale_row"]):
        if cancel_row in used_cancels or sale_row in used_sales:
            continue
        used_cancels.add(cancel_row)
        used_sales.add(sale_row)

    removed = df.loc[sorted(used_sales)]
    logger.info(
        "remove_cancelled_sales(%s): removed %d sale rows (%d invoices, %.2f revenue)",
        scope,
        len(removed),
        removed["InvoiceNo"].nunique(),
        float((removed["Quantity"] * removed["UnitPrice"]).sum()),
    )
    return df.drop(index=list(used_sales))


# Kept for backward compatibility; use the public name remove_cancelled_sales().
# 하위 호환용 별칭. 공개 이름 remove_cancelled_sales()를 쓸 것.
_remove_cancelled_sales = remove_cancelled_sales


def _remove_non_positive_quantity(df: pd.DataFrame) -> pd.DataFrame:
    """Remove rows where Quantity <= 0.
    Quantity가 0 이하인 행을 제거한다.

    WHY: Negative quantities represent cancellation/return rows (InvoiceNo starts
    with 'C'). Zero-quantity rows carry no revenue and are noise. Retaining them
    would double-count cancelled transactions in revenue totals.
    음수 Quantity는 취소/반품 행을 나타낸다. 0인 행은 매출이 없는 노이즈다.
    유지하면 취소 거래가 매출 집계에서 이중 계산된다.
    """
    before = len(df)
    df = df[df["Quantity"] > 0]
    logger.debug("remove_non_positive_quantity: dropped %d rows", before - len(df))
    return df


def _remove_non_positive_price(df: pd.DataFrame) -> pd.DataFrame:
    """Remove rows where UnitPrice <= 0.
    UnitPrice가 0 이하인 행을 제거한다.

    WHY: UnitPrice = 0 rows are stock-adjustment or internal records (often paired
    with missing CustomerID and unusual Descriptions such as 'amazon'). Two rows
    have a negative UnitPrice — data entry errors. Neither contributes meaningful
    revenue and both distort analysis.
    UnitPrice = 0인 행은 재고 조정 또는 내부 기록이다. 음수 UnitPrice 2건은
    데이터 입력 오류다. 둘 다 의미 있는 매출이 없고 분석을 왜곡한다.
    """
    before = len(df)
    df = df[df["UnitPrice"] > 0]
    logger.debug("remove_non_positive_price: dropped %d rows", before - len(df))
    return df


def _normalize_country_names(df: pd.DataFrame) -> pd.DataFrame:
    """Standardise alternative country names and abbreviations.
    대체 국가명 및 약어를 표준 이름으로 통일한다.

    WHY: The dataset uses 'EIRE' (Irish name for Ireland) and 'RSA' (outdated
    abbreviation for South Africa). These are the same markets as 'Ireland' and
    'South Africa' and should be grouped together for consistent country-level analysis.
    데이터셋에 'EIRE'(아일랜드어 국가명)와 'RSA'(남아공 옛 약어)가 사용됐다.
    국가별 분석 시 동일 시장으로 집계되도록 표준 이름으로 통일한다.
    """
    before_unique = df["Country"].nunique()
    df = df.copy()
    df["Country"] = df["Country"].replace(COUNTRY_NAME_MAP)
    logger.debug(
        "normalize_country_names: %d → %d unique countries",
        before_unique,
        df["Country"].nunique(),
    )
    return df


def _remove_non_country_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Remove rows whose Country value is not a real country.
    실제 국가가 아닌 Country 값을 가진 행을 제거한다.

    WHY: 'Unspecified' and 'European Community' cannot be attributed to any
    specific market. Including them distorts country-level revenue analysis
    (e.g., Q1 country ranking, UK vs Others split).
    'Unspecified'와 'European Community'는 특정 시장에 귀속시킬 수 없다.
    포함 시 Q1 국가별 매출 순위와 UK vs Others 비중이 왜곡된다.
    """
    before = len(df)
    df = df[~df["Country"].isin(NON_COUNTRY_VALUES)]
    logger.debug("remove_non_country_rows: dropped %d rows", before - len(df))
    return df


def _remove_non_sales_invoices(df: pd.DataFrame) -> pd.DataFrame:
    """Remove accounting journal entries identified by a letter-prefix InvoiceNo.
    알파벳 접두사 InvoiceNo로 식별되는 회계 분개 행을 제거한다.

    WHY: Three rows have an InvoiceNo starting with 'A',
    Description = 'Adjust bad debt', StockCode = 'B'. These are accounting
    write-offs, not real transactions. They survive the Quantity/UnitPrice filters
    (Quantity=1, UnitPrice=£11,062) and must be removed explicitly.
    C-prefix rows (cancellations) are already removed by the Quantity filter,
    so the regex targets every letter-prefix EXCEPT 'C'.
    A-prefix 인보이스 3건은 대손 상각 회계 처리 항목으로 실제 거래가 아니다.
    Quantity=1, UnitPrice=£11,062이라 현재 필터를 통과하므로 별도 제거가 필요하다.
    C-prefix 행은 Quantity 필터로 이미 제거되므로 정규식은 C를 제외한다.
    """
    before = len(df)
    mask = df["InvoiceNo"].astype(str).str.match(r"^[A-BD-Za-bd-z]")
    df = df[~mask]
    logger.debug("remove_non_sales_invoices: dropped %d rows", before - len(df))
    return df


def _create_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """Add a Revenue column: Quantity x UnitPrice.
    Revenue 컬럼 추가: Quantity x UnitPrice.

    WHY: Revenue is not present in the raw dataset and is the primary metric
    for Q1-Q5. Creating it once here ensures every downstream function uses
    a consistent definition.
    Revenue는 원본 데이터셋에 없는 파생 컬럼이다. Q1~Q5의 핵심 지표이므로
    여기서 한 번만 생성해 모든 하위 함수에서 일관된 정의를 사용하도록 한다.
    """
    df = df.copy()
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    return df


# ---------------------------------------------------------------------------
# Public API
# 공개 API
# ---------------------------------------------------------------------------


def clean(df: pd.DataFrame, cancel_offset: str | None = "same_day") -> pd.DataFrame:
    """Apply all global cleaning rules and return a sales-ready DataFrame.
    전역 정제 규칙을 모두 적용하고 분석 준비된 DataFrame을 반환한다.

    Rules applied (see EDA Section 9-1):
        1. Normalise country names  (EIRE → Ireland, RSA → South Africa)
        2. Remove non-country rows  (Unspecified, European Community)
        3. Remove sale rows reversed exactly by a cancellation
           (same customer, product, opposite quantity, same price; same day by default)
        4. Remove Quantity <= 0     (cancellations / returns)
        5. Remove UnitPrice <= 0    (stock adjustments / data errors)
        6. Remove non-sales InvoiceNo prefixes (accounting entries)
        7. Create Revenue = Quantity x UnitPrice
    적용 규칙 (EDA 섹션 9-1 참조):
        1. 국가명 표준화 (EIRE → Ireland, RSA → South Africa)
        2. 비국가 행 제거 (Unspecified, European Community)
        3. 취소 행이 정확히 되돌린 판매 행 제거
           (같은 고객·상품, 반대 수량, 같은 단가, 기본은 같은 날)
        4. Quantity <= 0 제거 (취소/반품)
        5. UnitPrice <= 0 제거 (재고 조정/데이터 오류)
        6. 비판매 InvoiceNo 접두사 제거 (회계 분개)
        7. Revenue = Quantity x UnitPrice 생성

    cancel_offset selects rule 3: "same_day" (default), "any_day" (sensitivity
    check), or None (skip rule 3, the behaviour before this rule was added).
    cancel_offset은 규칙 3을 고른다: "same_day"(기본), "any_day"(민감도 확인용),
    None(규칙 3을 건너뜀, 이 규칙을 넣기 전의 동작).

    CustomerID NaN rows are intentionally retained — confirmed as guest purchases
    (EDA 8-2) and contribute to Q1-Q4 revenue. Use get_customer_df() to exclude them.
    CustomerID NaN 행은 의도적으로 유지된다. EDA 8-2에서 게스트 구매로 확인됐으며
    Q1~Q4 매출에 포함된다. Q5에서만 제외하려면 get_customer_df()를 사용할 것.

    Args:
        df: Raw DataFrame from load.load_raw().
            load.load_raw() 의 출력 원본 DataFrame.

    Returns:
        Cleaned DataFrame with a Revenue column added.
        Revenue 컬럼이 추가된 정제된 DataFrame.
    """
    logger.info("Starting cleaning pipeline — %d input rows", len(df))
    df = _normalize_country_names(df)
    df = _remove_non_country_rows(df)
    if cancel_offset is not None:
        df = remove_cancelled_sales(df, scope=cancel_offset)
    df = _remove_non_positive_quantity(df)
    df = _remove_non_positive_price(df)
    df = _remove_non_sales_invoices(df)
    df = _create_revenue(df)
    logger.info("Cleaning complete — %d rows remain", len(df))
    return df


def get_customer_df(df: pd.DataFrame) -> pd.DataFrame:
    """Return a subset restricted to identified customers (CustomerID not NaN).
    CustomerID가 있는 행만 남긴 서브셋을 반환한다 (Q5 전용).

    WHY: ~25% of rows have no CustomerID (confirmed guest purchases in EDA 8-2).
    Q5 (customer value analysis) requires individual attribution, so anonymous rows
    must be excluded. This filter is NOT applied globally — guest transactions still
    count toward Q1-Q4 revenue totals.
    행의 약 25%는 CustomerID가 없다 (EDA 8-2에서 게스트 구매로 확인).
    Q5는 개인 고객 단위 집계가 필요하므로 익명 행을 제외해야 한다.
    이 필터는 전역 적용되지 않는다. 게스트 거래는 Q1~Q4 매출 합계에 포함된다.

    Args:
        df: Output of clean(). / clean() 의 출력.

    Returns:
        DataFrame with CustomerID NaN rows removed.
        CustomerID NaN 행이 제거된 DataFrame.
    """
    before = len(df)
    cust_df = df[df["CustomerID"].notna()].copy()
    logger.info(
        "get_customer_df: %d → %d rows (%d guest rows excluded)",
        before,
        len(cust_df),
        before - len(cust_df),
    )
    return cust_df


def remove_non_product_descriptions(df: pd.DataFrame) -> pd.DataFrame:
    """Remove known non-product Description values (Q3 product analysis only).
    알려진 비상품 Description 값을 제거한다 (Q3 상품 분석 전용).

    WHY: The top-revenue product list (Q3 EDA) contains internal charges and fees
    (DOTCOM POSTAGE, POSTAGE, CARRIAGE, Manual, AMAZON FEE, Adjust bad debt).
    These inflate product revenue rankings and must be excluded before product-level
    analysis. They are NOT removed globally because they represent real revenue for
    the business as a whole.
    Q3 EDA 상위 매출 목록에 내부 수수료 및 배송비가 포함됐다. 이 항목들은 상품
    매출 순위를 왜곡하므로 상품 분석 전 제거해야 한다. 비즈니스 전체 매출 관점에서는
    실제 수익에 해당하므로 전역 제거하지 않는다.

    Args:
        df: Cleaned DataFrame (output of clean()). / clean() 의 출력.

    Returns:
        DataFrame with non-product rows removed.
        비상품 행이 제거된 DataFrame.
    """
    before = len(df)
    df = df[~df["Description"].isin(NON_PRODUCT_DESC)]
    logger.debug("remove_non_product_descriptions: dropped %d rows", before - len(df))
    return df
