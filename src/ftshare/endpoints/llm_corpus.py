"""LLM corpus endpoints generated from ftshare-doc."""

from __future__ import annotations

from .types import Endpoint, build_endpoints


ENDPOINTS: dict[str, Endpoint] = build_endpoints({
    'market_announcements': {
        'path': 'api/v2/market/data/announcements/market-announcements',
        'title': '全市场公告列表',
        'doc_file': '全市场公告列表.md',
        'original_api': 'market_v2_announcements_market_announcements',
        'params': ('keyword', 'category', 'stock_code', 'start_date', 'end_date', 'plate', 'column_type', 'page', 'page_size'),
        'max_page_size': 500,
    },
    'parsed_industry_reports': {
        'path': 'api/v3/market/data/industry-reports',
        'title': '解析后行业研报',
        'doc_file': '解析后行业研报.md',
        'original_api': 'industry_reports',
        'params': ('start_date', 'end_date', 'sw_l1_code', 'sw_l2_code', 'page', 'page_size'),
    },
    'parsed_industry_reports_preview': {
        'path': 'api/v3/market/data/industry-reports/preview',
        'title': '解析后行业研报预览',
        'doc_file': '解析后行业研报.md',
        'original_api': 'industry_reports_preview',
        'params': ('download_url',),
    },
    'parsed_stock_reports': {
        'path': 'api/v3/market/data/stock-reports',
        'title': '解析后个股研报',
        'doc_file': '解析后个股研报.md',
        'original_api': 'stock_reports_v3',
        'params': ('stock_code', 'start_date', 'end_date', 'report_type', 'download_url', 'page', 'page_size'),
    },
    'parsed_stock_reports_preview': {
        'path': 'api/v3/market/data/stock-reports/preview',
        'title': '解析后个股研报预览',
        'doc_file': '解析后个股研报.md',
        'original_api': 'stock_reports_preview',
        'params': ('download_url',),
    },
    'periodic_reports': {
        'path': 'api/v2/market/data/announcements/periodic-reports',
        'title': '定期报告列表',
        'doc_file': '定期报告列表.md',
        'original_api': 'market_v2_announcements_periodic_reports',
        'params': ('stock_code', 'report_type', 'report_year', 'document_variant', 'page', 'page_size'),
        'max_page_size': 500,
    },
    'semantic_search_news': {
        'path': 'api/v3/market/data/semantic-search-news',
        'title': '新闻语义搜索',
        'doc_file': '新闻语义搜索.md',
        'original_api': 'semantic_search_news_handler',
        'params': ('query', 'limit', 'year', 'start_time', 'end_time'),
    },
    'shareholders_meeting': {
        'path': 'api/v1/market/data/corporate/meeting',
        'title': '股东大会',
        'doc_file': '股东大会.md',
        'original_api': 'shareholders_meeting',
        'params': ('page', 'page_size'),
    },
    'stock_announcements': {
        'path': 'api/v2/market/data/announcements/stock-announcements',
        'title': '公告列表',
        'doc_file': '公告列表.md',
        'original_api': 'stock_announcements',
        'params': ('stock_code', 'start_date', 'end_date', 'type', 'page', 'page_size'),
    },
    'stock_reports': {
        'path': 'api/v2/market/data/report/stock-reports',
        'title': '研报列表',
        'doc_file': '研报列表.md',
        'original_api': 'stock_reports',
        'params': ('stock_code', 'start_date', 'end_date', 'type', 'page', 'page_size'),
    },
    'stock_prospectuses': {
        'path': 'api/v2/market/data/announcements/stock-prospectuses',
        'title': '招股书列表',
        'doc_file': '招股书列表.md',
        'original_api': 'stock_prospectuses',
        'params': ('stock_code', 'start_date', 'end_date', 'page', 'page_size'),
        'max_page_size': 500,
    },
})
