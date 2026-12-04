"""Hong Kong market API methods grouped by ftshare-doc."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from ..endpoints import ENDPOINTS


class HkApiMixin:
    """Endpoint methods for the hk ftshare-doc topic."""

    def hk_candlesticks(
        self,
        trade_code: Any | None = None,
        interval_unit: Any | None = None,
        until_date: Any | None = None,
        since_date: Any | None = None,
        interval_value: Any | None = None,
        limit: Any | None = None,
        adjust_kind: Any | None = None,
        *,
        raw: bool = False,
        fields: Sequence[str] | str | None = None,
        as_dataframe: bool = True,
        **kwargs: Any,
    ) -> Any:
        """港股K线."""
        params = {'trade_code': trade_code, 'interval_unit': interval_unit, 'until_date': until_date, 'since_date': since_date, 'interval_value': interval_value, 'limit': limit, 'adjust_kind': adjust_kind}
        params.update(kwargs)
        return self._call_endpoint('hk_candlesticks', raw=raw, fields=fields, as_dataframe=as_dataframe, **params)

    def hk_market_announcements(
        self,
        keyword: Any | None = None,
        category: Any | None = None,
        stock_code: Any | None = None,
        start_date: Any | None = None,
        end_date: Any | None = None,
        page: int | None = None,
        page_size: int | None = None,
        limit: int | None = None,
        all_pages: bool = False,
        max_pages: int | None = None,
        *,
        raw: bool = False,
        fields: Sequence[str] | str | None = None,
        as_dataframe: bool = True,
        **kwargs: Any,
    ) -> Any:
        """港股公告列表.

        Endpoint: ``api/v2/market/data/announcements/hk-market-announcements``.
        Method: ``GET``.
        Documented endpoint: ``hk_market_announcements``.

        Args:
            keyword: 标题关键词，只匹配简体标题，最多 60 字符 (type: string; required: N).
            category: 港交所分类：5 位码、完整简体名或短别名，逗号多选，最多 20 个 (type: string; required: N).
            stock_code: 港股主代码，支持裸码、``.HK``、``.XHKG``、``HK:`` 前缀 (type: string; required: N).
            start_date: 公告日期起点 YYYYMMDD；只传 start_date 时为单日查询 (type: string; required: N).
            end_date: 公告日期终点 YYYYMMDD；只给 end_date 返回 400 (type: string; required: N).
            page: Page number, starting from 1. If omitted, the server default is used unless ``limit`` or ``all_pages`` is set.
            page_size: Rows per page. The SDK validates this against the endpoint-specific maximum.
            limit: Maximum number of rows to return. The SDK may fetch multiple pages to satisfy this limit.
            all_pages: Fetch and combine pages until the server reports the last page.
            max_pages: Optional safety cap for ``all_pages``.
            raw: Return the decoded JSON payload without tabular extraction.
            fields: Optional field list or comma-separated field string applied after extraction.
            as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
            **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

        Returns:
            A pandas ``DataFrame`` by default, Python rows when
            ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
            payloads when multi-page fetching is used with ``raw=True``。不带
            ``stock_code`` 时未传日期默认近 1 年、显式日期跨度最长 1 年；带
            ``stock_code`` 时不限跨度。
        """
        request_params = {
            'keyword': keyword,
            'category': category,
            'stock_code': stock_code,
            'start_date': start_date,
            'end_date': end_date,
        }
        request_params.update(kwargs)
        return self.get_paginated(
            ENDPOINTS['hk_market_announcements'].path,
            page=page,
            page_size=page_size,
            limit=limit,
            all_pages=all_pages,
            max_pages=max_pages,
            max_page_size=ENDPOINTS['hk_market_announcements'].max_page_size,
            raw=raw,
            fields=fields,
            as_dataframe=as_dataframe,
            **request_params,
        )

    def hk_periodic_announcements(
        self,
        keyword: Any | None = None,
        report_type: Any | None = None,
        stock_code: Any | None = None,
        start_date: Any | None = None,
        end_date: Any | None = None,
        page: int | None = None,
        page_size: int | None = None,
        limit: int | None = None,
        all_pages: bool = False,
        max_pages: int | None = None,
        *,
        raw: bool = False,
        fields: Sequence[str] | str | None = None,
        as_dataframe: bool = True,
        **kwargs: Any,
    ) -> Any:
        """港股定期公告列表.

        Endpoint: ``api/v2/market/data/announcements/hk-periodic-announcements``.
        Method: ``GET``.
        Documented endpoint: ``hk_periodic_announcements``.

        Args:
            keyword: 标题关键词，只匹配简体标题，最多 60 字符 (type: string; required: N).
            report_type: ``annual`` / ``semi_annual`` / ``quarterly``；不传为三类全部 (type: string; required: N).
            stock_code: 港股主代码，支持裸码、``.HK``、``.XHKG``、``HK:`` 前缀 (type: string; required: N).
            start_date: 公告日期起点 YYYYMMDD；只传 start_date 时为单日查询 (type: string; required: N).
            end_date: 公告日期终点 YYYYMMDD；只给 end_date 返回 400 (type: string; required: N).
            page: Page number, starting from 1. If omitted, the server default is used unless ``limit`` or ``all_pages`` is set.
            page_size: Rows per page. The SDK validates this against the endpoint-specific maximum.
            limit: Maximum number of rows to return. The SDK may fetch multiple pages to satisfy this limit.
            all_pages: Fetch and combine pages until the server reports the last page.
            max_pages: Optional safety cap for ``all_pages``.
            raw: Return the decoded JSON payload without tabular extraction.
            fields: Optional field list or comma-separated field string applied after extraction.
            as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
            **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

        Returns:
            A pandas ``DataFrame`` by default, Python rows when
            ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
            payloads when multi-page fetching is used with ``raw=True``。同一
            公告涉及多个报告类型且未指定 ``report_type`` 时，按
            ``annual > semi_annual > quarterly`` 取第一个。
        """
        request_params = {
            'keyword': keyword,
            'report_type': report_type,
            'stock_code': stock_code,
            'start_date': start_date,
            'end_date': end_date,
        }
        request_params.update(kwargs)
        return self.get_paginated(
            ENDPOINTS['hk_periodic_announcements'].path,
            page=page,
            page_size=page_size,
            limit=limit,
            all_pages=all_pages,
            max_pages=max_pages,
            max_page_size=ENDPOINTS['hk_periodic_announcements'].max_page_size,
            raw=raw,
            fields=fields,
            as_dataframe=as_dataframe,
            **request_params,
        )

    def stk_ah_comparison(self, hk_code: Any | None = None, ts_code: Any | None = None, trade_date: Any | None = None, start_date: Any | None = None, end_date: Any | None = None, page: int | None = None, page_size: int | None = None, limit: int | None = None, all_pages: bool = False, max_pages: int | None = None, *, raw: bool = False, fields: Sequence[str] | str | None = None, as_dataframe: bool = True, **kwargs: Any) -> Any:
        """AH股对比."""
        params = {'hk_code': hk_code, 'ts_code': ts_code, 'trade_date': trade_date, 'start_date': start_date, 'end_date': end_date}
        params.update(kwargs)
        return self.get_paginated(ENDPOINTS['stk_ah_comparison'].path, page=page, page_size=page_size, limit=limit, all_pages=all_pages, max_pages=max_pages, max_page_size=1000, raw=raw, fields=fields, as_dataframe=as_dataframe, **params)

    def hsi_daily_weight(self, trade_date: Any | None = None, start_date: Any | None = None, end_date: Any | None = None, index_slug: Any | None = None, stock_code: Any | None = None, page: int | None = None, page_size: int | None = None, limit: int | None = None, all_pages: bool = False, max_pages: int | None = None, *, raw: bool = False, fields: Sequence[str] | str | None = None, as_dataframe: bool = True, **kwargs: Any) -> Any:
        """恒生指数每日权重."""
        params = {'trade_date': trade_date, 'start_date': start_date, 'end_date': end_date, 'index_slug': index_slug, 'stock_code': stock_code}
        params.update(kwargs)
        return self.get_paginated(ENDPOINTS['hsi_daily_weight'].path, page=page, page_size=page_size, limit=limit, all_pages=all_pages, max_pages=max_pages, raw=raw, fields=fields, as_dataframe=as_dataframe, **params)
