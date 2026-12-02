"""Tests for the cancellation-offset cleaning rule (synthetic data only).
취소 상쇄 정제 규칙 테스트 (합성 데이터만 사용).

All IDs, invoice numbers and product codes below are made up.
아래의 ID, 인보이스 번호, 상품 코드는 모두 임의로 만든 값이다.
"""

from __future__ import annotations

import pandas as pd
import pytest

from pipeline.clean import _remove_cancelled_sales, clean


def _row(invoice, code, qty, price, ts, customer=1.0, country="United Kingdom"):
    return {
        "InvoiceNo": invoice,
        "StockCode": code,
        "Description": f"ITEM {code}",
        "Quantity": qty,
        "InvoiceDate": pd.Timestamp(ts),
        "UnitPrice": price,
        "CustomerID": customer,
        "Country": country,
    }


def _df(rows):
    df = pd.DataFrame(rows)
    df["CustomerID"] = df["CustomerID"].astype("Float64")
    return df


def test_same_day_exact_offset_is_removed():
    df = _df([
        _row("S1", "P1", 10, 2.0, "2011-01-05 09:00"),
        _row("C1", "P1", -10, 2.0, "2011-01-05 09:30"),
        _row("S2", "P2", 3, 1.0, "2011-01-05 10:00"),
    ])
    out = _remove_cancelled_sales(df)
    assert list(out["InvoiceNo"]) == ["C1", "S2"]  # sale removed, cancel row kept


def test_other_day_offset_kept_for_same_day_removed_for_any_day():
    df = _df([
        _row("S1", "P1", 10, 2.0, "2011-01-05 09:00"),
        _row("C1", "P1", -10, 2.0, "2011-01-06 09:00"),
    ])
    assert "S1" in set(_remove_cancelled_sales(df, scope="same_day")["InvoiceNo"])
    assert "S1" not in set(_remove_cancelled_sales(df, scope="any_day")["InvoiceNo"])


@pytest.mark.parametrize("cancel_qty, cancel_price", [(-5, 2.0), (-10, 2.5)])
def test_quantity_or_price_mismatch_is_kept(cancel_qty, cancel_price):
    df = _df([
        _row("S1", "P1", 10, 2.0, "2011-01-05 09:00"),
        _row("C1", "P1", cancel_qty, cancel_price, "2011-01-05 09:30"),
    ])
    assert "S1" in set(_remove_cancelled_sales(df)["InvoiceNo"])


def test_missing_customer_id_is_kept():
    df = _df([
        _row("S1", "P1", 10, 2.0, "2011-01-05 09:00", customer=None),
        _row("C1", "P1", -10, 2.0, "2011-01-05 09:30", customer=None),
    ])
    assert "S1" in set(_remove_cancelled_sales(df)["InvoiceNo"])


def test_cancellation_before_sale_is_not_matched():
    df = _df([
        _row("C1", "P1", -10, 2.0, "2011-01-05 08:00"),
        _row("S1", "P1", 10, 2.0, "2011-01-05 09:00"),
    ])
    assert "S1" in set(_remove_cancelled_sales(df)["InvoiceNo"])


def test_a_sale_row_is_matched_only_once():
    df = _df([
        _row("S1", "P1", 10, 2.0, "2011-01-05 09:00"),
        _row("C1", "P1", -10, 2.0, "2011-01-05 09:30"),
        _row("C2", "P1", -10, 2.0, "2011-01-05 09:45"),
    ])
    out = _remove_cancelled_sales(df)
    assert "S1" not in set(out["InvoiceNo"])
    assert len(out) == 2  # only one sale row existed to remove


def test_nearest_earlier_sale_is_chosen():
    df = _df([
        _row("S1", "P1", 10, 2.0, "2011-01-05 08:00"),
        _row("S2", "P1", 10, 2.0, "2011-01-05 09:00"),
        _row("C1", "P1", -10, 2.0, "2011-01-05 09:30"),
    ])
    assert set(_remove_cancelled_sales(df)["InvoiceNo"]) == {"S1", "C1"}


def test_unknown_scope_raises():
    with pytest.raises(ValueError):
        _remove_cancelled_sales(_df([_row("S1", "P1", 1, 1.0, "2011-01-05")]), scope="week")


def test_clean_default_and_none_option():
    # clean() drops letter-prefixed non-sales invoices, so sales use made-up numeric invoices.
    # clean()은 문자 접두사 인보이스를 비판매로 지우므로 판매에는 임의의 숫자 인보이스를 쓴다.
    df = _df([
        _row("900001", "P1", 10, 2.0, "2011-01-05 09:00"),
        _row("C900001", "P1", -10, 2.0, "2011-01-05 09:30"),
        _row("900002", "P2", 3, 1.0, "2011-01-05 10:00"),
    ])
    assert list(clean(df)["InvoiceNo"]) == ["900002"]
    # cancel_offset=None keeps the behaviour before this rule: only the C row is dropped.
    assert list(clean(df, cancel_offset=None)["InvoiceNo"]) == ["900001", "900002"]
    assert list(clean(df, cancel_offset="any_day")["InvoiceNo"]) == ["900002"]
