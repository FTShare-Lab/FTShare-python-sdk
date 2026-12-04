# FTShare Python SDK API Reference

本文档由 SDK 公开方法和 `ftshare.endpoints.ENDPOINTS` 生成。

## 汇总

| 指标 | 数量 |
|---|---:|
| SDK 方法总数 | 266 |

## 专题分布

| ftshare-doc 专题 | SDK 方法数 | API mixin 模块 | Endpoint 模块 |
|---|---:|---|---|
| 股票数据 | 138 | `ftshare.apis.stock` | `ftshare.endpoints.stock` |
| 港股数据 | 5 | `ftshare.apis.hk` | `ftshare.endpoints.hk` |
| 美股数据 | 2 | `ftshare.apis.us` | `ftshare.endpoints.us` |
| 指数专题 | 16 | `ftshare.apis.index` | `ftshare.endpoints.index` |
| ETF专题 | 17 | `ftshare.apis.etf` | `ftshare.endpoints.etf` |
| 公募基金 | 18 | `ftshare.apis.fund` | `ftshare.endpoints.fund` |
| 期货数据 | 23 | `ftshare.apis.futures` | `ftshare.endpoints.futures` |
| 债券专题 | 9 | `ftshare.apis.bond` | `ftshare.endpoints.bond` |
| 宏观经济 | 23 | `ftshare.apis.economic` | `ftshare.endpoints.economic` |
| 大模型语料 | 13 | `ftshare.apis.llm_corpus` | `ftshare.endpoints.llm_corpus` |
| 现货数据 | 2 | `ftshare.apis.spot` | `ftshare.endpoints.spot` |
| 外汇数据 | 0 | `ftshare.apis.forex` | `ftshare.endpoints.forex` |

## 接口索引

### 股票数据

| [`eastmoney_all_board_daily_kline`](#api-eastmoney-all-board-daily-kline) | 东方财富全板块日线OHLC | `GET` | `api/v1/market/data/eastmoney-all-board-daily-ohlc` | `start_date`, `end_date`, `page`, `page_size` | `东方财富全板块日线OHLC.md` |
| [`report_announcement_list`](#api-report-announcement-list) | 报告公告列表 | `GET` | `api/v1/market/data/report-announcements/list` | `date`, `sec_code`, `page`, `page_size` | `报告公告列表.md` |
| [`report_announcement_summary`](#api-report-announcement-summary) | 报告公告摘要 | `GET` | `api/v2/market/data/report-announcements/summary` | `announcement_id` | `报告公告摘要.md` |
| [`stock_candlesticks_batch`](#api-stock-candlesticks-batch) | 批量股票K线 | `GET` | `api/v2/market/data/stock-candlesticks/batch` | `symbols`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `批量股票K线.md` |
| [`stock_dividends_effective`](#api-stock-dividends-effective) | 股票有效分红记录 | `GET` | `api/v2/market/data/stock-dividends-effective` | `symbol`, `since_date`, `until_date`, `page`, `page_size` | `股票有效分红记录.md` |
| [`stock_ggmx`](#api-stock-ggmx) | 董监高持股变动 | `GET` | `api/v1/market/data/holder/stock-ggmx` | `stock_code`, `change_direction`, `start_date`, `end_date`, `page`, `page_size` | `董监高持股变动.md` |
| [`stock_intraday_auction_volume_symbol`](#api-stock-intraday-auction-volume-symbol) | 单标的连续竞价成交量 | `GET` | `api/v1/market/data/intraday-auction-volume/symbol` | `symbol`, `trade_date`, `page`, `page_size` | `单标的连续竞价成交量.md` |
| [`stock_minutes_batch`](#api-stock-minutes-batch) | 批量股票历史分钟行情 | `GET` | `api/v2/market/data/stock_minutes/batch` | `symbols`, `interval_value`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `批量股票历史分钟行情.md` |
| [`ths_all_board_kline`](#api-ths-all-board-kline) | 同花顺全板块K线 | `GET` | `api/v1/market/data/ths-all-board-kline` | `start_date`, `end_date`, `page`, `page_size` | `同花顺全板块K线.md` |
| [`ths_board_list`](#api-ths-board-list) | 同花顺板块列表 | `GET` | `api/v1/market/data/ths-board-list` | - | `同花顺板块列表.md` |

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`abnormal_trading_details`](#api-abnormal-trading-details) | 龙虎榜明细 | `GET` | `api/v1/market/data/abnormal-trading-details` | `date`, `page`, `page_size` | `龙虎榜明细.md` |
| [`abnormal_trading_overview`](#api-abnormal-trading-overview) | 龙虎榜总览 | `GET` | `api/v1/market/data/abnormal-trading-overview` | `date`, `page`, `page_size` | `龙虎榜总览.md` |
| [`ashare_interactions`](#api-ashare-interactions) | e互动 | `GET` | `api/v2/market/data/ashare-interactions` | `start_date`, `end_date`, `trade_code`, `company_name`, `industry_code`, `industry_name`, `data_source`, `page`, `page_size` | `e互动.md` |
| [`ashare_news_sentiment_factors`](#api-ashare-news-sentiment-factors) | A股新闻情绪因子 | `GET` | `api/v3/market/data/ashare-news-sentiment-factors` | `trade_code`, `date`, `start_date`, `end_date`, `page`, `page_size` | `A股新闻情绪因子.md` |
| [`ashare_rating_factor_snapshot`](#api-ashare-rating-factor-snapshot) | A股相关性 Top-K | `GET` | `api/v3/market/data/ashare-rating-factor-snapshot` | `trade_code`, `date`, `top_k`, `page`, `page_size` | `A股相关性 Top-K.md` |
| [`auction_results`](#api-auction-results) | 集合竞价结果 | `GET` | `api/v2/market/data/auction-results` | `ts_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `集合竞价结果.md` |
| [`balance`](#api-balance) | A股资产负债表 | `GET` | `api/v1/market/data/finance/balance` | `stock_code`, `year`, `report_type`, `page`, `page_size` | `A股资产负债表.md` |
| [`block_trades`](#api-block-trades) | 大宗交易 | `GET` | `api/v1/market/data/block-trades` | `date`, `page`, `page_size` | `大宗交易.md` |
| [`bse_mapping`](#api-bse-mapping) | 北交所映射 | `GET` | `api/v1/market/data/bse-mapping` | `o_code`, `n_code`, `page`, `page_size` | `北交所映射.md` |
| [`cashflow`](#api-cashflow) | A股现金流量表 | `GET` | `api/v1/market/data/finance/cashflow` | `stock_code`, `year`, `report_type`, `page`, `page_size` | `A股现金流量表.md` |
| [`cashflow_stock_code`](#api-cashflow-stock-code) | 现金流支持股票代码 | `GET` | `api/v2/market/data/finance/cashflow-stock-code` | - | `现金流支持股票代码.md` |
| [`company_list`](#api-company-list) | 公司列表 | `GET` | `api/v1/market/data/company-list` | `stock_name`, `stock_code`, `page`, `page_size` | `公司列表.md` |
| [`earnings_reports_paginated`](#api-earnings-reports-paginated) | 业绩快报 | `GET` | `api/v1/market/data/finance/stock-performance-express` | `stock_code`, `year`, `report_type`, `page`, `page_size` | `业绩快报.md` |
| [`eastmoney_board_constituents`](#api-eastmoney-board-constituents) | 东方财富板块成分股 | `GET` | `api/v1/market/data/eastmoney-board-constituents` | `board_code`, `date`, `page`, `page_size` | `东方财富板块成分股.md` |
| [`eastmoney_board_daily_kline`](#api-eastmoney-board-daily-kline) | 东方财富板块日线OHLC | `GET` | `api/v1/market/data/eastmoney-board-daily-ohlc` | `board_code`, `start_date`, `end_date`, `page`, `page_size` | `东方财富板块日线OHLC.md` |
| [`eastmoney_concept_boards`](#api-eastmoney-concept-boards) | 东方财富概念板块 | `GET` | `api/v1/market/data/eastmoney-concept-boards` | - | `东方财富概念板块.md` |
| [`eastmoney_dapan_flow`](#api-eastmoney-dapan-flow) | 东方财富大盘资金流 | `GET` | `api/v1/market/data/eastmoney-dapan-flow` | `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `东方财富大盘资金流.md` |
| [`eastmoney_etf_flow`](#api-eastmoney-etf-flow) | 东方财富ETF资金流 | `GET` | `api/v1/market/data/eastmoney-etf-flow` | `symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `东方财富ETF资金流.md` |
| [`eastmoney_market_valuation`](#api-eastmoney-market-valuation) | 东方财富市场估值 | `GET` | `api/v1/market/data/eastmoney-market-valuation` | `market_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `东方财富市场估值.md` |
| [`eastmoney_rank`](#api-eastmoney-rank) | 东方财富股票排名 | `GET` | `api/v1/market/data/eastmoney-rank` | `rank_group`, `market`, `trade_date` | `东方财富股票排名.md` |
| [`eastmoney_sector_flow`](#api-eastmoney-sector-flow) | 东方财富板块资金流 | `GET` | `api/v1/market/data/eastmoney-sector-flow` | `board_code`, `board_type`, `board_level`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `东方财富板块资金流.md` |
| [`eastmoney_stock_flow`](#api-eastmoney-stock-flow) | 东方财富个股资金流 | `GET` | `api/v1/market/data/eastmoney-stock-flow` | `symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `东方财富个股资金流.md` |
| [`eastmoney_stock_valuation`](#api-eastmoney-stock-valuation) | 东方财富个股估值 | `GET` | `api/v1/market/data/eastmoney-stock-valuation` | `symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `东方财富个股估值.md` |
| [`exchange_margin_summaries`](#api-exchange-margin-summaries) | 交易所融资融券汇总日度 | `GET` | `api/v1/market/data/exchange-margin-summaries` | `start_date`, `end_date`, `exchange`, `page`, `page_size` | `交易所融资融券汇总日度.md` |
| [`goodwill_industry`](#api-goodwill-industry) | 商誉行业 | `GET` | `api/v1/market/data/goodwill/industry` | `date` | `商誉行业.md` |
| [`goodwill_market_overview`](#api-goodwill-market-overview) | 商誉市场总览 | `GET` | `api/v1/market/data/goodwill/market-overview` | - | `商誉市场总览.md` |
| [`goodwill_predict`](#api-goodwill-predict) | 商誉预测 | `GET` | `api/v1/market/data/goodwill/predict` | `date`, `page`, `page_size` | `商誉预测.md` |
| [`goodwill_stock_detail`](#api-goodwill-stock-detail) | 商誉个股明细 | `GET` | `api/v1/market/data/goodwill/stock-detail` | `date`, `page`, `page_size` | `商誉个股明细.md` |
| [`goodwill_stock_impairment`](#api-goodwill-stock-impairment) | 商誉减值 | `GET` | `api/v1/market/data/goodwill/stock-impairment` | `date`, `page`, `page_size` | `商誉减值.md` |
| [`income`](#api-income) | A股利润表 | `GET` | `api/v1/market/data/finance/income` | `stock_code`, `year`, `report_type`, `page`, `page_size` | `A股利润表.md` |
| [`kline_pattern_annotations`](#api-kline-pattern-annotations) | K线形态标注 | `GET` | `api/v3/market/data/kline-pattern-annotations` | `date`, `trade_code`, `pattern`, `page`, `page_size` | `K线形态标注.md` |
| [`limit_event_timeline_3s`](#api-limit-event-timeline-3s) | 涨跌停事件时间线 | `GET` | `api/v2/market/data/limit-event-timeline-3s` | `symbol`, `trade_date`, `page`, `page_size` | `涨跌停事件时间线.md` |
| [`limit_ladder_daily`](#api-limit-ladder-daily) | 连板天梯明细 | `GET` | `api/v2/market/data/limit-ladder/daily` | `trade_date`, `stock_code`, `status`, `include_st`, `include_new`, `sort`, `page`, `page_size` | `连板天梯明细.md` |
| [`limit_ladder_summary`](#api-limit-ladder-summary) | 连板天梯汇总 | `GET` | `api/v2/market/data/limit-ladder/summary` | `start_date`, `end_date` | `连板天梯汇总.md` |
| [`limit_list`](#api-limit-list) | 涨跌停池 | `GET` | `api/v1/market/data/limit-list` | `limit_type`, `trade_date` | `涨跌停池.md` |
| [`limit_up_briefs`](#api-limit-up-briefs) | 涨停简报 | `GET` | `api/v3/market/data/limit-up-reports/briefs` | `date` | `涨停简报.md` |
| [`limit_up_public_report`](#api-limit-up-public-report) | 涨停对外归因报告 | `GET` | `api/v3/market/data/limit-up-reports/public-report` | `date`, `security_code` | `涨停对外归因报告.md` |
| [`margin_trading_details`](#api-margin-trading-details) | 融资融券明细 | `GET` | `api/v1/market/data/margin-trading-details` | `date`, `start_date`, `end_date`, `stock`, `page`, `page_size` | `融资融券明细.md` |
| [`market_sentiment`](#api-market-sentiment) | 市场情绪 | `GET` | `api/v2/market/data/market-sentiment` | `trade_date` | `市场情绪.md` |
| [`namechange`](#api-namechange) | 股票曾用名 | `GET` | `api/v1/market/data/namechange` | `trade_code`, `start_date`, `end_date` | `股票曾用名.md` |
| [`news_reaction_snapshot`](#api-news-reaction-snapshot) | 消息量价共振 | `GET` | `api/v3/market/data/news-reaction-snapshot` | `symbol`, `start_date`, `end_date`, `lookback_hours`, `page`, `page_size` | `消息量价共振.md` |
| [`nth_trade_date`](#api-nth-trade-date) | 第N个交易日 | `GET` | `api/v1/market/data/time/get-nth-trade-date` | `n` | `第N个交易日.md` |
| [`northbound`](#api-northbound) | 北向资金交易 | `GET` | `api/v1/market/data/northbound` | `date` | `北向资金交易.md` |
| [`performance_forecasts_paginated`](#api-performance-forecasts-paginated) | 业绩预告 | `GET` | `api/v1/market/data/finance/stock-performance-forecast` | `stock_code`, `year`, `report_type`, `page`, `page_size` | `业绩预告.md` |
| [`pledge_summary`](#api-pledge-summary) | 股权质押汇总 | `GET` | `api/v1/market/data/pledge/pledge-summary` | `page`, `page_size` | `股权质押汇总.md` |
| [`price_change`](#api-price-change) | 价格变动 | `GET` | `api/v2/market/data/price/get-price-change` | `stock_code`, `base_date`, `n`, `direction` | `价格变动.md` |
| [`risk_warning_stocks`](#api-risk-warning-stocks) | 风险警示股 | `GET` | `api/v1/market/data/risk-warning-stocks` | `date`, `page`, `page_size` | `风险警示股.md` |
| [`search`](#api-search) | 标的搜索 | `GET` | `api/v1/market/security/search/` | `query`, `limit` | `标的搜索.md` |
| [`southbound`](#api-southbound) | 南向资金交易 | `GET` | `api/v1/market/data/southbound` | `date` | `南向资金交易.md` |
| [`stk_alert_broker`](#api-stk-alert-broker) | 交易所重点提示证券 | `GET` | `api/v2/market/data/stk-alert-broker` | `ts_code`, `start_date`, `end_date`, `page`, `page_size` | `交易所重点提示证券.md` |
| [`stk_code_change`](#api-stk-code-change) | A股代码变更 | `GET` | `api/v1/market/data/stk-code-change` | `trade_code`, `start_date`, `end_date` | `A股代码变更.md` |
| [`stk_code_change_timeline`](#api-stk-code-change-timeline) | A股代码变更时间线 | `GET` | `api/v1/market/data/stk_code_change_timeline` | - | `A股代码变更时间线.md` |
| [`stk_status_change`](#api-stk-status-change) | A股状态变更 | `GET` | `api/v1/market/data/stk-status-change` | `trade_code`, `change_date`, `change_type` | `A股状态变更.md` |
| [`stk_limit`](#api-stk-limit) | 涨跌停价 | `GET` | `api/v1/market/data/stk-limit` | `instrument_type`, `symbol`, `symbol_id`, `market_id`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `涨跌停价.md` |
| [`stk_manager_hold`](#api-stk-manager-hold) | 上市公司管理层持股 | `GET` | `api/v1/market/data/stk-manager-hold` | `trade_code`, `end_date` | `上市公司管理层持股.md` |
| [`stk_manager_pay`](#api-stk-manager-pay) | 上市公司管理层薪酬 | `GET` | `api/v1/market/data/stk-manager-pay` | `trade_code`, `end_date` | `上市公司管理层薪酬.md` |
| [`stk_managers`](#api-stk-managers) | 上市公司管理层 | `GET` | `api/v1/market/data/stk-managers` | `trade_code`, `candi_date`, `begin_date`, `end_date` | `上市公司管理层.md` |
| [`stk_premarket`](#api-stk-premarket) | 盘前数据 | `GET` | `api/v2/market/data/stk-premarket` | `ts_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `盘前数据.md` |
| [`stk_shock`](#api-stk-shock) | 个股异常波动 | `GET` | `api/v2/market/data/stk-shock` | `ts_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `个股异常波动.md` |
| [`stk_surv`](#api-stk-surv) | 个股严重异常波动 | `GET` | `api/v2/market/data/stk-surv` | `ts_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `个股严重异常波动.md` |
| [`stock_adjust_factor`](#api-stock-adjust-factor) | 股票复权因子 | `GET` | `api/v1/market/data/stock-adjust-factor` | `symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `股票复权因子.md` |
| [`stock_candlesticks`](#api-stock-candlesticks) | 股票K线 | `GET` | `api/v1/market/data/stock-candlesticks` | `symbol`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `股票K线.md` |
| [`stock_candlesticks_daily`](#api-stock-candlesticks-daily) | 股票日K快照 | `GET` | `api/v1/market/data/stock-candlesticks-daily` | `trade_date`, `page`, `page_size` | `股票日K快照.md` |
| [`stock_capital_flows`](#api-stock-capital-flows) | 股票资金流向 | `GET` | `api/v1/market/data/stock-capital-flows` | `date`, `time`, `symbol`, `page`, `page_size` | `股票资金流向.md` |
| [`stock_comment_desire_em`](#api-stock-comment-desire-em) | 千股千评意愿度 | `GET` | `api/v1/market/data/stock-comment/desire` | `symbol` | `千股千评意愿度.md` |
| [`stock_comment_em`](#api-stock-comment-em) | 千股千评 | `GET` | `api/v1/market/data/stock-comment/index` | `page`, `page_size` | `千股千评.md` |
| [`stock_comment_focus_em`](#api-stock-comment-focus-em) | 千股千评关注度 | `GET` | `api/v1/market/data/stock-comment/focus` | `symbol` | `千股千评关注度.md` |
| [`stock_comment_org_participate_em`](#api-stock-comment-org-participate-em) | 机构参与度 | `GET` | `api/v1/market/data/stock-comment/org-participate` | `symbol` | `机构参与度.md` |
| [`stock_comment_score_em`](#api-stock-comment-score-em) | 千股千评评分 | `GET` | `api/v1/market/data/stock-comment/score` | `symbol` | `千股千评评分.md` |
| [`stock_connect_members`](#api-stock-connect-members) | 互联互通成份 | `GET` | `api/v1/market/data/stock-connect-members` | `direction`, `channel`, `page`, `page_size` | `互联互通成份.md` |
| [`stock_daec_stocks`](#api-stock-daec-stocks) | A股行情列表 | `GET` | `api/v1/market/data/daec/stocks/{board}` | `board`, `page`, `page_size`, `filter`, `order_by` | `A股行情列表.md` |
| [`stock_description`](#api-stock-description) | 股票基础信息 | `GET` | `api/v1/market/data/stock-description` | `symbol_id`, `page`, `page_size` | `股票基础信息.md` |
| [`stock_dividends`](#api-stock-dividends) | 股票分红记录 | `GET` | `api/v1/market/data/stock-dividends` | `symbol`, `since_date`, `until_date`, `page`, `page_size` | `股票分红记录.md` |
| [`stock_factor`](#api-stock-factor) | 股票技术面因子 | `GET` | `api/v2/market/data/stock-factor` | `symbol`, `trade_date`, `category` | `股票技术面因子.md` |
| [`stock_filter`](#api-stock-filter) | 股票筛选 | `GET` | `api/v2/market/data/stock-list/filter` | `symbol`, `board`, `listing_date_since`, `page`, `page_size` | `股票筛选.md` |
| [`stock_float_holders`](#api-stock-float-holders) | 十大流通股东 | `GET` | `api/v1/market/data/holder/stock-holder-ften` | `stock_code`, `is_last`, `page`, `page_size` | `十大流通股东.md` |
| [`stock_ggcg_em`](#api-stock-ggcg-em) | 东方财富股东增减持 | `GET` | `api/v1/market/data/holder/stock-ggcg-em` | `symbol`, `page`, `page_size` | `东方财富股东增减持.md` |
| [`stock_ggmx_buy_ranking`](#api-stock-ggmx-buy-ranking) | 董监高增持排名 | `GET` | `api/v2/market/data/holder/stock-ggmx-buy-ranking` | `time_range`, `page`, `page_size` | `董监高增持排名.md` |
| [`stock_ggmx_sell_ranking`](#api-stock-ggmx-sell-ranking) | 董监高减持排名 | `GET` | `api/v2/market/data/holder/stock-ggmx-sell-ranking` | `time_range`, `page`, `page_size` | `董监高减持排名.md` |
| [`stock_history_list`](#api-stock-history-list) | 股票历史列表 | `GET` | `api/v1/market/data/stock-history-list` | `trade_date`, `code`, `page`, `page_size` | `股票历史列表.md` |
| [`stock_holders`](#api-stock-holders) | 十大股东 | `GET` | `api/v1/market/data/holder/stock-holder-ten` | `stock_code`, `is_last`, `page`, `page_size` | `十大股东.md` |
| [`stock_holders_number`](#api-stock-holders-number) | 股东人数 | `GET` | `api/v1/market/data/holder/stock-holder-nums` | `stock_code`, `is_last`, `page`, `page_size` | `股东人数.md` |
| [`stock_institution_holdings`](#api-stock-institution-holdings) | 机构持股 | `GET` | `api/v2/market/data/share/stock-institution-holdings` | `year`, `report_type`, `inst_type`, `page`, `page_size` | `机构持股.md` |
| [`stock_institution_holdings_detail`](#api-stock-institution-holdings-detail) | 机构持股明细 | `GET` | `api/v2/market/data/share/stock-institution-holdings-detail` | `stock_code`, `year`, `report_type`, `inst_type`, `page`, `page_size` | `机构持股明细.md` |
| [`stock_institution_share_holdings`](#api-stock-institution-share-holdings) | 机构股本持股 | `GET` | `api/v2/market/data/institution/institution-share-holdings` | `institution_id`, `year`, `report_type`, `invest_type` | `机构股本持股.md` |
| [`stock_intraday`](#api-stock-intraday) | 股票跨日分时行情 | `GET` | `api/v4/market/data/stock-intraday` | `symbol`, `range`, `days`, `ts_ms` | `股票跨日分时行情.md` |
| [`stock_intraday_auction_volume`](#api-stock-intraday-auction-volume) | 连续竞价成交量 | `GET` | `api/v2/market/data/intraday-auction-volume` | `trade_date`, `page`, `page_size` | `连续竞价成交量.md` |
| [`stock_intraday_prices`](#api-stock-intraday-prices) | 标的分时数据 | `GET` | `api/v4/market/data/daec/history/prices` | `symbol`, `range`, `days`, `ts_ms` | `标的分时数据.md` |
| [`stock_ipos`](#api-stock-ipos) | 股票IPO | `GET` | `api/v1/market/data/stock-ipos` | `page`, `page_size` | `股票IPO.md` |
| [`stock_list`](#api-stock-list) | 股票列表 | `GET` | `api/v1/market/data/stock-list` | `page`, `page_size` | `股票列表.md` |
| [`stock_market`](#api-stock-market) | 市场行情快照 | `GET` | `api/v1/market/data/daec/market/snapshot` | `scope` | `市场行情快照.md` |
| [`stock_market_distribution_intraday`](#api-stock-market-distribution-intraday) | 市场涨跌分布分时 | `GET` | `api/v2/market/data/market-distribution-intraday` | - | `市场涨跌分布分时.md` |
| [`stock_minute_seal`](#api-stock-minute-seal) | 股票分钟封单金额 | `GET` | `api/v2/market/data/stock-minute-seal` | `trade_date`, `symbol` | `股票分钟封单金额.md` |
| [`stock_minutes`](#api-stock-minutes) | 股票历史分钟行情 | `GET` | `api/v2/market/data/stock_minutes` | `symbol`, `interval_value`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `股票历史分钟行情.md` |
| [`stock_pledge_detail`](#api-stock-pledge-detail) | 股权质押明细 | `GET` | `api/v1/market/data/pledge/pledge-detail` | `stock_code`, `is_last`, `page`, `page_size` | `股权质押明细.md` |
| [`stock_prev_close`](#api-stock-prev-close) | 标的昨收价 | `GET` | `api/v1/market/data/daec/history/prev-closes` | `symbol`, `since`, `until` | `标的昨收价.md` |
| [`stock_realtime_day_kline`](#api-stock-realtime-day-kline) | 股票实时日K线 | `GET` | `api/v4/market/data/stock-realtime-day-kline` | `symbols` | `股票实时日K线.md` |
| [`stock_realtime_list`](#api-stock-realtime-list) | A股行情列表 | `GET` | `api/v1/market/data/stock-list/{board}` | `board`, `page`, `page_size` | `A股行情列表.md` |
| [`stock_realtime_minute_kline`](#api-stock-realtime-minute-kline) | 股票实时分钟K线 | `GET` | `api/v4/market/data/stock-realtime-minute-kline` | `symbols` | `股票实时分钟K线.md` |
| [`stock_share`](#api-stock-share) | 股本 | `GET` | `api/v2/market/data/share/get-stock-share` | `stock_code`, `date`, `date_type`, `page`, `page_size` | `股本.md` |
| [`stock_share_chg`](#api-stock-share-chg) | 股东增减持 | `GET` | `api/v1/market/data/holder/stock-share-chg` | `stock_code`, `is_last`, `page`, `page_size` | `股东增减持.md` |
| [`stock_st_history`](#api-stock-st-history) | 股票历史ST状态 | `GET` | `api/v1/market/data/stock-st-history` | `symbol`, `st_type` | `股票历史ST状态.md` |
| [`stock_unlock`](#api-stock-unlock) | 限售解禁 | `GET` | `api/v1/market/data/unlock/stock_unlock` | `stock_code`, `start_date`, `end_date`, `page`, `page_size` | `限售解禁.md` |
| [`supply_chain_company_supply_chain_companies`](#api-supply-chain-company-supply-chain-companies) | 供应链公司候选 | `GET` | `api/v3/market/data/supply-chain/company-supply-chain-companies` | `trade_code`, `direction`, `page`, `page_size` | `供应链公司候选.md` |
| [`supply_chain_industry_names`](#api-supply-chain-industry-names) | 供应链行业名称 | `GET` | `api/v3/market/data/supply-chain/industry-names` | - | `供应链行业名称.md` |
| [`supply_chain_subindustry_subsubindustries`](#api-supply-chain-subindustry-subsubindustries) | 供应链子行业层级展开 | `GET` | `api/v3/market/data/supply-chain/subindustry-subsubindustries` | `industry_name` | `供应链子行业层级展开.md` |
| [`supply_chain_subindustry_supply_chain`](#api-supply-chain-subindustry-supply-chain) | 供应链一跳关系 | `GET` | `api/v3/market/data/supply-chain/subindustry-supply-chain` | `industry_name`, `direction` | `供应链一跳关系.md` |
| [`supply_chain_subsubindustry_companies`](#api-supply-chain-subsubindustry-companies) | 供应链子子行业公司映射 | `GET` | `api/v3/market/data/supply-chain/subsubindustry-companies` | `subindustry_name` | `供应链子子行业公司映射.md` |
| [`supply_chain_subsubindustry_parent_subindustries`](#api-supply-chain-subsubindustry-parent-subindustries) | 供应链子子行业父行业反查 | `GET` | `api/v3/market/data/supply-chain/subsubindustry-parent-subindustries` | `subindustry_name` | `供应链子子行业父行业反查.md` |
| [`suspension_list`](#api-suspension-list) | 停牌列表 | `GET` | `api/v1/market/data/suspension-list` | `trade_date`, `page`, `page_size` | `停牌列表.md` |
| [`tdx_board_daily`](#api-tdx-board-daily) | 通达信板块日线 | `GET` | `api/v1/market/data/tdx-board-daily` | `start_date`, `end_date`, `ts_code`, `board_name`, `board_type`, `board_type_code`, `market`, `page`, `page_size` | `通达信板块日线.md` |
| [`tdx_board_index`](#api-tdx-board-index) | 通达信板块指数最新快照 | `GET` | `api/v1/market/data/tdx-board-index` | `ts_code`, `board_name`, `board_type`, `board_type_code`, `market`, `page`, `page_size` | `通达信板块指数最新快照.md` |
| [`tdx_board_members`](#api-tdx-board-members) | 通达信板块成分股最新快照 | `GET` | `api/v1/market/data/tdx-board-members` | `ts_code`, `board_name`, `board_type`, `board_type_code`, `con_code`, `con_name`, `market`, `page`, `page_size` | `通达信板块成分股最新快照.md` |
| [`ths_board_kline`](#api-ths-board-kline) | 同花顺板块K线 | `GET` | `api/v1/market/data/ths-board-kline` | `board_code`, `page`, `page_size` | `同花顺板块K线.md` |
| [`ths_board_constituents`](#api-ths-board-constituents) | 同花顺板块成分股 | `GET` | `api/v1/market/data/ths-board-constituents` | `board_code`, `board_name`, `board_type`, `date`, `page`, `page_size` | `同花顺板块成分股.md` |
| [`stock_signal_latest_snapshot`](#api-stock-signal-latest-snapshot) | 信号最新快照 | `GET` | `api/v3/market/data/stock-signal-latest-snapshot` | `signal_type`, `page`, `page_size` | `信号最新快照.md` |
| [`ths_stock_daily_flow`](#api-ths-stock-daily-flow) | 同花顺个股资金流日度 | `GET` | `api/v1/market/data/ths-stock-daily-flow` | `start_date`, `end_date`, `code`, `name`, `page`, `page_size` | `同花顺个股资金流日度.md` |
| [`ths_concept_daily_flow`](#api-ths-concept-daily-flow) | 同花顺概念板块资金流日度 | `GET` | `api/v1/market/data/ths-concept-daily-flow` | `start_date`, `end_date`, `board_name`, `page`, `page_size` | `同花顺概念板块资金流日度.md` |
| [`ths_industry_daily_flow`](#api-ths-industry-daily-flow) | 同花顺行业板块资金流日度 | `GET` | `api/v1/market/data/ths-industry-daily-flow` | `start_date`, `end_date`, `board_name`, `page`, `page_size` | `同花顺行业板块资金流日度.md` |
| [`ths_industry_constituents`](#api-ths-industry-constituents) | 同花顺行业成分股列表 | `GET` | `api/v1/market/data/ths-industry-constituents` | `industry_code`, `industry_name`, `stock_code`, `stock_name`, `page`, `page_size` | `同花顺行业成分股列表.md` |
| [`ths_hot_list`](#api-ths-hot-list) | 同花顺热榜 | `GET` | `api/v1/market/data/ths-hot-list` | `list_type`, `trade_date`, `page`, `page_size` | `同花顺热榜.md` |
| [`trading_calendar`](#api-trading-calendar) | 交易日历 | `GET` | `api/v1/market/data/time/trading-calendar` | `market`, `start_date`, `end_date` | `交易日历.md` |
| [`xueqiu_rank`](#api-xueqiu-rank) | 雪球股票排名 | `GET` | `api/v1/market/data/xueqiu-rank` | `rank_group`, `period`, `trade_date`, `page`, `page_size` | `雪球股票排名.md` |
| [`yzxdr_detail`](#api-yzxdr-detail) | 一致行动人明细 | `GET` | `api/v1/market/data/yzxdr-detail` | `year`, `quarter`, `stock_code`, `page`, `page_size` | `一致行动人明细.md` |
| [`sector_knowledge_facts`](#api-sector-knowledge-facts) | 板块事实检索 | `GET` | `api/v3/market/data/sector-knowledge/facts` | `sector_name`, `sector_type`, `market`, `keyword`, `keyword_expression`, `fact_category`, `start_date`, `end_date`, `min_influence_score`, `min_reliability_score`, `sort`, `page`, `page_size` | `板块事实检索.md` |
| [`sector_knowledge_insights`](#api-sector-knowledge-insights) | 板块洞察检索 | `GET` | `api/v3/market/data/sector-knowledge/insights` | `sector_name`, `sector_type`, `market`, `keyword`, `keyword_expression`, `insight_category`, `start_date`, `end_date`, `min_influence_score`, `min_confidence`, `sort`, `page`, `page_size` | `板块洞察检索.md` |
| [`sector_knowledge_search_options`](#api-sector-knowledge-search-options) | 板块知识检索选项 | `GET` | `api/v3/market/data/sector-knowledge/search-options` | - | `板块知识检索选项.md` |
| [`sector_knowledge_sectors`](#api-sector-knowledge-sectors) | 板块描述列表 | `GET` | `api/v3/market/data/sector-knowledge/sectors` | `market`, `sector_type`, `name_keyword` | `板块描述列表.md` |

### 港股数据

| [`hsi_daily_weight`](#api-hsi-daily-weight) | 恒生指数每日权重 | `GET` | `api/v1/market/data/hk/hsi-daily-weight` | `trade_date`, `start_date`, `end_date`, `index_slug`, `stock_code`, `page`, `page_size` | `恒生指数每日权重.md` |
| [`stk_ah_comparison`](#api-stk-ah-comparison) | AH股对比 | `GET` | `api/v1/market/data/hk/stk-ah-comparison` | `hk_code`, `ts_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `AH股对比.md` |

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`hk_candlesticks`](#api-hk-candlesticks) | 港股K线 | `GET` | `api/v2/market/data/hk/hk-candlesticks` | `trade_code`, `interval_unit`, `until_date`, `since_date`, `interval_value`, `limit`, `adjust_kind` | `港股K线.md` |
| [`hk_market_announcements`](#api-hk-market-announcements) | 港股公告列表 | `GET` | `api/v2/market/data/announcements/hk-market-announcements` | `keyword`, `category`, `stock_code`, `start_date`, `end_date`, `page`, `page_size` | `港股公告列表.md` |
| [`hk_periodic_announcements`](#api-hk-periodic-announcements) | 港股定期公告列表 | `GET` | `api/v2/market/data/announcements/hk-periodic-announcements` | `keyword`, `report_type`, `stock_code`, `start_date`, `end_date`, `page`, `page_size` | `港股定期公告列表.md` |

### 美股数据

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`eastmoney_us_stock_list`](#api-eastmoney-us-stock-list) | 东方财富美股列表 | `GET` | `api/v1/market/data/eastmoney-us-stock-list` | `refresh`, `page`, `page_size` | `东方财富美股列表.md` |
| [`eastmoney_us_stock_daily_ohlc`](#api-eastmoney-us-stock-daily-ohlc) | 东方财富美股日OHLC | `GET` | `api/v1/market/data/eastmoney-us-stock-daily-ohlc` | `stock_code`, `start_date`, `end_date`, `page`, `page_size` | `东方财富美股日OHLC.md` |

### 指数专题

| [`index_minutes_batch`](#api-index-minutes-batch) | 批量指数历史分钟行情 | `GET` | `api/v2/market/data/index_minutes/batch` | `symbols`, `interval_value`, `since_ts_millis`, `until_ts_millis`, `limit` | `批量指数历史分钟行情.md` |
| [`index_candlesticks_batch`](#api-index-candlesticks-batch) | 批量指数K线 | `GET` | `api/v2/market/data/index-candlesticks/batch` | `symbols`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `批量指数K线.md` |
| [`sw_index_history_minutes`](#api-sw-index-history-minutes) | 申万指数历史分钟K线 | `GET` | `api/v1/market/data/sw-index/history-minutes` | `index_code`, `start_date`, `end_date`, `page`, `page_size` | `申万指数历史分钟K线.md` |

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`global_index_daily_kline`](#api-global-index-daily-kline) | 全球指数日K线 | `GET` | `api/v1/market/data/global-index/daily-kline` | `secid`, `start_date`, `end_date`, `limit` | `全球指数日K线.md` |
| [`index_candlesticks`](#api-index-candlesticks) | 指数K线 | `GET` | `api/v1/market/data/index-candlesticks` | `symbol`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `指数K线.md` |
| [`index_description_all`](#api-index-description-all) | 指数基础信息 | `GET` | `api/v1/market/data/index-description-all` | `page`, `page_size` | `指数基础信息.md` |
| [`index_description_list`](#api-index-description-list) | 中证指数描述列表 | `GET` | `api/v1/market/data/index/index_description` | `page`, `page_size` | `中证指数描述列表.md` |
| [`index_minutes`](#api-index-minutes) | 指数历史分钟行情 | `GET` | `api/v2/market/data/index_minutes` | `symbol`, `interval_value`, `since_ts_millis`, `until_ts_millis`, `limit` | `指数历史分钟行情.md` |
| [`index_realtime_day_kline`](#api-index-realtime-day-kline) | 指数实时日K线 | `GET` | `api/v4/market/data/index-realtime-day-kline` | `symbols` | `指数实时日K线.md` |
| [`index_realtime_minute_kline`](#api-index-realtime-minute-kline) | 指数实时分钟K线 | `GET` | `api/v4/market/data/index-realtime-minute-kline` | `symbols` | `指数实时分钟K线.md` |
| [`index_weight_list`](#api-index-weight-list) | 指数权重列表 | `GET` | `api/v1/market/data/index/index_weight` | `index_code`, `date`, `page`, `page_size` | `指数权重列表.md` |
| [`index_weight_summary`](#api-index-weight-summary) | 指数权重汇总 | `GET` | `api/v1/market/data/index/index_weight_summary` | `index_code`, `page`, `page_size` | `指数权重汇总.md` |
| [`sw_index_daily_quotes`](#api-sw-index-daily-quotes) | 申万指数日行情 | `GET` | `api/v1/market/data/sw-index/daily-quotes` | `index_code`, `trade_date`, `start_date`, `end_date`, `index_type`, `page`, `page_size` | `申万指数日行情.md` |
| [`sw_industry_constituent_history`](#api-sw-industry-constituent-history) | 申万行业成份股历史 | `GET` | `api/v1/market/data/sw-industry/constituent-history` | `industry_code` | `申万行业成份股历史.md` |
| [`sw_industry_daily_metrics`](#api-sw-industry-daily-metrics) | 申万行业日度指标 | `GET` | `api/v1/market/data/sw-industry/daily-metrics` | `level`, `start_date`, `end_date`, `industry_code`, `page`, `page_size` | `申万行业日度指标.md` |
| [`sw_industry_overview`](#api-sw-industry-overview) | 申万行业总览 | `GET` | `api/v1/market/data/sw-industry/overview` | `date`, `level`, `page`, `page_size` | `申万行业总览.md` |

### ETF专题

| [`etf_minutes_batch`](#api-etf-minutes-batch) | 批量ETF历史分钟行情 | `GET` | `api/v2/market/data/etf_minutes/batch` | `symbols`, `interval_value`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `批量ETF历史分钟行情.md` |
| [`etf_announcements`](#api-etf-announcements) | ETF公告列表 | `GET` | `api/v2/market/data/announcements/etf-announcements` | `etf_code`, `start_date`, `end_date`, `page`, `page_size` | `ETF公告列表.md` |
| [`etf_announcements_download`](#api-etf-announcements-download) | ETF公告正文下载 | `GET` | `api/v2/market/data/announcements/etf-announcements/{url_hash}` | `url_hash`, `save_dir` | `ETF公告列表.md` |
| [`etf_candlesticks_batch`](#api-etf-candlesticks-batch) | 批量ETFK线 | `GET` | `api/v2/market/data/etf-candlesticks/batch` | `symbols`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `批量ETFK线.md` |
| [`etf_component_details`](#api-etf-component-details) | ETF成分证券明细 | `GET` | `api/v2/market/data/etf-component-details` | `symbol`, `trade_date` | `ETF成分证券明细.md` |
| [`etf_net_value`](#api-etf-net-value) | ETF净值 | `GET` | `api/v2/market/data/etf-net-value` | `etf_code`, `nav_date`, `start_date`, `end_date`, `page`, `page_size` | `ETF净值.md` |
| [`etf_pcf_infos`](#api-etf-pcf-infos) | ETF申赎清单 | `GET` | `api/v2/market/data/etf-pcf/etf-pcf-infos` | `symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `ETF申赎清单.md` |
| [`etf_share`](#api-etf-share) | ETF份额 | `GET` | `api/v2/market/data/etf-share` | `etf_code`, `stati_perd`, `start_date`, `end_date`, `page`, `page_size` | `ETF份额.md` |

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`etf_adjust_factor`](#api-etf-adjust-factor) | ETF复权因子 | `GET` | `api/v1/market/data/etf-adjust-factor` | `symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `ETF复权因子.md` |
| [`etf_candlesticks`](#api-etf-candlesticks) | ETFK线 | `GET` | `api/v1/market/data/etf-candlesticks` | `symbol`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `ETFK线.md` |
| [`etf_components_all`](#api-etf-components-all) | ETF成份列表 | `GET` | `api/v2/market/data/etf-components-all` | `symbol` | `ETF成份列表.md` |
| [`etf_description_all`](#api-etf-description-all) | ETF基础信息 | `GET` | `api/v2/market/data/etf-description-all` | - | `ETF基础信息.md` |
| [`etf_minutes`](#api-etf-minutes) | ETF历史分钟行情 | `GET` | `api/v2/market/data/etf_minutes` | `symbol`, `interval_value`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `ETF历史分钟行情.md` |
| [`etf_pcf_list`](#api-etf-pcf-list) | ETF-PCF清单列表 | `GET` | `api/v2/market/data/etf-pcf/etf-pcfs` | `date`, `page`, `page_size` | `ETF-PCF清单列表.md` |
| [`etf_pre`](#api-etf-pre) | ETF盘前数据 | `GET` | `api/v2/market/data/etf-pre-data` | `date` | `ETF盘前数据.md` |
| [`etf_pre_single`](#api-etf-pre-single) | 单只ETF盘前数据 | `GET` | `api/v2/market/data/etf-pre-single` | `symbol`, `date` | `单只ETF盘前数据.md` |
| [`etf_realtime_day_kline`](#api-etf-realtime-day-kline) | ETF实时日K线 | `GET` | `api/v4/market/data/etf-realtime-day-kline` | `symbols` | `ETF实时日K线.md` |
| [`etf_realtime_minute_kline`](#api-etf-realtime-minute-kline) | ETF实时分钟K线 | `GET` | `api/v4/market/data/etf-realtime-minute-kline` | `symbols` | `ETF实时分钟K线.md` |

### 公募基金

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`fund_asset_allocation`](#api-fund-asset-allocation) | 基金资产配置 | `GET` | `api/v1/market/data/fund/fund-asset-allocation` | `fund_code`, `report_date`, `publish_date`, `start_date`, `end_date`, `page`, `page_size` | `基金资产配置.md` |
| [`fund_basicinfo`](#api-fund-basicinfo) | 基金基础信息 | `GET` | `api/v1/market/data/fund/fund-basicinfo` | `fund_code`, `page`, `page_size` | `基金基础信息.md` |
| [`fund_cal_return`](#api-fund-cal-return) | 基金收益 | `GET` | `api/v1/market/data/fund/fund-cal-return` | `fund_code`, `cal-type` | `基金收益.md` |
| [`fund_classification`](#api-fund-classification) | 基金分类 | `GET` | `api/v1/market/data/fund/fund-classification` | `fund_code`, `classify_std` | `基金分类.md` |
| [`fund_company`](#api-fund-company) | 基金公司 | `GET` | `api/v1/market/data/fund/fund-company` | `fund_company`, `page`, `page_size` | `基金公司.md` |
| [`fund_fee`](#api-fund-fee) | 基金费率 | `GET` | `api/v1/market/data/fund/fund-fee` | `fund_code`, `charge_type`, `client_type`, `page`, `page_size` | `基金费率.md` |
| [`fund_holder_structure`](#api-fund-holder-structure) | 基金持有人结构 | `GET` | `api/v1/market/data/fund/fund-holder-structure` | `fund_code`, `report_type`, `start_date`, `end_date` | `基金持有人结构.md` |
| [`fund_index_fund`](#api-fund-index-fund) | 指数跟踪基金 | `GET` | `api/v2/market/data/fund/index-fund` | `index_code`, `scope` | `指数跟踪基金.md` |
| [`fund_list`](#api-fund-list) | 基金列表 | `GET` | `api/v1/market/data/fund/fund-list` | `fund_code`, `fund_type`, `page`, `page_size` | `基金列表.md` |
| [`fund_manager`](#api-fund-manager) | 基金经理任职关系 | `GET` | `api/v1/market/data/fund/fund-manager` | `fund_code`, `fund_manager`, `is_inoffice`, `page`, `page_size` | `基金经理任职关系.md` |
| [`fund_net_value`](#api-fund-net-value) | 基金净值明细 | `GET` | `api/v1/market/data/fund/fund-net-value` | `fund_code`, `nav_date`, `start_date`, `end_date`, `page`, `page_size` | `基金净值明细.md` |
| [`fund_net_value_performance`](#api-fund-net-value-performance) | 基金净值收益表现 | `GET` | `api/v1/market/data/fund/fund-net-value-performance` | `fund_code`, `stat_date`, `start_date`, `end_date`, `page`, `page_size` | `基金净值收益表现.md` |
| [`fund_new_found`](#api-fund-new-found) | 基金新发 | `GET` | `api/v1/market/data/fund/fund-new-found` | `start_date`, `end_date`, `fund_type`, `page`, `page_size` | `基金新发.md` |
| [`fund_overview`](#api-fund-overview) | 基金总览 | `GET` | `api/v1/market/data/fund/fund-overview` | `page`, `page_size` | `基金总览.md` |
| [`fund_portfolio`](#api-fund-portfolio) | 基金持仓明细 | `GET` | `api/v1/market/data/fund/fund-portfolio` | `fund_code`, `report_date`, `publish_date`, `start_date`, `end_date`, `page`, `page_size` | `基金持仓明细.md` |
| [`fund_risk_level`](#api-fund-risk-level) | 基金风险等级 | `GET` | `api/v1/market/data/fund/fund-risk-level` | `fund_code`, `history` | `基金风险等级.md` |
| [`fund_share`](#api-fund-share) | 基金份额 | `GET` | `api/v1/market/data/fund/fund-share` | `fund_code`, `stati_perd`, `start_date`, `end_date`, `page`, `page_size` | `基金份额.md` |
| [`fund_support_symbols`](#api-fund-support-symbols) | 基金支持标的 | `GET` | `api/v1/market/data/fund/fund-support-symbols` | `page`, `page_size` | `基金支持标的.md` |

### 期货数据

| [`eastmoney_futures_strange`](#api-eastmoney-futures-strange) | 东方财富期货龙虎榜 | `GET` | `api/v1/market/data/eastmoney-futures-strange` | `exchange`, `variety`, `contract`, `trade_date` | `东方财富期货龙虎榜.md` |
| [`member_build_process`](#api-member-build-process) | 会员建仓过程 | `GET` | `api/v2/market/data/member-build-process` | `exchange`, `member_name`, `instrument_id`, `start_date`, `end_date`, `contract_multiplier`, `page`, `page_size` | `会员建仓过程.md` |
| [`member_position_ranking`](#api-member-position-ranking) | 会员持仓排名 | `GET` | `api/v2/market/data/member-position-ranking` | `exchange`, `instrument_id`, `trade_date`, `direction`, `page`, `page_size` | `会员持仓排名.md` |

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`china_futures_base_data`](#api-china-futures-base-data) | 中国期货基础数据 | `GET` | `api/v1/market/data/futures/futures-base-data` | `trade_date`, `symbol` | `中国期货基础数据.md` |
| [`china_futures_lists`](#api-china-futures-lists) | 中国期货列表 | `GET` | `api/v1/market/data/futures/futures-lists` | `trade_date` | `中国期货列表.md` |
| [`eastmoney_futures_position`](#api-eastmoney-futures-position) | 东方财富期货持仓 | `GET` | `api/v1/market/data/eastmoney-futures-position` | `exchange`, `variety_code`, `contract_code`, `trade_date`, `start_date`, `end_date`, `member_name_abbr`, `page`, `page_size` | `东方财富期货持仓.md` |
| [`ft_limit`](#api-ft-limit) | 期货合约涨跌停价 | `GET` | `api/v1/market/data/futures/ft-limit` | `ts_code`, `trade_date`, `start_date`, `end_date`, `cont`, `exchange`, `page`, `page_size` | `期货合约涨跌停价.md` |
| [`fut_settle`](#api-fut-settle) | 期货每日结算参数 | `GET` | `api/v1/market/data/futures/fut-settle` | `ts_code`, `trade_date`, `start_date`, `end_date`, `exchange`, `page`, `page_size` | `期货每日结算参数.md` |
| [`fut_weekly_detail`](#api-fut-weekly-detail) | 期货主要品种交易周报 | `GET` | `api/v1/market/data/futures/fut-weekly-detail` | `week`, `prd`, `start_week`, `end_week`, `exchange`, `page`, `page_size` | `期货主要品种交易周报.md` |
| [`fut_wsr`](#api-fut-wsr) | 期货仓单日报 | `GET` | `api/v1/market/data/futures/fut-wsr` | `trade_date`, `start_date`, `end_date`, `symbol`, `exchange`, `page`, `page_size` | `期货仓单日报.md` |
| [`futures_daily_kline`](#api-futures-daily-kline) | 期货官方日K与9999主连 | `GET` | `api/v1/market/data/futures/daily-kline` | `symbol`, `trade_date`, `start_date`, `end_date`, `rule_version`, `page`, `page_size` | `期货官方日K与9999主连.md` |
| [`futures_dominant_mapping`](#api-futures-dominant-mapping) | 期货主力合约映射 | `GET` | `api/v1/market/data/futures/dominant-mapping` | `trade_date`, `rule_version` | `期货主力合约映射.md` |
| [`futures_kline`](#api-futures-kline) | 期货合约历史K线 | `GET` | `api/v1/market/data/futures/kline` | `symbol`, `interval`, `start`, `end`, `limit` | `期货合约历史K线.md` |
| [`futures_kline_batch`](#api-futures-kline-batch) | 批量期货合约历史K线 | `GET` | `api/v2/market/data/futures/kline/batch` | `symbols`, `interval`, `start`, `end`, `limit` | `批量期货合约历史K线.md` |
| [`futures_minutes`](#api-futures-minutes) | 期货历史分钟K线 | `GET` | `api/v2/market/data/futures_minutes` | `symbol`, `symbols`, `interval`, `start`, `end`, `limit` | `期货历史分钟K线.md` |
| [`futures_minutes_single`](#api-futures-minutes-single) | 期货历史分钟K线单合约 | `GET` | `api/v2/market/data/futures_minutes/single` | `symbol`, `interval`, `start`, `end`, `limit` | `期货历史分钟K线单合约.md` |
| [`futures_minutes_realtime`](#api-futures-minutes-realtime) | 期货实时分钟K线 | `GET` | `api/v4/market/data/futures_minutes/realtime` | `symbols` | `期货实时分钟K线.md` |
| [`futures_realtime_day_kline`](#api-futures-realtime-day-kline) | 期货实时日K线 | `GET` | `api/v4/market/data/futures-realtime-day-kline` | `symbols` | `期货实时日K线.md` |
| [`futures_nanhua_index_kline`](#api-futures-nanhua-index-kline) | 南华期货指数日K线 | `GET` | `api/v1/market/data/futures/nanhua-index-kline` | `code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `南华期货指数日K线.md` |
| [`index_fut_depth`](#api-index-fut-depth) | 股指期货与指数深度行情 | `GET` | `api/v1/market/data/index-fut/depth` | `trade_date`, `start_date`, `end_date`, `code_prefix` | `股指期货与指数深度行情.md` |
| [`major_contract`](#api-major-contract) | 重大合同 | `GET` | `api/v1/market/data/corporate/contract` | `start_date`, `end_date` | `重大合同.md` |
| [`major_contract_by_symbol`](#api-major-contract-by-symbol) | 重大合同按标的 | `GET` | `api/v1/market/data/corporate/contract/by-symbol` | `symbol`, `page`, `page_size` | `重大合同按标的.md` |
| [`major_contract_summary`](#api-major-contract-summary) | 重大合同汇总 | `GET` | `api/v1/market/data/corporate/contract/summary` | `page`, `page_size` | `重大合同汇总.md` |

### 债券专题

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`cb_lists`](#api-cb-lists) | 可转债列表 | `GET` | `api/v1/market/data/cb/cb-lists` | - | `可转债列表.md` |
| [`convertible_bond_candlesticks`](#api-convertible-bond-candlesticks) | 可转债历史K线 | `GET` | `api/v1/market/data/convertible-bond-candlesticks` | `symbol`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `可转债历史K线.md` |
| [`convertible_bond_candlesticks_batch`](#api-convertible-bond-candlesticks-batch) | 批量可转债历史K线 | `GET` | `api/v2/market/data/convertible-bond-candlesticks/batch` | `symbols`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit` | `批量可转债历史K线.md` |
| [`convertible_bond_minute_candlesticks`](#api-convertible-bond-minute-candlesticks) | 可转债历史分钟K线 | `GET` | `api/v2/market/data/convertible-bond-minute-candlesticks` | `symbol`, `symbols`, `interval_value`, `since_ts_millis`, `until_ts_millis`, `limit` | `可转债历史分钟K线.md` |
| [`convertible_bond_realtime_day_kline`](#api-convertible-bond-realtime-day-kline) | 可转债实时日K线 | `GET` | `api/v4/market/data/convertible-bond-realtime-day-kline` | `symbols` | `可转债实时日K线.md` |
| [`convertible_bond_realtime_minute_kline`](#api-convertible-bond-realtime-minute-kline) | 可转债实时分钟K线 | `GET` | `api/v4/market/data/convertible-bond-realtime-minute-kline` | `symbols` | `可转债实时分钟K线.md` |
| [`szse_convertible_bond_directed_trades`](#api-szse-convertible-bond-directed-trades) | 深交所可转债定向成交 | `GET` | `api/v1/market/data/convertible-bond/szse/directed-trades` | `security_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `深交所可转债定向成交.md` |
| [`szse_convertible_bond_matching_trades`](#api-szse-convertible-bond-matching-trades) | 深交所可转债匹配成交 | `GET` | `api/v1/market/data/convertible-bond/szse/matching-trades` | `security_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `深交所可转债匹配成交.md` |
| [`szse_convertible_bond_negotiated_trades`](#api-szse-convertible-bond-negotiated-trades) | 深交所可转债协议成交 | `GET` | `api/v1/market/data/convertible-bond/szse/negotiated-trades` | `security_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size` | `深交所可转债协议成交.md` |

### 宏观经济

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`baidu_financial_calendar`](#api-baidu-financial-calendar) | 百度财经日历 | `GET` | `api/v1/market/data/finance/financial-calendar/baidu` | `start_date`, `end_date`, `category`, `page`, `page_size` | `百度财经日历.md` |
| [`chinabond_yield_daily`](#api-chinabond-yield-daily) | 中债收益率曲线日度 | `GET` | `api/v1/market/data/chinabond-yield-daily` | `start_date`, `end_date`, `curve_name`, `page`, `page_size` | `中债收益率曲线日度.md` |
| [`consumer_credit_monthly`](#api-consumer-credit-monthly) | 社融信贷 | `GET` | `api/v1/market/data/economic/china-credit-loans` | `page`, `page_size` | `社融信贷.md` |
| [`consumer_customs_trade_monthly`](#api-consumer-customs-trade-monthly) | 进出口 | `GET` | `api/v1/market/data/economic/china-customs-trade` | - | `进出口.md` |
| [`consumer_fiscal_revenue_monthly`](#api-consumer-fiscal-revenue-monthly) | 财政收入 | `GET` | `api/v1/market/data/economic/china-fiscal-revenue` | - | `财政收入.md` |
| [`consumer_fixed_asset_monthly`](#api-consumer-fixed-asset-monthly) | 固定资产投资 | `GET` | `api/v1/market/data/economic/china-fixed-asset-investment` | - | `固定资产投资.md` |
| [`consumer_gdp_quarterly`](#api-consumer-gdp-quarterly) | GDP | `GET` | `api/v1/market/data/economic/china-gdp` | - | `GDP.md` |
| [`consumer_industrial_added_value_monthly`](#api-consumer-industrial-added-value-monthly) | 工业增加值 | `GET` | `api/v1/market/data/economic/china-industrial-added-value` | - | `工业增加值.md` |
| [`consumer_money_supply_monthly`](#api-consumer-money-supply-monthly) | 货币供应 | `GET` | `api/v1/market/data/economic/china-money-supply` | `page`, `page_size` | `货币供应.md` |
| [`consumer_pmi_monthly`](#api-consumer-pmi-monthly) | PMI | `GET` | `api/v1/market/data/economic/china-pmi` | `page`, `page_size` | `PMI.md` |
| [`consumer_ppi_monthly`](#api-consumer-ppi-monthly) | PPI | `GET` | `api/v1/market/data/economic/china-ppi` | `page`, `page_size` | `PPI.md` |
| [`consumer_price_index_monthly`](#api-consumer-price-index-monthly) | CPI | `GET` | `api/v1/market/data/economic/china-cpi` | `page`, `page_size` | `CPI.md` |
| [`consumer_retail_sales_monthly`](#api-consumer-retail-sales-monthly) | 社零 | `GET` | `api/v1/market/data/economic/china-retail-sales` | - | `社零.md` |
| [`hibor_daily`](#api-hibor-daily) | HIBOR日度利率 | `GET` | `api/v1/market/data/hibor-daily` | `start_date`, `end_date`, `page`, `page_size` | `HIBOR日度利率.md` |
| [`libor_daily`](#api-libor-daily) | 国际基准利率日度 | `GET` | `api/v1/market/data/libor-daily` | `start_date`, `end_date`, `currency`, `tenor`, `page`, `page_size` | `国际基准利率日度.md` |
| [`lpr_monthly`](#api-lpr-monthly) | LPR | `GET` | `api/v1/market/data/economic/china-lpr` | - | `LPR.md` |
| [`reserve_ratio_monthly`](#api-reserve-ratio-monthly) | 存款准备金率 | `GET` | `api/v1/market/data/economic/china-reserve-ratio` | - | `存款准备金率.md` |
| [`shibor_daily`](#api-shibor-daily) | SHIBOR日度利率 | `GET` | `api/v1/market/data/shibor-daily` | `start_date`, `end_date`, `page`, `page_size` | `SHIBOR日度利率.md` |
| [`shibor_quote_daily`](#api-shibor-quote-daily) | SHIBOR报价日度 | `GET` | `api/v1/market/data/shibor-quote-daily` | `start_date`, `end_date`, `bank`, `page`, `page_size` | `SHIBOR报价日度.md` |
| [`tax_revenue_monthly`](#api-tax-revenue-monthly) | 税收 | `GET` | `api/v1/market/data/economic/china-tax-revenue` | - | `税收.md` |
| [`us_economic`](#api-us-economic) | 美国经济指标 | `GET` | `api/v1/market/data/economic/us-economic` | `type` | `美国经济指标.md` |
| [`wallstreetcn_financial_calendar`](#api-wallstreetcn-financial-calendar) | 华尔街见闻财经日历 | `GET` | `api/v1/market/data/finance/financial-calendar/wallstreetcn` | `start_date`, `end_date`, `page`, `page_size` | `华尔街见闻财经日历.md` |
| [`wz_index_daily`](#api-wz-index-daily) | 温州民间融资综合利率指数日度 | `GET` | `api/v1/market/data/wz-index-daily` | `start_date`, `end_date`, `page`, `page_size` | `温州民间融资综合利率指数日度.md` |

### 大模型语料

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`market_announcements`](#api-market-announcements) | 全市场公告列表 | `GET` | `api/v2/market/data/announcements/market-announcements` | `keyword`, `category`, `stock_code`, `start_date`, `end_date`, `plate`, `column_type`, `page`, `page_size` | `全市场公告列表.md` |
| [`parsed_industry_reports`](#api-parsed-industry-reports) | 解析后行业研报 | `GET` | `api/v3/market/data/industry-reports` | `start_date`, `end_date`, `sw_l1_code`, `sw_l2_code`, `page`, `page_size` | `解析后行业研报.md` |
| [`parsed_industry_reports_download`](#api-parsed-industry-reports-download) | 解析后行业研报下载 | `GET` | `api/v3/market/data/industry-reports/download` | `download_url`, `save_dir` | `解析后行业研报.md` |
| [`parsed_industry_reports_preview`](#api-parsed-industry-reports-preview) | 解析后行业研报预览 | `GET` | `api/v3/market/data/industry-reports/preview` | `download_url` | `解析后行业研报.md` |
| [`parsed_stock_reports`](#api-parsed-stock-reports) | 解析后个股研报 | `GET` | `api/v3/market/data/stock-reports` | `stock_code`, `start_date`, `end_date`, `report_type`, `download_url`, `page`, `page_size` | `解析后个股研报.md` |
| [`parsed_stock_reports_download`](#api-parsed-stock-reports-download) | 解析后个股研报下载 | `GET` | `api/v3/market/data/stock-reports/download` | `download_url`, `save_dir` | `解析后个股研报.md` |
| [`parsed_stock_reports_preview`](#api-parsed-stock-reports-preview) | 解析后个股研报预览 | `GET` | `api/v3/market/data/stock-reports/preview` | `download_url` | `解析后个股研报.md` |
| [`periodic_reports`](#api-periodic-reports) | 定期报告列表 | `GET` | `api/v2/market/data/announcements/periodic-reports` | `stock_code`, `report_type`, `report_year`, `document_variant`, `page`, `page_size` | `定期报告列表.md` |
| [`semantic_search_news`](#api-semantic-search-news) | 新闻语义搜索 | `GET` | `api/v3/market/data/semantic-search-news` | `query`, `limit`, `year`, `start_time`, `end_time` | `新闻语义搜索.md` |
| [`shareholders_meeting`](#api-shareholders-meeting) | 股东大会 | `GET` | `api/v1/market/data/corporate/meeting` | `page`, `page_size` | `股东大会.md` |
| [`stock_announcements`](#api-stock-announcements) | 公告列表 | `GET` | `api/v2/market/data/announcements/stock-announcements` | `stock_code`, `start_date`, `end_date`, `type`, `page`, `page_size` | `公告列表.md` |
| [`stock_announcements_download`](#api-stock-announcements-download) | 公告正文下载 | `GET` | `api/v2/market/data/announcements/stock-announcements/{url_hash}` | `url_hash`, `save_dir` | `公告列表.md` |
| [`stock_reports`](#api-stock-reports) | 研报列表 | `GET` | `api/v2/market/data/report/stock-reports` | `stock_code`, `start_date`, `end_date`, `type`, `page`, `page_size` | `研报列表.md` |
| [`stock_prospectuses`](#api-stock-prospectuses) | 招股书列表 | `GET` | `api/v2/market/data/announcements/stock-prospectuses` | `stock_code`, `start_date`, `end_date`, `page`, `page_size` | `招股书列表.md` |

### 现货数据

| SDK 方法 | 接口名称 | HTTP | Path | 参数 | 来源文档 |
|---|---|---|---|---|---|
| [`bullion_price`](#api-bullion-price) | 贵金属价格 | `GET` | `api/v1/market/data/bullion/price` | `symbol`, `start_date`, `end_date`, `page`, `page_size` | `贵金属价格.md` |
| [`sge_spot_description_all`](#api-sge-spot-description-all) | 上金所现货品种 | `GET` | `api/v1/market/data/sge-spot-description-all` | `category`, `active_only` | `上金所现货品种.md` |

## 接口详情

### 股票数据

<h4 id="api-abnormal-trading-details"><code>abnormal_trading_details</code></h4>

- 接口名称：龙虎榜明细
- HTTP：`GET`
- Path：`api/v1/market/data/abnormal-trading-details`
- 参数：`date`, `page`, `page_size`
- 来源文档：`龙虎榜明细.md`
- 原始接口：`abnormal_trading_details`

```text
龙虎榜明细.

Endpoint: ``api/v1/market/data/abnormal-trading-details``.
Method: ``GET``.
Documented endpoint: ``abnormal_trading_details``.

Args:
    date: 查询日期 YYYYMMDD；不传则使用当前内存快照 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-abnormal-trading-overview"><code>abnormal_trading_overview</code></h4>

- 接口名称：龙虎榜总览
- HTTP：`GET`
- Path：`api/v1/market/data/abnormal-trading-overview`
- 参数：`date`, `page`, `page_size`
- 来源文档：`龙虎榜总览.md`
- 原始接口：`abnormal_trading_overview`

```text
龙虎榜总览.

Endpoint: ``api/v1/market/data/abnormal-trading-overview``.
Method: ``GET``.
Documented endpoint: ``abnormal_trading_overview``.

Args:
    date: 查询日期 YYYYMMDD；不传则使用当前内存快照 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-ashare-interactions"><code>ashare_interactions</code></h4>

- 接口名称：e互动
- HTTP：`GET`
- Path：`api/v2/market/data/ashare-interactions`
- 参数：`start_date`, `end_date`, `trade_code`, `company_name`, `industry_code`, `industry_name`, `data_source`, `page`, `page_size`
- 来源文档：`e互动.md`
- 原始接口：`ashare_interactions`

```text
e互动.
```

<h4 id="api-ashare-news-sentiment-factors"><code>ashare_news_sentiment_factors</code></h4>

- 接口名称：A股新闻情绪因子
- HTTP：`GET`
- Path：`api/v3/market/data/ashare-news-sentiment-factors`
- 参数：`trade_code`, `date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`A股新闻情绪因子.md`
- 原始接口：`ashare_news_sentiment_factors`

```text
A股新闻情绪因子.
```

<h4 id="api-ashare-rating-factor-snapshot"><code>ashare_rating_factor_snapshot</code></h4>

- 接口名称：A股相关性 Top-K
- HTTP：`GET`
- Path：`api/v3/market/data/ashare-rating-factor-snapshot`
- 参数：`trade_code`, `date`, `top_k`, `page`, `page_size`
- 来源文档：`A股相关性 Top-K.md`
- 原始接口：`ashare_rating_factor_snapshot`

```text
A股相关性 Top-K.
```

<h4 id="api-auction-results"><code>auction_results</code></h4>

- 接口名称：集合竞价结果
- HTTP：`GET`
- Path：`api/v2/market/data/auction-results`
- 参数：`ts_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`集合竞价结果.md`
- 原始接口：`auction_results`

```text
集合竞价结果.

Endpoint: ``api/v1/market/data/auction-results``.
Method: ``GET``.
Documented endpoint: ``auction_results``.

Args:
    ts_code: 股票代码，如 000001.XSHE (type: string; required: N).
    trade_date: 交易日，格式 YYYYMMDD (type: string; required: N).
    start_date: 起始日期，格式 YYYYMMDD (type: string; required: N).
    end_date: 结束日期，格式 YYYYMMDD (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-balance"><code>balance</code></h4>

- 接口名称：A股资产负债表
- HTTP：`GET`
- Path：`api/v1/market/data/finance/balance`
- 参数：`stock_code`, `year`, `report_type`, `page`, `page_size`
- 来源文档：`A股资产负债表.md`
- 原始接口：`balance`

```text
A股资产负债表.

Endpoint: ``api/v1/market/data/finance/balance``.
Method: ``GET``.
Documented endpoint: ``balance``.

Args:
    stock_code: A 股代码，6 位数字 + 后缀（如 600519.SH）；存在则进入模式A 单票查询 (type: string; required: N).
    year: 年份（模式B 必填），如 2024 (type: int; required: N).
    report_type: 报告期类型（模式B 必填）：q1 / q2 / q3 / annual（兼容 h1） (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-block-trades"><code>block_trades</code></h4>

- 接口名称：大宗交易
- HTTP：`GET`
- Path：`api/v1/market/data/block-trades`
- 参数：`date`, `page`, `page_size`
- 来源文档：`大宗交易.md`
- 原始接口：`block_trades`

```text
大宗交易.

Endpoint: ``api/v1/market/data/block-trades``.
Method: ``GET``.
Documented endpoint: ``block_trades``.

Args:
    date: 查询日期 YYYYMMDD；不传则使用当前内存快照 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-bse-mapping"><code>bse_mapping</code></h4>

- 接口名称：北交所映射
- HTTP：`GET`
- Path：`api/v1/market/data/bse-mapping`
- 参数：`o_code`, `n_code`, `page`, `page_size`
- 来源文档：`北交所映射.md`
- 原始接口：`get_bse_mapping`

```text
北交所映射.

Endpoint: ``api/v1/market/data/bse-mapping``.
Method: ``GET``.
Documented endpoint: ``get_bse_mapping``.

Args:
    o_code: 旧代码（如 `838163.BJ`） (type: string; required: N).
    n_code: 新代码（如 `920163.BJ`） (type: string; required: N).
    page: Page number, starting from 1.
    page_size: Rows per page, up to the endpoint-specific maximum.
    limit: Maximum number of rows to return. The SDK may fetch multiple pages to satisfy this limit.
    all_pages: Fetch and combine pages until the server reports the last page.
    max_pages: Optional safety cap for ``all_pages``.
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.
```

<h4 id="api-cashflow"><code>cashflow</code></h4>

- 接口名称：A股现金流量表
- HTTP：`GET`
- Path：`api/v1/market/data/finance/cashflow`
- 参数：`stock_code`, `year`, `report_type`, `page`, `page_size`
- 来源文档：`A股现金流量表.md`
- 原始接口：`cashflow`

```text
A股现金流量表.

Endpoint: ``api/v1/market/data/finance/cashflow``.
Method: ``GET``.
Documented endpoint: ``cashflow``.

Args:
    stock_code: A 股代码，6 位数字 + 后缀（如 000001.SZ）；存在则进入模式A 单票查询 (type: string; required: N).
    year: 年份（模式B 必填），如 2024 (type: int; required: N).
    report_type: 报告期类型（模式B 必填）：q1 / q2 / q3 / annual (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-cashflow-stock-code"><code>cashflow_stock_code</code></h4>

- 接口名称：现金流支持股票代码
- HTTP：`GET`
- Path：`api/v2/market/data/finance/cashflow-stock-code`
- 参数：-
- 来源文档：`现金流支持股票代码.md`
- 原始接口：`get_cashflow_stock_code`

```text
现金流支持股票代码.

Endpoint: ``api/v1/market/data/finance/cashflow-stock-code``.
Method: ``GET``.
Documented endpoint: ``get_cashflow_stock_code``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-company-list"><code>company_list</code></h4>

- 接口名称：公司列表
- HTTP：`GET`
- Path：`api/v1/market/data/company-list`
- 参数：`stock_name`, `stock_code`, `page`, `page_size`
- 来源文档：`公司列表.md`
- 原始接口：`get_company_list`

```text
公司列表.

Endpoint: ``api/v1/market/data/company-list``.
Method: ``GET``.
Documented endpoint: ``get_company_list``.

Args:
    stock_name: 股票名称，精确匹配 (type: string; required: N).
    stock_code: 股票代码，精确匹配 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-earnings-reports-paginated"><code>earnings_reports_paginated</code></h4>

- 接口名称：业绩快报
- HTTP：`GET`
- Path：`api/v1/market/data/finance/stock-performance-express`
- 参数：`stock_code`, `year`, `report_type`, `page`, `page_size`
- 来源文档：`业绩快报.md`
- 原始接口：`earnings_reports_paginated`

```text
业绩快报.

Endpoint: ``api/v1/market/data/finance/stock-performance-express``.
Method: ``GET``.
Documented endpoint: ``earnings_reports_paginated``.

Args:
    stock_code: A 股代码（如 000001.SZ）；传则查单票全部业绩快报 (type: string; required: N).
    year: 年份（按报告期查询时必填），如 2024 (type: int; required: N).
    report_type: 报告类型枚举（按报告期查询时必填）：q1 / q2 / q3 / annual / announcement (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-eastmoney-board-constituents"><code>eastmoney_board_constituents</code></h4>

- 接口名称：东方财富板块成分股
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-board-constituents`
- 参数：`board_code`, `date`, `page`, `page_size`
- 来源文档：`东方财富板块成分股.md`
- 原始接口：`eastmoney_board_constituents`

```text
东方财富板块成分股.

Endpoint: ``api/v1/market/data/eastmoney-board-constituents``.
Method: ``GET``.
Documented endpoint: ``eastmoney_board_constituents``.

Args:
    board_code: 板块代码，取东方财富板块代码（BK 开头），如 BK0475、BK0490、BK0153 (type: string; required: Y).
    date: 查询日期，格式 YYYYMMDD；不传返回当前仍在板块内的成分股 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-eastmoney-board-daily-kline"><code>eastmoney_board_daily_kline</code></h4>

- 接口名称：东方财富板块日线OHLC
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-board-daily-ohlc`
- 参数：`board_code`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`东方财富板块日线OHLC.md`
- 原始接口：`eastmoney_board_daily_kline`

```text
东方财富板块日线OHLC.

Endpoint: ``api/v1/market/data/eastmoney-board-daily-ohlc``.
Method: ``GET``.
Documented endpoint: ``eastmoney_board_daily_kline``.

Args:
    board_code: 板块代码，如 BK1024 (type: string; required: Y).
    start_date: 起始日期（含），YYYY-MM-DD 或 YYYYMMDD (type: string; required: N).
    end_date: 截止日期（含），YYYY-MM-DD 或 YYYYMMDD (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-eastmoney-concept-boards"><code>eastmoney_concept_boards</code></h4>

- 接口名称：东方财富概念板块
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-concept-boards`
- 参数：-
- 来源文档：`东方财富概念板块.md`
- 原始接口：`eastmoney_concept_boards`

```text
东方财富概念板块.

Endpoint: ``api/v1/market/data/eastmoney-concept-boards``.
Method: ``GET``.
Documented endpoint: ``eastmoney_concept_boards``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-eastmoney-dapan-flow"><code>eastmoney_dapan_flow</code></h4>

- 接口名称：东方财富大盘资金流
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-dapan-flow`
- 参数：`trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`东方财富大盘资金流.md`
- 原始接口：`get_eastmoney_dapan_flow`

```text
东方财富大盘资金流.

Endpoint: ``api/v1/market/data/eastmoney-dapan-flow``.
Method: ``GET``.
Documented endpoint: ``get_eastmoney_dapan_flow``.

Args:
    trade_date: 交易日 YYYYMMDD；与 start_date/end_date 互斥 (type: string; required: N).
    start_date: 区间起始日 YYYYMMDD；需与 end_date 同时提供 (type: string; required: N).
    end_date: 区间结束日 YYYYMMDD；需与 start_date 同时提供 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-eastmoney-etf-flow"><code>eastmoney_etf_flow</code></h4>

- 接口名称：东方财富ETF资金流
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-etf-flow`
- 参数：`symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`东方财富ETF资金流.md`
- 原始接口：`get_eastmoney_etf_flow`
- 说明：返回 `code/message/data` 分页信封，记录位于 `data.records`；`page_size` 上限 1000，`trade_date`、`start_date`、`end_date` 按 AND 组合过滤。

<h4 id="api-eastmoney-market-valuation"><code>eastmoney_market_valuation</code></h4>

- 接口名称：东方财富市场估值
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-market-valuation`
- 参数：`market_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`东方财富市场估值.md`
- 原始接口：`get_eastmoney_market_valuation`

```text
东方财富市场估值.

Endpoint: ``api/v1/market/data/eastmoney-market-valuation``.
Method: ``GET``.
Documented endpoint: ``get_eastmoney_market_valuation``.

Args:
    market_code: 市场代码，如 000001=上证指数、000300=沪深300；不传返回全部 (type: string; required: N).
    trade_date: 交易日 YYYYMMDD；与 start_date/end_date 互斥 (type: string; required: N).
    start_date: 区间起始日 YYYYMMDD；需与 end_date 同时提供 (type: string; required: N).
    end_date: 区间结束日 YYYYMMDD；需与 start_date 同时提供 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-eastmoney-rank"><code>eastmoney_rank</code></h4>

- 接口名称：东方财富股票排名
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-rank`
- 参数：`rank_group`, `market`, `trade_date`
- 来源文档：`东方财富股票排名.md`
- 原始接口：`eastmoney_rank`

```text
东方财富股票排名.

Endpoint: ``api/v1/market/data/eastmoney-rank``.
Method: ``GET``.
Documented endpoint: ``eastmoney_rank``.

Args:
    rank_group: 榜单组：`hot`（人气榜）/ `up`（飙升榜） (type: string; required: N).
    market: 市场：`A`（A股）/ `HK`（港股）/ `US`（美股） (type: string; required: N).
    trade_date: 交易日期，格式 `YYYY-MM-DD`，不传默认取最新 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-eastmoney-sector-flow"><code>eastmoney_sector_flow</code></h4>

- 接口名称：东方财富板块资金流
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-sector-flow`
- 参数：`board_code`, `board_type`, `board_level`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`东方财富板块资金流.md`
- 原始接口：`get_eastmoney_sector_flow`

```text
东方财富板块资金流.

Endpoint: ``api/v1/market/data/eastmoney-sector-flow``.
Method: ``GET``.
Documented endpoint: ``get_eastmoney_sector_flow``.

Args:
    board_code: 板块代码，如 BK0488 (type: string; required: N).
    board_type: 板块类型：industry / concept / regional (type: string; required: N).
    board_level: 行业层级：1=一级、2=二级、3=三级；不传返回全部层级，仅匹配 industry (type: integer; required: N).
    trade_date: 交易日 YYYYMMDD (type: string; required: N).
    start_date: 区间起始日 YYYYMMDD (type: string; required: N).
    end_date: 区间结束日 YYYYMMDD (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-eastmoney-stock-flow"><code>eastmoney_stock_flow</code></h4>

- 接口名称：东方财富个股资金流
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-stock-flow`
- 参数：`symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`东方财富个股资金流.md`
- 原始接口：`get_eastmoney_stock_flow`

```text
东方财富个股资金流.

Endpoint: ``api/v1/market/data/eastmoney-stock-flow``.
Method: ``GET``.
Documented endpoint: ``get_eastmoney_stock_flow``.

Args:
    symbol: 股票代码，如 600522 (type: string; required: N).
    trade_date: 交易日 YYYYMMDD；可与 start_date/end_date 按 AND 条件组合过滤 (type: string; required: N).
    start_date: 区间起始日 YYYYMMDD；需与 end_date 同时提供 (type: string; required: N).
    end_date: 区间结束日 YYYYMMDD；需与 start_date 同时提供 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-eastmoney-stock-valuation"><code>eastmoney_stock_valuation</code></h4>

- 接口名称：东方财富个股估值
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-stock-valuation`
- 参数：`symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`东方财富个股估值.md`
- 原始接口：`get_eastmoney_stock_valuation`

```text
东方财富个股估值.

Endpoint: ``api/v1/market/data/eastmoney-stock-valuation``.
Method: ``GET``.
Documented endpoint: ``get_eastmoney_stock_valuation``.

Args:
    symbol: 股票代码，如 000001；不传返回全部 (type: string; required: N).
    trade_date: 交易日 YYYYMMDD；与 start_date/end_date 互斥 (type: string; required: N).
    start_date: 区间起始日 YYYYMMDD；需与 end_date 同时提供 (type: string; required: N).
    end_date: 区间结束日 YYYYMMDD；需与 start_date 同时提供 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-exchange-margin-summaries"><code>exchange_margin_summaries</code></h4>

- 接口名称：交易所融资融券汇总日度
- HTTP：`GET`
- Path：`api/v1/market/data/exchange-margin-summaries`
- 参数：`start_date`, `end_date`, `exchange`, `page`, `page_size`
- 来源文档：`交易所融资融券汇总日度.md`
- 原始接口：`exchange_margin_summaries`

```text
交易所融资融券汇总日度.

Endpoint: ``api/v1/market/data/exchange-margin-summaries``.
Method: ``GET``.
Documented endpoint: ``exchange_margin_summaries``.

Args:
    start_date: 开始日期，格式 YYYYMMDD (type: string; required: Y).
    end_date: 结束日期，格式 YYYYMMDD，不能早于 start_date (type: string; required: Y).
    exchange: 交易所代码，精确匹配，不能是空白字符串 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-goodwill-industry"><code>goodwill_industry</code></h4>

- 接口名称：商誉行业
- HTTP：`GET`
- Path：`api/v1/market/data/goodwill/industry`
- 参数：`date`
- 来源文档：`商誉行业.md`
- 原始接口：`goodwill_industry`

```text
商誉行业.

Endpoint: ``api/v1/market/data/goodwill/industry``.
Method: ``GET``.
Documented endpoint: ``goodwill_industry``.

Args:
    date: 报告期，如 20250331 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.
```

<h4 id="api-goodwill-market-overview"><code>goodwill_market_overview</code></h4>

- 接口名称：商誉市场总览
- HTTP：`GET`
- Path：`api/v1/market/data/goodwill/market-overview`
- 参数：-
- 来源文档：`商誉市场总览.md`
- 原始接口：`goodwill_market_overview`

```text
商誉市场总览.

Endpoint: ``api/v1/market/data/goodwill/market-overview``.
Method: ``GET``.
Documented endpoint: ``goodwill_market_overview``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-goodwill-predict"><code>goodwill_predict</code></h4>

- 接口名称：商誉预测
- HTTP：`GET`
- Path：`api/v1/market/data/goodwill/predict`
- 参数：`date`, `page`, `page_size`
- 来源文档：`商誉预测.md`
- 原始接口：`goodwill_predict`

```text
商誉预测.

Endpoint: ``api/v1/market/data/goodwill/predict``.
Method: ``GET``.
Documented endpoint: ``goodwill_predict``.

Args:
    date: 报告期，如 20250331 (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-goodwill-stock-detail"><code>goodwill_stock_detail</code></h4>

- 接口名称：商誉个股明细
- HTTP：`GET`
- Path：`api/v1/market/data/goodwill/stock-detail`
- 参数：`date`, `page`, `page_size`
- 来源文档：`商誉个股明细.md`
- 原始接口：`goodwill_stock_detail`

```text
商誉个股明细.

Endpoint: ``api/v1/market/data/goodwill/stock-detail``.
Method: ``GET``.
Documented endpoint: ``goodwill_stock_detail``.

Args:
    date: 报告期，如 20250331 (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-goodwill-stock-impairment"><code>goodwill_stock_impairment</code></h4>

- 接口名称：商誉减值
- HTTP：`GET`
- Path：`api/v1/market/data/goodwill/stock-impairment`
- 参数：`date`, `page`, `page_size`
- 来源文档：`商誉减值.md`
- 原始接口：`goodwill_stock_impairment`

```text
商誉减值.

Endpoint: ``api/v1/market/data/goodwill/stock-impairment``.
Method: ``GET``.
Documented endpoint: ``goodwill_stock_impairment``.

Args:
    date: 报告期，如 20250331 (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-income"><code>income</code></h4>

- 接口名称：A股利润表
- HTTP：`GET`
- Path：`api/v1/market/data/finance/income`
- 参数：`stock_code`, `year`, `report_type`, `page`, `page_size`
- 来源文档：`A股利润表.md`
- 原始接口：`income`

```text
A股利润表.

Endpoint: ``api/v1/market/data/finance/income``.
Method: ``GET``.
Documented endpoint: ``income``.

Args:
    stock_code: A 股代码，6 位数字 + 后缀（如 000001.SZ）；存在则进入模式A 单票查询 (type: string; required: N).
    year: 年份（模式B 必填），如 2024 (type: int; required: N).
    report_type: 报告期类型（模式B 必填）：q1 / q2 / q3 / annual（兼容 h1） (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-kline-pattern-annotations"><code>kline_pattern_annotations</code></h4>

- 接口名称：K线形态标注
- HTTP：`GET`
- Path：`api/v3/market/data/kline-pattern-annotations`
- 参数：`date`, `trade_code`, `pattern`, `page`, `page_size`
- 来源文档：`K线形态标注.md`
- 原始接口：`kline_pattern_annotations`

```text
K线形态标注.
```

<h4 id="api-limit-event-timeline-3s"><code>limit_event_timeline_3s</code></h4>

- 接口名称：涨跌停事件时间线
- HTTP：`GET`
- Path：`api/v2/market/data/limit-event-timeline-3s`
- 参数：`symbol`, `trade_date`, `page`, `page_size`
- 来源文档：`涨跌停事件时间线.md`
- 原始接口：`limit_event_timeline_3s`

```text
涨跌停事件时间线.

Endpoint: ``api/v2/market/data/limit-event-timeline-3s``.
Method: ``GET``.
Documented endpoint: ``limit_event_timeline_3s``.

Args:
    symbol: 标的代码，如 000001.XSHE；不传返回全市场 (type: string; required: N).
    trade_date: 交易日期，格式 YYYYMMDD；不传或传当日时查询实时数据 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-limit-ladder-daily"><code>limit_ladder_daily</code></h4>

- 接口名称：连板天梯明细
- HTTP：`GET`
- Path：`api/v2/market/data/limit-ladder/daily`
- 参数：`trade_date`, `stock_code`, `status`, `include_st`, `include_new`, `sort`, `page`, `page_size`
- 来源文档：`连板天梯明细.md`
- 原始接口：`limit_ladder_daily`

```text
连板天梯明细.

Endpoint: ``api/v2/market/data/limit-ladder/daily``.
Method: ``GET``.
Documented endpoint: ``limit_ladder_daily``.

Args:
    trade_date: 交易日期 YYYYMMDD，兼容 ``YYYY-MM-DD``；不得早于 20240102、不得晚于当前日期 (type: string; required: Y).
    stock_code: 股票代码，六位代码加 ``.SH`` / ``.SZ`` 后缀；可省略后缀 (type: string; required: N).
    status: 状态筛选：``limit_up``（收盘封板）、``broken``（盘中触板但收盘炸板）、``normal``（未触板）；不传返回三态全量 (type: string; required: N).
    include_st: 是否包含 ST 股票，默认 ``true``；传 ``false`` 剔除 ``st=true`` 的记录 (type: boolean; required: N).
    include_new: 是否包含新股，默认 ``true``；传 ``false`` 剔除 ``is_new=true`` 的记录 (type: boolean; required: N).
    sort: 排序：``boards_desc``（默认，连板数降序）、``seal_amount_desc``（封板金额降序）、``stock_code_asc``（代码升序） (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``。仅已
    发布汇总的交易日可查询；无已发布结果或非交易日返回 404。
```

<h4 id="api-limit-ladder-summary"><code>limit_ladder_summary</code></h4>

- 接口名称：连板天梯汇总
- HTTP：`GET`
- Path：`api/v2/market/data/limit-ladder/summary`
- 参数：`start_date`, `end_date`
- 来源文档：`连板天梯汇总.md`
- 原始接口：`limit_ladder_summary`

```text
连板天梯汇总.

Endpoint: ``api/v2/market/data/limit-ladder/summary``.
Method: ``GET``.
Documented endpoint: ``limit_ladder_summary``.

Args:
    start_date: 起始交易日期 YYYYMMDD，兼容 ``YYYY-MM-DD``；不得早于 20240102 (type: string; required: Y).
    end_date: 结束交易日期 YYYYMMDD，兼容 ``YYYY-MM-DD``；不得早于 ``start_date``、不得晚于当前日期 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``。不分页，按
    交易日升序返回区间内全部已发布汇总；未发布的日期不返回记录。
```

<h4 id="api-limit-list"><code>limit_list</code></h4>

- 接口名称：涨跌停池
- HTTP：`GET`
- Path：`api/v1/market/data/limit-list`
- 参数：`limit_type`, `trade_date`
- 来源文档：`涨跌停池.md`
- 原始接口：`limit_list`

```text
涨跌停池.
```

<h4 id="api-limit-up-briefs"><code>limit_up_briefs</code></h4>

- 接口名称：涨停简报
- HTTP：`GET`
- Path：`api/v3/market/data/limit-up-reports/briefs`
- 参数：`date`
- 来源文档：`涨停简报.md`
- 原始接口：`limit_up_briefs`

```text
涨停简报.
```

<h4 id="api-limit-up-public-report"><code>limit_up_public_report</code></h4>

- 接口名称：涨停对外归因报告
- HTTP：`GET`
- Path：`api/v3/market/data/limit-up-reports/public-report`
- 参数：`date`, `security_code`
- 来源文档：`涨停对外归因报告.md`
- 原始接口：`limit_up_public_report`

```text
涨停对外归因报告.
```

<h4 id="api-margin-trading-details"><code>margin_trading_details</code></h4>

- 接口名称：融资融券明细
- HTTP：`GET`
- Path：`api/v1/market/data/margin-trading-details`
- 参数：`date`, `start_date`, `end_date`, `stock`, `page`, `page_size`
- 来源文档：`融资融券明细.md`
- 原始接口：`margin_trading_details`

```text
融资融券明细.

Endpoint: ``api/v1/market/data/margin-trading-details``.
Method: ``GET``.
Documented endpoint: ``margin_trading_details``.

Args:
    date: 查询日期 YYYYMMDD，必须为交易日；不传则使用前一交易日快照；不能与 start_date/end_date 同时使用 (type: string; required: N).
    start_date: 区间查询开始日期 YYYYMMDD；须与 end_date、stock 同时提供，间隔不能超过 3 年 (type: string; required: N).
    end_date: 区间查询结束日期 YYYYMMDD；须与 start_date、stock 同时提供 (type: string; required: N).
    stock: 股票代码过滤条件 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-market-sentiment"><code>market_sentiment</code></h4>

- 接口名称：市场情绪
- HTTP：`GET`
- Path：`api/v2/market/data/market-sentiment`
- 参数：`trade_date`
- 来源文档：`市场情绪.md`
- 原始接口：`market_sentiment`

```text
市场情绪.

Endpoint: ``api/v2/market/data/market-sentiment``.
Method: ``GET``.
Documented endpoint: ``market_sentiment``.

Args:
    trade_date: 交易日期 YYYYMMDD，最早 20240102 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    默认返回单行 pandas ``DataFrame``；``as_dataframe=False`` 时返回 ``data``
    对象，``raw=True`` 时返回完整 JSON 信封。非交易日、未来日期、早于
    20240102 或当日数据尚未生成时，服务端返回 ``200`` 且 ``data`` 为
    ``None``；此时 SDK 不做解包，``as_dataframe=False`` 返回完整信封
    （``code`` / ``message`` / ``data``），默认 ``DataFrame`` 含
    ``code`` / ``message`` / ``data`` 三列。
```

<h4 id="api-namechange"><code>namechange</code></h4>

- 接口名称：股票曾用名
- HTTP：`GET`
- Path：`api/v1/market/data/namechange`
- 参数：`trade_code`, `start_date`, `end_date`
- 来源文档：`股票曾用名.md`
- 原始接口：`get_namechange`

```text
股票曾用名.

Endpoint: ``api/v1/market/data/namechange``.
Method: ``GET``.
Documented endpoint: ``get_namechange``.

Args:
    trade_code: 股票代码（带 .SZ/.SH 后缀），支持逗号分隔多个 (type: string; required: Y).
    start_date: 过滤区间起始日期，``YYYYMMDD`` 格式 (type: string; required: N).
    end_date: 过滤区间结束日期，``YYYYMMDD`` 格式；与 ``start_date`` 同时提供时须 ``start_date`` ≤ ``end_date`` (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-northbound"><code>northbound</code></h4>

- 接口名称：北向资金交易
- HTTP：`GET`
- Path：`api/v1/market/data/northbound`
- 参数：`date`
- 来源文档：`北向资金交易.md`
- 原始接口：`northbound`

```text
北向资金交易.

Endpoint: ``api/v1/market/data/northbound``.
Method: ``GET``.
Documented endpoint: ``northbound``.

Args:
    date: 交易日，格式 YYYYMMDD (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-performance-forecasts-paginated"><code>performance_forecasts_paginated</code></h4>

- 接口名称：业绩预告
- HTTP：`GET`
- Path：`api/v1/market/data/finance/stock-performance-forecast`
- 参数：`stock_code`, `year`, `report_type`, `page`, `page_size`
- 来源文档：`业绩预告.md`
- 原始接口：`performance_forecasts_paginated`

```text
业绩预告.

Endpoint: ``api/v1/market/data/finance/stock-performance-forecast``.
Method: ``GET``.
Documented endpoint: ``performance_forecasts_paginated``.

Args:
    stock_code: A 股代码，6 位数字 + 后缀（如 000001.SZ）；存在则进入模式A 单票查询 (type: string; required: N).
    year: 年份（模式B 必填），如 2024 (type: int; required: N).
    report_type: 报告期类型（模式B 必填）：q1 / q2 / q3 / annual (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-pledge-summary"><code>pledge_summary</code></h4>

- 接口名称：股权质押汇总
- HTTP：`GET`
- Path：`api/v1/market/data/pledge/pledge-summary`
- 参数：`page`, `page_size`
- 来源文档：`股权质押汇总.md`
- 原始接口：`stock_pledge_summary`

```text
股权质押汇总.

Endpoint: ``api/v1/market/data/pledge/pledge-summary``.
Method: ``GET``.
Documented endpoint: ``stock_pledge_summary``.

Args:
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-price-change"><code>price_change</code></h4>

- 接口名称：价格变动
- HTTP：`GET`
- Path：`api/v2/market/data/price/get-price-change`
- 参数：`stock_code`, `base_date`, `n`, `direction`
- 来源文档：`价格变动.md`
- 原始接口：`get_price_change`

```text
价格变动.

Endpoint: ``api/v1/market/data/price/get-price-change``.
Method: ``GET``.
Documented endpoint: ``get_price_change``.

Args:
    stock_code: 目标股票 6 位纯数字代码，兼容沪市/深市/创业板/科创板 (type: string; required: Y).
    base_date: 涨跌幅计算基准日，格式 YYYYMMDD (type: string; required: Y).
    n: 需计算的有效交易日数量，建议不超过 365 (type: uint32; required: Y).
    direction: 计算方向：forward（基准日为结束日）/ backward（基准日为开始日） (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-risk-warning-stocks"><code>risk_warning_stocks</code></h4>

- 接口名称：风险警示股
- HTTP：`GET`
- Path：`api/v1/market/data/risk-warning-stocks`
- 参数：`date`, `page`, `page_size`
- 来源文档：`风险警示股.md`
- 原始接口：`risk_warning_stocks`

```text
风险警示股.

Endpoint: ``api/v1/market/data/risk-warning-stocks``.
Method: ``GET``.
Documented endpoint: ``risk_warning_stocks``.

Args:
    date: 交易日，格式 YYYYMMDD (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-search"><code>search</code></h4>

- 接口名称：标的搜索
- HTTP：`GET`
- Path：`api/v1/market/security/search/`
- 参数：`query`, `limit`
- 来源文档：`标的搜索.md`
- 原始接口：`search`

```text
标的搜索.

Endpoint: ``api/v1/market/security/search/``.
Method: ``GET``.
Documented endpoint: ``search``.

Args:
    query: 搜索关键词；支持名称、标的代码、拼音全拼/首字母；大小写不敏感，自动 trim (type: string; required: Y).
    limit: 返回最大条数，默认 1 (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-southbound"><code>southbound</code></h4>

- 接口名称：南向资金交易
- HTTP：`GET`
- Path：`api/v1/market/data/southbound`
- 参数：`date`
- 来源文档：`南向资金交易.md`
- 原始接口：`southbound`

```text
南向资金交易.

Endpoint: ``api/v1/market/data/southbound``.
Method: ``GET``.
Documented endpoint: ``southbound``.

Args:
    date: 交易日，格式 YYYYMMDD (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stk-alert-broker"><code>stk_alert_broker</code></h4>

- 接口名称：交易所重点提示证券
- HTTP：`GET`
- Path：`api/v2/market/data/stk-alert-broker`
- 参数：`ts_code`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`交易所重点提示证券.md`
- 原始接口：`stk_alert_broker`

```text
交易所重点提示证券.
```

<h4 id="api-stk-limit"><code>stk_limit</code></h4>

- 接口名称：涨跌停价
- HTTP：`GET`
- Path：`api/v1/market/data/stk-limit`
- 参数：`instrument_type`, `symbol`, `symbol_id`, `market_id`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`涨跌停价.md`
- 原始接口：`stk_limit`

```text
涨跌停价.

Endpoint: ``api/v1/market/data/stk-limit``.
Method: ``GET``.
Documented endpoint: ``stk_limit``.

Args:
    instrument_type: 标的类型：stock / etf / cb；不传返回三类（排除指数） (type: string; required: N).
    symbol: 标的代码，支持 000001.SZ / 000001.XSHE / 600519.SH 等；存在时忽略 symbol_id+market_id (type: string; required: N).
    symbol_id: 标的 ID，与 market_id 配合使用 (type: int32; required: N).
    market_id: 市场 ID，与 symbol_id 配合使用 (type: int16; required: N).
    trade_date: 交易日 YYYYMMDD，查单日全市场时使用 (type: int32; required: N).
    start_date: 单票历史区间起始日 YYYYMMDD（需配 symbol 或 symbol_id+market_id） (type: int32; required: N).
    end_date: 单票历史区间结束日 YYYYMMDD (type: int32; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stk-manager-hold"><code>stk_manager_hold</code></h4>

- 接口名称：上市公司管理层持股
- HTTP：`GET`
- Path：`api/v1/market/data/stk-manager-hold`
- 参数：`trade_code`, `end_date`
- 来源文档：`上市公司管理层持股.md`
- 原始接口：`get_stk_manager_hold`

```text
上市公司管理层持股.

Endpoint: ``api/v1/market/data/stk-manager-hold``.
Method: ``GET``.
Documented endpoint: ``get_stk_manager_hold``.

Args:
    trade_code: 股票代码（带 .SZ/.SH 后缀），支持逗号分隔多个 (type: string; required: Y).
    end_date: 截止日期，精确匹配，``YYYYMMDD`` 格式 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stk-manager-pay"><code>stk_manager_pay</code></h4>

- 接口名称：上市公司管理层薪酬
- HTTP：`GET`
- Path：`api/v1/market/data/stk-manager-pay`
- 参数：`trade_code`, `end_date`
- 来源文档：`上市公司管理层薪酬.md`
- 原始接口：`get_stk_manager_pay`

```text
上市公司管理层薪酬.

Endpoint: ``api/v1/market/data/stk-manager-pay``.
Method: ``GET``.
Documented endpoint: ``get_stk_manager_pay``.

Args:
    trade_code: 股票代码（带 .SZ/.SH 后缀），支持逗号分隔多个 (type: string; required: Y).
    end_date: 截止日期，精确匹配，``YYYYMMDD`` 格式 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stk-managers"><code>stk_managers</code></h4>

- 接口名称：上市公司管理层
- HTTP：`GET`
- Path：`api/v1/market/data/stk-managers`
- 参数：`trade_code`, `candi_date`, `begin_date`, `end_date`
- 来源文档：`上市公司管理层.md`
- 原始接口：`get_stk_managers`

```text
上市公司管理层.

Endpoint: ``api/v1/market/data/stk-managers``.
Method: ``GET``.
Documented endpoint: ``get_stk_managers``.

Args:
    trade_code: 股票代码（带 .SZ/.SH 后缀），支持逗号分隔多个 (type: string; required: Y).
    candi_date: 候选日期，精确匹配，``YYYYMMDD`` 格式 (type: string; required: N).
    begin_date: 任职起始日过滤，``YYYYMMDD`` 格式 (type: string; required: N).
    end_date: 任职截止日过滤，``YYYYMMDD`` 格式；与 ``begin_date`` 同时提供时须 ``begin_date`` ≤ ``end_date`` (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stk-premarket"><code>stk_premarket</code></h4>

- 接口名称：盘前数据
- HTTP：`GET`
- Path：`api/v2/market/data/stk-premarket`
- 参数：`ts_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`盘前数据.md`
- 原始接口：`stk_premarket`

```text
盘前数据.

Endpoint: ``api/v2/market/data/stk-premarket``.
Method: ``GET``.
Documented endpoint: ``stk_premarket``.

Args:
    ts_code: 股票代码，如 000001.SZ / 600519.SH (type: string; required: N).
    trade_date: 交易日 YYYYMMDD，查单日全市场时使用 (type: int32; required: N).
    start_date: 单票历史区间起始日 YYYYMMDD（需配 ts_code） (type: int32; required: N).
    end_date: 单票历史区间结束日 YYYYMMDD (type: int32; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stk-shock"><code>stk_shock</code></h4>

- 接口名称：个股异常波动
- HTTP：`GET`
- Path：`api/v2/market/data/stk-shock`
- 参数：`ts_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`个股异常波动.md`
- 原始接口：`stk_shock`

```text
个股异常波动.
```

<h4 id="api-stk-surv"><code>stk_surv</code></h4>

- 接口名称：个股严重异常波动
- HTTP：`GET`
- Path：`api/v2/market/data/stk-surv`
- 参数：`ts_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`个股严重异常波动.md`
- 原始接口：`stk_surv`

```text
个股严重异常波动.
```

<h4 id="api-stock-adjust-factor"><code>stock_adjust_factor</code></h4>

- 接口名称：股票复权因子
- HTTP：`GET`
- Path：`api/v1/market/data/stock-adjust-factor`
- 参数：`symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`股票复权因子.md`
- 原始接口：`stock_adjust_factor`

```text
股票复权因子.

Endpoint: ``api/v1/market/data/stock-adjust-factor``.
Method: ``GET``.
Documented endpoint: ``stock_adjust_factor``.

Args:
    symbol: 股票代码，支持纯数字或带后缀格式；区间扫描必填 (type: string; required: N).
    trade_date: 交易日期 YYYYMMDD；空则默认当天，非交易日回退前一交易日 (type: string; required: N).
    start_date: 区间起始日期 YYYYMMDD；区间扫描必填且需配 symbol (type: string; required: N).
    end_date: 区间结束日期 YYYYMMDD；区间扫描必填且需配 symbol (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-candlesticks"><code>stock_candlesticks</code></h4>

- 接口名称：股票K线
- HTTP：`GET`
- Path：`api/v1/market/data/stock-candlesticks`
- 参数：`symbol`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit`
- 来源文档：`股票K线.md`
- 原始接口：`stock_candlesticks`

```text
股票K线.

Endpoint: ``api/v1/market/data/stock-candlesticks``.
Method: ``GET``.
Documented endpoint: ``stock_candlesticks``.

Args:
    symbol: 标的代码，如 000001.SZ、600519.XSHG；长短市场后缀均支持 (type: SymbolKey; required: Y).
    interval_unit: 周期单位：Minute/Day/Week/Month/Year (type: enum; required: Y).
    adjust_kind: 复权：None（默认，除权）/Forward（前复权）/Backward（后复权） (type: enum; required: N).
    since_ts_millis: 开始时间戳，单位毫秒；分钟 K 线与 until 跨度 ≤3 天 (type: DateTime(ms); required: N).
    until_ts_millis: 结束时间戳，单位毫秒 (type: DateTime(ms); required: Y).
    limit: 返回条数上限；未传 since 和 limit 时默认 50 (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-candlesticks-daily"><code>stock_candlesticks_daily</code></h4>

- 接口名称：股票日K快照
- HTTP：`GET`
- Path：`api/v1/market/data/stock-candlesticks-daily`
- 参数：`trade_date`, `page`, `page_size`
- 来源文档：`股票日K快照.md`
- 原始接口：`stock_candlesticks_daily`

```text
股票日K快照.
```

<h4 id="api-stock-capital-flows"><code>stock_capital_flows</code></h4>

- 接口名称：股票资金流向
- HTTP：`GET`
- Path：`api/v1/market/data/stock-capital-flows`
- 参数：`date`, `time`, `symbol`, `page`, `page_size`
- 来源文档：`股票资金流向.md`
- 原始接口：`stock_capital_flows_paginated`

```text
股票资金流向.

Endpoint: ``api/v1/market/data/stock-capital-flows``.
Method: ``GET``.
Documented endpoint: ``stock_capital_flows_paginated``.

Args:
    date: 查询日期 YYYYMMDD；传入时查询该日 15:30 快照 (type: string; required: N).
    time: 15 分钟切片，格式 HHMM；必须与 date 同时使用 (type: string; required: N).
    symbol: 精确股票代码，例如 600000.SH、000001.SZ、830001.BJ (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-comment-desire-em"><code>stock_comment_desire_em</code></h4>

- 接口名称：千股千评意愿度
- HTTP：`GET`
- Path：`api/v1/market/data/stock-comment/desire`
- 参数：`symbol`
- 来源文档：`千股千评意愿度.md`
- 原始接口：`stock_comment_desire_em`

```text
千股千评意愿度.

Endpoint: ``api/v1/market/data/stock-comment/desire``.
Method: ``GET``.
Documented endpoint: ``stock_comment_desire_em``.

Args:
    symbol: 证券代码（纯数字，如 600000） (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-comment-em"><code>stock_comment_em</code></h4>

- 接口名称：千股千评
- HTTP：`GET`
- Path：`api/v1/market/data/stock-comment/index`
- 参数：`page`, `page_size`
- 来源文档：`千股千评.md`
- 原始接口：`stock_comment_em`

```text
千股千评.

Endpoint: ``api/v1/market/data/stock-comment/index``.
Method: ``GET``.
Documented endpoint: ``stock_comment_em``.

Args:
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-comment-focus-em"><code>stock_comment_focus_em</code></h4>

- 接口名称：千股千评关注度
- HTTP：`GET`
- Path：`api/v1/market/data/stock-comment/focus`
- 参数：`symbol`
- 来源文档：`千股千评关注度.md`
- 原始接口：`stock_comment_focus_em`

```text
千股千评关注度.

Endpoint: ``api/v1/market/data/stock-comment/focus``.
Method: ``GET``.
Documented endpoint: ``stock_comment_focus_em``.

Args:
    symbol: 证券代码（纯数字，如 600000） (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-comment-org-participate-em"><code>stock_comment_org_participate_em</code></h4>

- 接口名称：机构参与度
- HTTP：`GET`
- Path：`api/v1/market/data/stock-comment/org-participate`
- 参数：`symbol`
- 来源文档：`机构参与度.md`
- 原始接口：`stock_comment_org_participate_em`

```text
机构参与度.

Endpoint: ``api/v1/market/data/stock-comment/org-participate``.
Method: ``GET``.
Documented endpoint: ``stock_comment_org_participate_em``.

Args:
    symbol: 证券代码（纯数字，如 600000） (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-comment-score-em"><code>stock_comment_score_em</code></h4>

- 接口名称：千股千评评分
- HTTP：`GET`
- Path：`api/v1/market/data/stock-comment/score`
- 参数：`symbol`
- 来源文档：`千股千评评分.md`
- 原始接口：`stock_comment_score_em`

```text
千股千评评分.

Endpoint: ``api/v1/market/data/stock-comment/score``.
Method: ``GET``.
Documented endpoint: ``stock_comment_score_em``.

Args:
    symbol: 证券代码（纯数字，如 600000） (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-connect-members"><code>stock_connect_members</code></h4>

- 接口名称：互联互通成份
- HTTP：`GET`
- Path：`api/v1/market/data/stock-connect-members`
- 参数：`direction`, `channel`, `page`, `page_size`
- 来源文档：`互联互通成份.md`
- 原始接口：`stock_connect_members`

```text
互联互通成份.

Endpoint: ``api/v1/market/data/stock-connect-members``.
Method: ``GET``.
Documented endpoint: ``stock_connect_members``.

Args:
    direction: 互联互通方向：`north` 北向或 `south` 南向，大小写不敏感 (type: string; required: Y).
    channel: 交易通道：`SH` 上交所通道或 `SZ` 深交所通道，大小写不敏感 (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-daec-stocks"><code>stock_daec_stocks</code></h4>

- 接口名称：A股行情列表
- HTTP：`GET`
- Path：`api/v1/market/data/daec/stocks/{board}`
- 参数：`board`, `page`, `page_size`, `filter`, `order_by`
- 来源文档：`A股行情列表.md`
- 原始接口：`stock_daec_stocks`

```text
A股行情列表（DAEC 全字段族）.

Endpoint: ``api/v1/market/data/daec/stocks/{board}``.
Method: ``GET``.
Documented endpoint: ``stock_daec_stocks``.

Args:
    board: 板块路径参数，如 all / xshg / xshe / bjse (type: string; required: Y).
    page: Page number, starting from 1. If omitted, the server default is used unless ``limit`` or ``all_pages`` is set.
    page_size: Rows per page. The SDK validates this against the endpoint-specific maximum.
    limit: Maximum number of rows to return. The SDK may fetch multiple pages to satisfy this limit.
    all_pages: Fetch and combine pages until the server reports the last page.
    max_pages: Optional safety cap for ``all_pages``.
    filter: 筛选表达式，如 ``close > 10`` 或 ``name.contains("银行")`` (type: string; required: N).
    order_by: 排序表达式，如 ``change_rate desc`` (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-description"><code>stock_description</code></h4>

- 接口名称：股票基础信息
- HTTP：`GET`
- Path：`api/v1/market/data/stock-description`
- 参数：`symbol_id`, `page`, `page_size`
- 来源文档：`股票基础信息.md`
- 原始接口：`stock_description`

```text
股票基础信息.
```

<h4 id="api-stock-dividends"><code>stock_dividends</code></h4>

- 接口名称：股票分红记录
- HTTP：`GET`
- Path：`api/v1/market/data/stock-dividends`
- 参数：`symbol`, `since_date`, `until_date`, `page`, `page_size`
- 来源文档：`股票分红记录.md`
- 原始接口：`stock_dividends`

```text
股票分红记录.

Endpoint: ``api/v1/market/data/stock-dividends``.
Method: ``GET``.
Documented endpoint: ``stock_dividends``.

Args:
    symbol: 标的代码，支持带交易所后缀的股票代码 (type: string; required: N).
    since_date: 开始公告日期，格式 `YYYY-MM-DD`；与 `until_date` 成对传入 (type: string; required: N).
    until_date: 结束公告日期，格式 `YYYY-MM-DD`；与 `since_date` 成对传入且不得早于开始日期 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-factor"><code>stock_factor</code></h4>

- 接口名称：股票技术面因子
- HTTP：`GET`
- Path：`api/v2/market/data/stock-factor`
- 参数：`symbol`, `trade_date`, `category`
- 来源文档：`股票技术面因子.md`
- 原始接口：`market_stock_factor`

```text
股票技术面因子.

Endpoint: ``api/v2/market/data/stock-factor``.
Method: ``GET``.
Documented endpoint: ``market_stock_factor``.

Args:
    symbol: 沪深北 A 股代码，必须带交易所后缀，如 ``000001.SZ`` (type: string; required: Y).
    trade_date: 目标日期 YYYYMMDD；不传时以当前日期为目标日期 (type: string; required: N).
    category: 返回字段分类：``quote``、``valuation``、``capital``、``trend``、``momentum``、``volatility``、``volume`` 或 ``sentiment``；不传时返回全部字段 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``。服务端把因子放在
    ``data.values``，SDK 直接返回该对象（``as_dataframe=True`` 时为单行
    ``DataFrame``）。
```

<h4 id="api-stock-filter"><code>stock_filter</code></h4>

- 接口名称：股票筛选
- HTTP：`GET`
- Path：`api/v2/market/data/stock-list/filter`
- 参数：`symbol`, `board`, `listing_date_since`, `page`, `page_size`
- 来源文档：`股票筛选.md`
- 原始接口：`get_stock_filter`

```text
股票筛选.

Endpoint: ``api/v1/market/data/stock-list/filter``.
Method: ``GET``.
Documented endpoint: ``get_stock_filter``.

Args:
    symbol: 单标的代码（如 `600519`、`600519.SH`、`600519.XSHG`）；传入后忽略 board 与 listing_date_since (type: string; required: N).
    board: 板块/交易所筛选：`star` / `chi_next` / `bjse` / `xshg` / `xshe` / `main` (type: string; required: N).
    listing_date_since: 上市日期起点 YYYYMMDD，筛选此后上市的股票 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-float-holders"><code>stock_float_holders</code></h4>

- 接口名称：十大流通股东
- HTTP：`GET`
- Path：`api/v1/market/data/holder/stock-holder-ften`
- 参数：`stock_code`, `is_last`, `page`, `page_size`
- 来源文档：`十大流通股东.md`
- 原始接口：`get_stock_holder_float_top10`

```text
十大流通股东.

Endpoint: ``api/v1/market/data/holder/stock-holder-ften``.
Method: ``GET``.
Documented endpoint: ``get_stock_holder_float_top10``.

Args:
    stock_code: 标的代码，指定时返回该标的全部历史数据 (type: string; required: N).
    is_last: 是否取所有标的最新一期，true 时按 page/page_size 分页 (type: bool; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-ggmx-buy-ranking"><code>stock_ggmx_buy_ranking</code></h4>

- 接口名称：董监高增持排名
- HTTP：`GET`
- Path：`api/v2/market/data/holder/stock-ggmx-buy-ranking`
- 参数：`time_range`, `page`, `page_size`
- 来源文档：`董监高增持排名.md`
- 原始接口：`stock_ggmx_buy_ranking_handler`

```text
董监高增持排名.

Endpoint: ``api/v2/market/data/holder/stock-ggmx-buy-ranking``.
Method: ``GET``.
Documented endpoint: ``stock_ggmx_buy_ranking_handler``.

Args:
    time_range: 时间范围：1m / 3m / 6m / 1y / 2y，默认 1m，别名 timeRange (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-ggmx-sell-ranking"><code>stock_ggmx_sell_ranking</code></h4>

- 接口名称：董监高减持排名
- HTTP：`GET`
- Path：`api/v2/market/data/holder/stock-ggmx-sell-ranking`
- 参数：`time_range`, `page`, `page_size`
- 来源文档：`董监高减持排名.md`
- 原始接口：`stock_ggmx_sell_ranking_handler`

```text
董监高减持排名.

Endpoint: ``api/v2/market/data/holder/stock-ggmx-sell-ranking``.
Method: ``GET``.
Documented endpoint: ``stock_ggmx_sell_ranking_handler``.

Args:
    time_range: 时间范围：1m / 3m / 6m / 1y / 2y，默认 1m，别名 timeRange (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-history-list"><code>stock_history_list</code></h4>

- 接口名称：股票历史列表
- HTTP：`GET`
- Path：`api/v1/market/data/stock-history-list`
- 参数：`trade_date`, `code`, `page`, `page_size`
- 来源文档：`股票历史列表.md`
- 原始接口：`stock_history_list`

```text
股票历史列表.

Endpoint: ``api/v1/market/data/stock-history-list``.
Method: ``GET``.
Documented endpoint: ``stock_history_list``.

Args:
    trade_date: 查询交易日，格式 YYYYMMDD (type: integer; required: Y).
    code: 股票代码，支持 600000.SH、600000.XSHG 或纯 6 位数字；不传返回当日全部主板股票 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-holders"><code>stock_holders</code></h4>

- 接口名称：十大股东
- HTTP：`GET`
- Path：`api/v1/market/data/holder/stock-holder-ten`
- 参数：`stock_code`, `is_last`, `page`, `page_size`
- 来源文档：`十大股东.md`
- 原始接口：`get_stock_holder_top10`

```text
十大股东.

Endpoint: ``api/v1/market/data/holder/stock-holder-ten``.
Method: ``GET``.
Documented endpoint: ``get_stock_holder_top10``.

Args:
    stock_code: 标的代码，指定时返回该标的全部历史数据 (type: string; required: N).
    is_last: 是否取所有标的最新一期，true 时按 page/page_size 分页 (type: bool; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-holders-number"><code>stock_holders_number</code></h4>

- 接口名称：股东人数
- HTTP：`GET`
- Path：`api/v1/market/data/holder/stock-holder-nums`
- 参数：`stock_code`, `is_last`, `page`, `page_size`
- 来源文档：`股东人数.md`
- 原始接口：`get_stock_holder_nums`

```text
股东人数.

Endpoint: ``api/v1/market/data/holder/stock-holder-nums``.
Method: ``GET``.
Documented endpoint: ``get_stock_holder_nums``.

Args:
    stock_code: 标的代码，指定时返回该标的全部历史数据 (type: string; required: N).
    is_last: 是否取所有标的最新一期，true 时按 page/page_size 分页 (type: bool; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-institution-holdings"><code>stock_institution_holdings</code></h4>

- 接口名称：机构持股
- HTTP：`GET`
- Path：`api/v2/market/data/share/stock-institution-holdings`
- 参数：`year`, `report_type`, `inst_type`, `page`, `page_size`
- 来源文档：`机构持股.md`
- 原始接口：`get_stock_institution_holdings`

```text
机构持股.

Endpoint: ``api/v2/market/data/share/stock-institution-holdings``.
Method: ``GET``.
Documented endpoint: ``get_stock_institution_holdings``.

Args:
    year: 年份 (type: int; required: Y).
    report_type: 报告类型：q1 / q2 / q3 / annual / announcement (type: ReportType; required: Y).
    inst_type: 机构类型：all_inst / fund / qfii / insurance / social_security / securities / trust / other (type: InstitutionType; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-institution-holdings-detail"><code>stock_institution_holdings_detail</code></h4>

- 接口名称：机构持股明细
- HTTP：`GET`
- Path：`api/v2/market/data/share/stock-institution-holdings-detail`
- 参数：`stock_code`, `year`, `report_type`, `inst_type`, `page`, `page_size`
- 来源文档：`机构持股明细.md`
- 原始接口：`get_stock_institution_holdings_detail`

```text
机构持股明细.

Endpoint: ``api/v2/market/data/share/stock-institution-holdings-detail``.
Method: ``GET``.
Documented endpoint: ``get_stock_institution_holdings_detail``.

Args:
    stock_code: 股票代码 (type: string; required: Y).
    year: 年份 (type: int; required: Y).
    report_type: 报告类型：q1 / q2 / q3 / annual / announcement (type: ReportType; required: Y).
    inst_type: 机构类型：all_inst / fund / qfii / insurance / social_security / securities / trust / other (type: InstitutionType; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-institution-share-holdings"><code>stock_institution_share_holdings</code></h4>

- 接口名称：机构股本持股
- HTTP：`GET`
- Path：`api/v2/market/data/institution/institution-share-holdings`
- 参数：`institution_id`, `year`, `report_type`, `invest_type`
- 来源文档：`机构股本持股.md`
- 原始接口：`get_stock_institution_share_holdings`

```text
机构股本持股.

Endpoint: ``api/v2/market/data/institution/institution-share-holdings``.
Method: ``GET``.
Documented endpoint: ``get_stock_institution_share_holdings``.

Args:
    institution_id: 机构 ID (type: string; required: Y).
    year: 年份 (type: int; required: Y).
    report_type: 报告类型：q1 / q2 / q3 / annual / announcement (type: ReportType; required: Y).
    invest_type: 持仓类型：all / stock / fund / bond / other (type: InvestType; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-intraday"><code>stock_intraday</code></h4>

- 接口名称：股票跨日分时行情
- HTTP：`GET`
- Path：`api/v4/market/data/stock-intraday`
- 参数：`symbol`, `range`, `days`, `ts_ms`
- 来源文档：`股票跨日分时行情.md`
- 原始接口：`stock_intraday`

```text
股票跨日分时行情.

Endpoint: ``api/v4/market/data/stock-intraday``.
Method: ``GET``.
Documented endpoint: ``stock_intraday``.

Args:
    symbol: 股票代码，需带市场后缀，如 600000.SH、000001.SZ；不接受裸代码 (type: string; required: Y).
    range: 预置时间区间：Today（当日）/ FiveDays（当日及此前 4 个交易日，默认），大小写敏感 (type: string; required: N).
    days: 1～5；查询当日及此前 N-1 个交易日，1 表示当日 (type: int; required: N).
    ts_ms: 当日过滤起点，Unix 毫秒时间戳，包含起点；不能通过它指定历史日期 (type: int(ms); required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-stock-intraday-auction-volume"><code>stock_intraday_auction_volume</code></h4>

- 接口名称：连续竞价成交量
- HTTP：`GET`
- Path：`api/v2/market/data/intraday-auction-volume`
- 参数：`trade_date`, `page`, `page_size`
- 来源文档：`连续竞价成交量.md`
- 原始接口：`stock_intraday_auction_volume`

```text
集合竞价成交量.

Endpoint: ``api/v1/market/data/intraday-auction-volume``.
Method: ``GET``.
Documented endpoint: ``stock_intraday_auction_volume``.

Args:
    trade_date: 交易日期 YYYYMMDD；不传返回当日实时数据 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-intraday-prices"><code>stock_intraday_prices</code></h4>

- 接口名称：标的分时数据
- HTTP：`GET`
- Path：`api/v4/market/data/daec/history/prices`
- 参数：`symbol`, `range`, `days`, `ts_ms`
- 来源文档：`标的分时数据.md`
- 原始接口：`daec_history_prices`

```text
标的分时数据.

Endpoint: ``api/v4/market/data/daec/history/prices``.
Method: ``GET``.
Documented endpoint: ``daec_history_prices``.

Args:
    symbol: 标的代码，如 600000.XSHG (type: string; required: Y).
    range: 预置时间区间：Today / FiveDays (type: string; required: N).
    days: 近 N 个交易日至今 (type: uint32; required: N).
    ts_ms: 起始毫秒时间戳 (type: int64; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-stock-ipos"><code>stock_ipos</code></h4>

- 接口名称：股票IPO
- HTTP：`GET`
- Path：`api/v1/market/data/stock-ipos`
- 参数：`page`, `page_size`
- 来源文档：`股票IPO.md`
- 原始接口：`stock_ipos`

```text
股票IPO.

Endpoint: ``api/v1/market/data/stock-ipos``.
Method: ``GET``.
Documented endpoint: ``stock_ipos``.

Args:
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-list"><code>stock_list</code></h4>

- 接口名称：股票列表
- HTTP：`GET`
- Path：`api/v1/market/data/stock-list`
- 参数：`page`, `page_size`
- 来源文档：`股票列表.md`
- 原始接口：`get_stock_list`

```text
股票列表.

Endpoint: ``api/v1/market/data/stock-list``.
Method: ``GET``.
Documented endpoint: ``get_stock_list``.

Args:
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-market"><code>stock_market</code></h4>

- 接口名称：市场行情快照
- HTTP：`GET`
- Path：`api/v1/market/data/daec/market/snapshot`
- 参数：`scope`
- 来源文档：`市场行情快照.md`
- 原始接口：`stock_market`

```text
股票市场行情.

Endpoint: ``api/v1/market/data/daec/market/snapshot``.
Method: ``GET``.
Documented endpoint: ``stock_market``.

Args:
    scope: 市场范围：ChinaStock(默认) / Xshg / Xshe / Bjse (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-market-distribution-intraday"><code>stock_market_distribution_intraday</code></h4>

- 接口名称：市场涨跌分布分时
- HTTP：`GET`
- Path：`api/v2/market/data/market-distribution-intraday`
- 参数：-
- 来源文档：`市场涨跌分布分时.md`
- 原始接口：`stock_market_distribution_intraday`

```text
市场涨跌分布分时.

Endpoint: ``api/v2/market/data/market-distribution-intraday``.
Method: ``GET``.
Documented endpoint: ``stock_market_distribution_intraday``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged.

Returns:
    A pandas ``DataFrame`` by default, Python rows when ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-stock-minute-seal"><code>stock_minute_seal</code></h4>

- 接口名称：股票分钟封单金额
- HTTP：`GET`
- Path：`api/v2/market/data/stock-minute-seal`
- 参数：`trade_date`, `symbol`
- 来源文档：`股票分钟封单金额.md`
- 原始接口：`stock_minute_seal`
- 说明：返回 `code/message/data`（非分页）。`trade_date` 必填，八位 `YYYYMMDD` 且须为真实日历日，不接受 `YYYY-MM-DD`；`symbol` 可省略，省略时返回该日全部有封单记录的股票。`data` 含 `trade_date`、`sampling`（固定 `last_accepted_quote_per_minute`）与 `stocks`，`stocks[]` 含 `symbol`、`market_id`（3553 沪市 / 3554 深市）与 `minutes`，`minutes[]` 含 `minute`（北京时间 `HH:MM`）、`direction`（`up` 涨停封单 / `down` 跌停封单）、`seal_amount_yuan`（元，十进制字符串）。无匹配数据时成功返回 `stocks: []`。

```text
股票分钟封单金额.
```

<h4 id="api-stock-minutes"><code>stock_minutes</code></h4>

- 接口名称：股票历史分钟行情
- HTTP：`GET`
- Path：`api/v2/market/data/stock_minutes`
- 参数：`symbol`, `interval_value`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit`
- 来源文档：`股票历史分钟行情.md`
- 原始接口：`stock_minutes`

```text
股票历史分钟行情.
```

<h4 id="api-stock-pledge-detail"><code>stock_pledge_detail</code></h4>

- 接口名称：股权质押明细
- HTTP：`GET`
- Path：`api/v1/market/data/pledge/pledge-detail`
- 参数：`stock_code`, `is_last`, `page`, `page_size`
- 来源文档：`股权质押明细.md`
- 原始接口：`stock_pledge_detail`

```text
股权质押明细.

Endpoint: ``api/v1/market/data/pledge/pledge-detail``.
Method: ``GET``.
Documented endpoint: ``stock_pledge_detail``.

Args:
    stock_code: 股票代码（symbol.suffix 格式或纯代码）；不传时需配合 `is_last=true` (type: string; required: N).
    is_last: 是否仅获取最新一期（无 `stock_code` 时必填为 true） (type: bool; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-prev-close"><code>stock_prev_close</code></h4>

- 接口名称：标的昨收价
- HTTP：`GET`
- Path：`api/v1/market/data/daec/history/prev-closes`
- 参数：`symbol`, `since`, `until`
- 来源文档：`标的昨收价.md`
- 原始接口：`stock_prev_close`

```text
股票前收盘价.

Endpoint: ``api/v1/market/data/daec/history/prev-closes``.
Method: ``GET``.
Documented endpoint: ``stock_prev_close``.

Args:
    symbol: 标的代码 (type: SymbolKey; required: Y).
    since: 开始日期，格式 YYYYMMDD (type: date; required: Y).
    until: 结束日期，格式 YYYYMMDD (type: date; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-realtime-day-kline"><code>stock_realtime_day_kline</code></h4>

- 接口名称：股票实时日K线
- HTTP：`GET`
- Path：`api/v4/market/data/stock-realtime-day-kline`
- 参数：`symbols`
- 说明：`symbols` 支持 list/tuple（SDK 自动序列化为逗号分隔字符串）或已是逗号分隔/JSON 字符串的代码列表。
- 来源文档：`股票实时日K线.md`
- 原始接口：`stock_realtime_day_kline`

```text
股票实时日K线.
```

<h4 id="api-stock-realtime-list"><code>stock_realtime_list</code></h4>

- 接口名称：A股行情列表
- HTTP：`GET`
- Path：`api/v1/market/data/stock-list/{board}`
- 参数：`board`, `page`, `page_size`
- 来源文档：`A股行情列表.md`
- 原始接口：`stock_realtime_list`

```text
A股行情列表（stock-list 实时行情族）.

Endpoint: ``api/v1/market/data/stock-list/{board}``.
Method: ``GET``.
Documented endpoint: ``stock_realtime_list``.

Args:
    board: 板块路径参数，如 chi-next / star / new (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-realtime-minute-kline"><code>stock_realtime_minute_kline</code></h4>

- 接口名称：股票实时分钟K线
- HTTP：`GET`
- Path：`api/v4/market/data/stock-realtime-minute-kline`
- 参数：`symbols`
- 说明：`symbols` 支持 list/tuple（SDK 自动序列化为逗号分隔字符串）或已是逗号分隔/JSON 字符串的代码列表。
- 来源文档：`股票实时分钟K线.md`
- 原始接口：`stock_realtime_minute_kline`

```text
股票实时分钟K线.
```

<h4 id="api-stock-share"><code>stock_share</code></h4>

- 接口名称：股本
- HTTP：`GET`
- Path：`api/v2/market/data/share/get-stock-share`
- 参数：`stock_code`, `date`, `date_type`, `page`, `page_size`
- 来源文档：`股本.md`
- 原始接口：`get_stock_share`

```text
股本.

Endpoint: ``api/v2/market/data/share/get-stock-share``.
Method: ``GET``.
Documented endpoint: ``get_stock_share``.

Args:
    stock_code: 股票代码；不传时查询指定日期的全市场股本 (type: string; required: N).
    date: 日期 YYYYMMDD (type: string; required: Y).
    date_type: 日期条件类型：``publish_date``（发布日期，默认）或 ``end_date``（生效日期） (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-share-chg"><code>stock_share_chg</code></h4>

- 接口名称：股东增减持
- HTTP：`GET`
- Path：`api/v1/market/data/holder/stock-share-chg`
- 参数：`stock_code`, `is_last`, `page`, `page_size`
- 来源文档：`股东增减持.md`
- 原始接口：`get_stock_share_chg`

```text
股东增减持.

Endpoint: ``api/v1/market/data/holder/stock-share-chg``.
Method: ``GET``.
Documented endpoint: ``get_stock_share_chg``.

Args:
    stock_code: 标的代码，指定时返回该标的分页历史数据 (type: string; required: N).
    is_last: 是否取所有标的最新一期，true 时按 page/page_size 分页 (type: bool; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-st-history"><code>stock_st_history</code></h4>

- 接口名称：股票历史ST状态
- HTTP：`GET`
- Path：`api/v1/market/data/stock-st-history`
- 参数：`symbol`, `st_type`
- 来源文档：`股票历史ST状态.md`
- 原始接口：`stock_st_history`

```text
股票历史ST状态.

Endpoint: ``api/v1/market/data/stock-st-history``.
Method: ``GET``.
Documented endpoint: ``stock_st_history``.

Args:
    symbol: 股票代码（带 .SH/.SZ 后缀），逗号分隔支持批量，去重后最多 50 只 (type: string; required: Y).
    st_type: 阶段类型过滤，取值 ST / *ST / PT / 退市整理期 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.
```

<h4 id="api-stock-unlock"><code>stock_unlock</code></h4>

- 接口名称：限售解禁
- HTTP：`GET`
- Path：`api/v1/market/data/unlock/stock_unlock`
- 参数：`stock_code`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`限售解禁.md`
- 原始接口：`stock_unlock_handler`

```text
限售解禁.

Endpoint: ``api/v1/market/data/unlock/stock-unlock``.
Method: ``GET``.
Documented endpoint: ``stock_unlock_handler``.

Args:
    stock_code: 证券代码 (type: string; required: Y).
    start_date: 解禁日期起始值 (type: string; required: N).
    end_date: 解禁日期结束值 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-supply-chain-company-supply-chain-companies"><code>supply_chain_company_supply_chain_companies</code></h4>

- 接口名称：供应链公司候选
- HTTP：`GET`
- Path：`api/v3/market/data/supply-chain/company-supply-chain-companies`
- 参数：`trade_code`, `direction`, `page`, `page_size`
- 来源文档：`供应链公司候选.md`
- 原始接口：`supply_chain_company_supply_chain_companies`

```text
供应链公司候选.
```

<h4 id="api-supply-chain-industry-names"><code>supply_chain_industry_names</code></h4>

- 接口名称：供应链行业名称
- HTTP：`GET`
- Path：`api/v3/market/data/supply-chain/industry-names`
- 参数：`-`
- 来源文档：`供应链行业名称.md`
- 原始接口：`supply_chain_industry_names`

```text
供应链行业名称.
```

<h4 id="api-supply-chain-subindustry-subsubindustries"><code>supply_chain_subindustry_subsubindustries</code></h4>

- 接口名称：供应链子行业层级展开
- HTTP：`GET`
- Path：`api/v3/market/data/supply-chain/subindustry-subsubindustries`
- 参数：`industry_name`
- 来源文档：`供应链子行业层级展开.md`
- 原始接口：`supply_chain_subindustry_subsubindustries`

```text
供应链子行业层级展开.
```

<h4 id="api-supply-chain-subindustry-supply-chain"><code>supply_chain_subindustry_supply_chain</code></h4>

- 接口名称：供应链一跳关系
- HTTP：`GET`
- Path：`api/v3/market/data/supply-chain/subindustry-supply-chain`
- 参数：`industry_name`, `direction`
- 来源文档：`供应链一跳关系.md`
- 原始接口：`supply_chain_subindustry_supply_chain`

```text
供应链一跳关系.
```

<h4 id="api-supply-chain-subsubindustry-companies"><code>supply_chain_subsubindustry_companies</code></h4>

- 接口名称：供应链子子行业公司映射
- HTTP：`GET`
- Path：`api/v3/market/data/supply-chain/subsubindustry-companies`
- 参数：`subindustry_name`
- 来源文档：`供应链子子行业公司映射.md`
- 原始接口：`supply_chain_subsubindustry_companies`

```text
供应链子子行业公司映射.
```

<h4 id="api-supply-chain-subsubindustry-parent-subindustries"><code>supply_chain_subsubindustry_parent_subindustries</code></h4>

- 接口名称：供应链子子行业父行业反查
- HTTP：`GET`
- Path：`api/v3/market/data/supply-chain/subsubindustry-parent-subindustries`
- 参数：`subindustry_name`
- 来源文档：`供应链子子行业父行业反查.md`
- 原始接口：`supply_chain_subsubindustry_parent_subindustries`

```text
供应链子子行业父行业反查.
```

<h4 id="api-suspension-list"><code>suspension_list</code></h4>

- 接口名称：停牌列表
- HTTP：`GET`
- Path：`api/v1/market/data/suspension-list`
- 参数：`trade_date`, `page`, `page_size`
- 来源文档：`停牌列表.md`
- 原始接口：`suspension_list`

```text
停牌列表.

Endpoint: ``api/v1/market/data/suspension-list``.
Method: ``GET``.
Documented endpoint: ``suspension_list``.

Args:
    trade_date: 交易日，格式 YYYYMMDD，默认当天 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-tdx-board-daily"><code>tdx_board_daily</code></h4>

- 接口名称：通达信板块日线
- HTTP：`GET`
- Path：`api/v1/market/data/tdx-board-daily`
- 参数：`start_date`, `end_date`, `ts_code`, `board_name`, `board_type`, `board_type_code`, `market`, `page`, `page_size`
- 来源文档：`通达信板块日线.md`
- 原始接口：`tdx_board_daily`

```text
通达信板块日线.

Endpoint: ``api/v1/market/data/tdx-board-daily``.
Method: ``GET``.
Documented endpoint: ``tdx_board_daily``.

Args:
    start_date: 开始日期，格式 YYYYMMDD (type: string; required: Y).
    end_date: 结束日期，格式 YYYYMMDD，不能早于 start_date (type: string; required: Y).
    ts_code: TDX 板块代码，精确匹配 (type: string; required: N).
    board_name: 板块名称，精确匹配 (type: string; required: N).
    board_type: 板块类型，精确匹配，常见值：`HY`、`HY2`、`GN`、`FG`、`DQ` (type: string; required: N).
    board_type_code: 板块类型枚举原始值，精确匹配，范围 0–255 (type: integer; required: N).
    market: TDX K 线市场代码原始值，精确匹配，范围 0–255；板块日线当前通常为 1 (type: integer; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-tdx-board-index"><code>tdx_board_index</code></h4>

- 接口名称：通达信板块指数最新快照
- HTTP：`GET`
- Path：`api/v1/market/data/tdx-board-index`
- 参数：`ts_code`, `board_name`, `board_type`, `board_type_code`, `market`, `page`, `page_size`
- 来源文档：`通达信板块指数最新快照.md`
- 原始接口：`tdx_board_index`

```text
通达信板块指数最新快照.

Endpoint: ``api/v1/market/data/tdx-board-index``.
Method: ``GET``.
Documented endpoint: ``tdx_board_index``.

Args:
    ts_code: TDX 板块代码，精确匹配 (type: string; required: N).
    board_name: 板块名称，精确匹配 (type: string; required: N).
    board_type: 板块类型，精确匹配，常见值：`HY`、`HY2`、`GN`、`FG`、`DQ` (type: string; required: N).
    board_type_code: 板块类型枚举原始值，精确匹配，范围 0–255 (type: integer; required: N).
    market: TDX 市场代码原始值，精确匹配，范围 0–255 (type: integer; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stk-code-change-timeline"><code>stk_code_change_timeline</code></h4>

- 接口名称：A股代码变更时间线
- HTTP：`GET`
- Path：`api/v1/market/data/stk_code_change_timeline`
- 参数：-
- 来源文档：`A股代码变更时间线.md`
- 原始接口：`stk_code_change_timeline`

```text
A股代码变更时间线.

Endpoint: ``api/v1/market/data/stk_code_change_timeline``.
Method: ``GET``.
Documented endpoint: ``stk_code_change_timeline``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``.
```

<h4 id="api-tdx-board-members"><code>tdx_board_members</code></h4>

- 接口名称：通达信板块成分股最新快照
- HTTP：`GET`
- Path：`api/v1/market/data/tdx-board-members`
- 参数：`ts_code`, `board_name`, `board_type`, `board_type_code`, `con_code`, `con_name`, `market`, `page`, `page_size`
- 来源文档：`通达信板块成分股最新快照.md`
- 原始接口：`tdx_board_members`

```text
通达信板块成分股最新快照.

Endpoint: ``api/v1/market/data/tdx-board-members``.
Method: ``GET``.
Documented endpoint: ``tdx_board_members``.

Args:
    ts_code: TDX 板块代码，精确匹配 (type: string; required: N).
    board_name: 板块名称，精确匹配 (type: string; required: N).
    board_type: 板块类型，精确匹配，常见值：`HY`、`HY2`、`GN`、`FG`、`DQ` (type: string; required: N).
    board_type_code: 板块类型枚举原始值，精确匹配，范围 0–255 (type: integer; required: N).
    con_code: 成分证券代码，精确匹配 (type: string; required: N).
    con_name: 成分证券名称，精确匹配 (type: string; required: N).
    market: 成分证券市场，精确匹配：0=深交所、1=上交所、2=北交所 (type: integer; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-signal-latest-snapshot"><code>stock_signal_latest_snapshot</code></h4>

- 信号最新快照
- 原始接口：`stock_signal_latest_snapshot`
- Path：`api/v3/market/data/stock-signal-latest-snapshot`
- Method：`GET`
- 参数：`signal_type`, `page`, `page_size

Documented endpoint: ``stock_signal_latest_snapshot``.

<h4 id="api-ths-stock-daily-flow"><code>ths_stock_daily_flow</code></h4>

- 同花顺个股资金流日度
- 原始接口：`ths_stock_daily_flow`
- Path：`api/v1/market/data/ths-stock-daily-flow`
- Method：`GET`
- 参数：`start_date`, `end_date`, `code`, `name`, `page`, `page_size

Documented endpoint: ``ths_stock_daily_flow``.

<h4 id="api-ths-concept-daily-flow"><code>ths_concept_daily_flow</code></h4>

- 同花顺概念板块资金流日度
- 原始接口：`ths_concept_daily_flow`
- Path：`api/v1/market/data/ths-concept-daily-flow`
- Method：`GET`
- 参数：`start_date`, `end_date`, `board_name`, `page`, `page_size

Documented endpoint: ``ths_concept_daily_flow``.

<h4 id="api-ths-industry-daily-flow"><code>ths_industry_daily_flow</code></h4>

- 同花顺行业板块资金流日度
- 原始接口：`ths_industry_daily_flow`
- Path：`api/v1/market/data/ths-industry-daily-flow`
- Method：`GET`
- 参数：`start_date`, `end_date`, `board_name`, `page`, `page_size

Documented endpoint: ``ths_industry_daily_flow``.

<h4 id="api-ths-industry-constituents"><code>ths_industry_constituents</code></h4>

- 同花顺行业成分股列表
- 原始接口：`ths_industry_constituents`
- Path：`api/v1/market/data/ths-industry-constituents`
- Method：`GET`
- 参数：`industry_code`, `industry_name`, `stock_code`, `stock_name`, `page`, `page_size`

Documented endpoint: ``ths_industry_constituents``.

<h4 id="api-ths-board-kline"><code>ths_board_kline</code></h4>

- 接口名称：同花顺板块K线
- HTTP：`GET`
- Path：`api/v1/market/data/ths-board-kline`
- 参数：`board_code`, `page`, `page_size`
- 来源文档：`同花顺板块K线.md`
- 原始接口：`ths_board_kline`

```text
同花顺板块K线.

Endpoint: ``api/v1/market/data/ths-board-kline``.
Method: ``GET``.
Documented endpoint: ``ths_board_kline``.

Args:
    board_code: 板块代码，如 886056 (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-ths-hot-list"><code>ths_hot_list</code></h4>

- 接口名称：同花顺热榜
- HTTP：`GET`
- Path：`api/v1/market/data/ths-hot-list`
- 参数：`list_type`, `trade_date`, `page`, `page_size`
- 来源文档：`同花顺热榜.md`
- 原始接口：`ths_hot_list`

```text
同花顺热榜.
```

<h4 id="api-trading-calendar"><code>trading_calendar</code></h4>

- 接口名称：交易日历
- HTTP：`GET`
- Path：`api/v1/market/data/time/trading-calendar`
- 参数：`market`, `start_date`, `end_date`
- 来源文档：`交易日历.md`
- 原始接口：`trading_calendar`

```text
交易日历.

Endpoint: ``api/v1/market/data/time/trading-calendar``.
Method: ``GET``.
Documented endpoint: ``trading_calendar``.

Args:
    market: 市场标识 (type: string; required: N).
    start_date: 起始日期 (type: string; required: N).
    end_date: 截止日期 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-ths-board-constituents"><code>ths_board_constituents</code></h4>

- 接口名称：同花顺板块成分股
- HTTP：`GET`
- Path：`api/v1/market/data/ths-board-constituents`
- 参数：`board_code`, `board_name`, `board_type`, `date`, `page`, `page_size`
- 来源文档：`同花顺板块成分股.md`
- 原始接口：`ths_board_constituents`

```text
同花顺板块成分股.
```

<h4 id="api-xueqiu-rank"><code>xueqiu_rank</code></h4>

- 接口名称：雪球股票排名
- HTTP：`GET`
- Path：`api/v1/market/data/xueqiu-rank`
- 参数：`rank_group`, `period`, `trade_date`, `page`, `page_size`
- 来源文档：`雪球股票排名.md`
- 原始接口：`xueqiu_rank`

```text
雪球股票排名.

Endpoint: ``api/v1/market/data/xueqiu-rank``.
Method: ``GET``.
Documented endpoint: ``xueqiu_rank``.

Args:
    rank_group: 榜单组：`follow`（关注）/ `tweet`（讨论）/ `deal`（交易） (type: string; required: N).
    period: 周期：`7d`（本周新增）/ `total`（最热门） (type: string; required: N).
    trade_date: 交易日期，格式 `YYYY-MM-DD`，不传默认取最新 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-yzxdr-detail"><code>yzxdr_detail</code></h4>

- 接口名称：一致行动人明细
- HTTP：`GET`
- Path：`api/v1/market/data/yzxdr-detail`
- 参数：`year`, `quarter`, `stock_code`, `page`, `page_size`
- 来源文档：`一致行动人明细.md`
- 原始接口：`get_yzxdr_detail`

```text
一致行动人明细.

Endpoint: ``api/v1/market/data/yzxdr-detail``.
Method: ``GET``.
Documented endpoint: ``get_yzxdr_detail``.

Args:
    year: 年份（如 2026） (type: uint32; required: Y).
    quarter: 季度，1-4 (type: uint32; required: Y).
    stock_code: 股票代码，6 位数字 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-sector-knowledge-facts"><code>sector_knowledge_facts</code></h4>

- 接口名称：板块事实检索
- HTTP：`GET`
- Path：`api/v3/market/data/sector-knowledge/facts`
- 参数：`sector_name`, `sector_type`, `market`, `keyword`, `keyword_expression`, `fact_category`, `start_date`, `end_date`, `min_influence_score`, `min_reliability_score`, `sort`, `page`, `page_size`
- 来源文档：`板块事实检索.md`
- 原始接口：`sector_knowledge_facts`

```text
板块事实检索.

Endpoint: ``api/v3/market/data/sector-knowledge/facts``.
Method: ``GET``.
Documented endpoint: ``sector_knowledge_facts``.

Args:
    sector_name: 板块标准名称，精确匹配 (type: string; required: N).
    sector_type: 板块类型：industry / concept / region / index_style / macro_asset (type: string; required: N).
    market: 市场：CN / US / HK / KR / JP / global (type: string; required: N).
    keyword: 关键词子串匹配 title、content，最长 200 字符；与 keyword_expression 互斥 (type: string; required: N).
    keyword_expression: 布尔表达式，支持 AND、OR、括号；与 keyword 互斥 (type: string; required: N).
    fact_category: 板块事实分类，可重复传入；同维度多值为 OR (type: string; required: N).
    start_date: 原始发布日期下界，YYYYMMDD (type: string; required: N).
    end_date: 原始发布日期上界，YYYYMMDD (type: string; required: N).
    min_influence_score: 最低影响力，0–100 (type: integer; required: N).
    min_reliability_score: 最低可靠性，0–100 (type: integer; required: N).
    sort: 排序方式：relevance / latest / influence，默认 relevance (type: string; required: N).
    page: 页码，从 1 开始，默认 1，最大 1000.
    page_size: 每页条数，默认 50，最大 200.
    limit: Maximum number of rows to return when aggregating pages.
    all_pages: Fetch every page.
    max_pages: Safety bound when ``all_pages`` is enabled.
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``。关键词或表达式检索须同时提供
    ``sector_name``。
```

<h4 id="api-sector-knowledge-insights"><code>sector_knowledge_insights</code></h4>

- 接口名称：板块洞察检索
- HTTP：`GET`
- Path：`api/v3/market/data/sector-knowledge/insights`
- 参数：`sector_name`, `sector_type`, `market`, `keyword`, `keyword_expression`, `insight_category`, `start_date`, `end_date`, `min_influence_score`, `min_confidence`, `sort`, `page`, `page_size`
- 来源文档：`板块洞察检索.md`
- 原始接口：`sector_knowledge_insights`

```text
板块洞察检索.

Endpoint: ``api/v3/market/data/sector-knowledge/insights``.
Method: ``GET``.
Documented endpoint: ``sector_knowledge_insights``.

Args:
    sector_name: 板块标准名称，精确匹配 (type: string; required: N).
    sector_type: 板块类型：industry / concept / region / index_style / macro_asset (type: string; required: N).
    market: 市场：CN / US / HK / KR / JP / global (type: string; required: N).
    keyword: 关键词子串匹配 title、summary，最长 200 字符；与 keyword_expression 互斥 (type: string; required: N).
    keyword_expression: 布尔表达式，支持 AND、OR、括号；与 keyword 互斥 (type: string; required: N).
    insight_category: 板块洞察分类，可重复传入；同维度多值为 OR (type: string; required: N).
    start_date: 板块洞察生成日期下界，YYYYMMDD (type: string; required: N).
    end_date: 板块洞察生成日期上界，YYYYMMDD (type: string; required: N).
    min_influence_score: 最低影响力，0–100 (type: integer; required: N).
    min_confidence: 最低置信度，0–1 (type: number; required: N).
    sort: 排序方式：relevance / latest / influence / confidence，默认 relevance (type: string; required: N).
    page: 页码，从 1 开始，默认 1，最大 1000.
    page_size: 每页条数，默认 50，最大 200.
    limit: Maximum number of rows to return when aggregating pages.
    all_pages: Fetch every page.
    max_pages: Safety bound when ``all_pages`` is enabled.
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``。关键词、表达式或
    ``min_confidence`` 检索须同时提供 ``sector_name``。
```

<h4 id="api-sector-knowledge-search-options"><code>sector_knowledge_search_options</code></h4>

- 接口名称：板块知识检索选项
- HTTP：`GET`
- Path：`api/v3/market/data/sector-knowledge/search-options`
- 参数：`-`
- 来源文档：`板块知识检索选项.md`
- 原始接口：`sector_knowledge_search_options`

```text
板块知识检索选项.

Endpoint: ``api/v3/market/data/sector-knowledge/search-options``.
Method: ``GET``.
Documented endpoint: ``sector_knowledge_search_options``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    默认返回单行 pandas ``DataFrame``；``as_dataframe=False`` 时返回 ``data`` 对象（含
    ``fact``、``insight``、``sector_type_list``、``market_list``、``sort``），``raw=True``
    时返回完整 JSON 信封。
```

<h4 id="api-sector-knowledge-sectors"><code>sector_knowledge_sectors</code></h4>

- 接口名称：板块描述列表
- HTTP：`GET`
- Path：`api/v3/market/data/sector-knowledge/sectors`
- 参数：`market`, `sector_type`, `name_keyword`
- 来源文档：`板块描述列表.md`
- 原始接口：`sector_knowledge_sectors`

```text
板块描述列表.

Endpoint: ``api/v3/market/data/sector-knowledge/sectors``.
Method: ``GET``.
Documented endpoint: ``sector_knowledge_sectors``.

Args:
    market: 市场过滤：CN / US / HK / KR / JP / global (type: string; required: N).
    sector_type: 板块类型过滤：industry / concept / region / index_style / macro_asset (type: string; required: N).
    name_keyword: 板块标准名或别名关键词，最多返回 10 个候选，最长 100 字符 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``。不分页，返回当前查询匹配的完整板块列表。
```

### 港股数据

<h4 id="api-hk-candlesticks"><code>hk_candlesticks</code></h4>

- 接口名称：港股K线
- HTTP：`GET`
- Path：`api/v2/market/data/hk/hk-candlesticks`
- 参数：`trade_code`, `interval_unit`, `until_date`, `since_date`, `interval_value`, `limit`, `adjust_kind`
- 来源文档：`港股K线.md`
- 原始接口：`get_hk_candlesticks`

```text
港股K线.

Endpoint: ``api/v2/market/data/hk/hk-candlesticks``.
Method: ``GET``.
Documented endpoint: ``get_hk_candlesticks``.

Args:
    trade_code: 港股代码，如 `00700.HK` 或 `700` (type: string; required: Y).
    interval_unit: 间隔单位：day / month / quarter / year (type: string; required: Y).
    until_date: 结束日期（YYYY-MM-DD） (type: date; required: Y).
    since_date: 开始日期（YYYY-MM-DD） (type: date; required: N).
    interval_value: 间隔数值（当前仅支持 1） (type: int; required: N).
    limit: 数量限制（保留最近 N 根） (type: int; required: N).
    adjust_kind: 复权类型：forward(默认/前复权) / none(不复权) (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-hk-market-announcements"><code>hk_market_announcements</code></h4>

- 接口名称：港股公告列表
- HTTP：`GET`
- Path：`api/v2/market/data/announcements/hk-market-announcements`
- 参数：`keyword`, `category`, `stock_code`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`港股公告列表.md`
- 原始接口：`hk_market_announcements`

```text
港股公告列表.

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
```

<h4 id="api-hk-periodic-announcements"><code>hk_periodic_announcements</code></h4>

- 接口名称：港股定期公告列表
- HTTP：`GET`
- Path：`api/v2/market/data/announcements/hk-periodic-announcements`
- 参数：`keyword`, `report_type`, `stock_code`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`港股定期公告列表.md`
- 原始接口：`hk_periodic_announcements`

```text
港股定期公告列表.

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
```

<h4 id="api-eastmoney-us-stock-daily-ohlc"><code>eastmoney_us_stock_daily_ohlc</code></h4>

- 接口名称：东方财富美股日OHLC
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-us-stock-daily-ohlc`
- 参数：`stock_code`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`东方财富美股日OHLC.md`
- 原始接口：`eastmoney_us_stock_daily_kline`

```text
东方财富美股日OHLC.

Endpoint: ``api/v1/market/data/eastmoney-us-stock-daily-ohlc``.
Method: ``GET``.
Documented endpoint: ``eastmoney_us_stock_daily_kline``.

Args:
    stock_code: 股票代码，如 AAPL (type: string; required: Y).
    start_date: 起始日期（含），YYYY-MM-DD 或 YYYYMMDD；不传从最早开始 (type: string; required: N).
    end_date: 截止日期（含），YYYY-MM-DD 或 YYYYMMDD；不传到最晚 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

### 指数专题

<h4 id="api-global-index-daily-kline"><code>global_index_daily_kline</code></h4>

- 接口名称：全球指数日K线
- HTTP：`GET`
- Path：`api/v1/market/data/global-index/daily-kline`
- 参数：`secid`, `start_date`, `end_date`, `limit`
- 来源文档：`全球指数日K线.md`
- 原始接口：`global_index_daily_kline`

```text
全球指数日K线.

Endpoint: ``api/v1/market/data/global-index/daily-kline``.
Method: ``GET``.
Documented endpoint: ``global_index_daily_kline``.

Args:
    secid: 东方财富全球指数编码，如 100.NDX、100.DJIA、100.SPX、100.HSI、100.N225 (type: string; required: Y).
    start_date: 开始日期 YYYY-MM-DD（含） (type: string; required: N).
    end_date: 结束日期 YYYY-MM-DD（含） (type: string; required: N).
    limit: 返回根数上限，最大 5000 (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-index-candlesticks"><code>index_candlesticks</code></h4>

- 接口名称：指数K线
- HTTP：`GET`
- Path：`api/v1/market/data/index-candlesticks`
- 参数：`symbol`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit`
- 来源文档：`指数K线.md`
- 原始接口：`index_candlesticks`

```text
指数K线.

Endpoint: ``api/v1/market/data/index-candlesticks``.
Method: ``GET``.
Documented endpoint: ``index_candlesticks``.

Args:
    symbol: 指数代码，如 000300.XSHG、399001.XSHE；也接受 .SH、.SZ 短后缀 (type: string; required: Y).
    interval_unit: 周期单位：Minute/Day/Week/Month/Year (type: enum; required: Y).
    adjust_kind: 复权：None（默认，不复权）/Forward（前复权）/Backward（后复权） (type: enum; required: N).
    since_ts_millis: 开始时间戳，单位毫秒；分钟 K 线与 until 的跨度 ≤3 天 (type: int(ms); required: N).
    until_ts_millis: 结束时间戳，单位毫秒 (type: int(ms); required: Y).
    limit: 返回条数上限；未传 since 和 limit 时默认最多返回 50 根 K 线 (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-index-description-all"><code>index_description_all</code></h4>

- 接口名称：指数基础信息
- HTTP：`GET`
- Path：`api/v1/market/data/index-description-all`
- 参数：`page`, `page_size`
- 来源文档：`指数基础信息.md`
- 原始接口：`index_description_all`

```text
指数基础信息.

Endpoint: ``api/v1/market/data/index-description-all``.
Method: ``GET``.
Documented endpoint: ``index_description_all``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-index-description-list"><code>index_description_list</code></h4>

- 接口名称：中证指数描述列表
- HTTP：`GET`
- Path：`api/v1/market/data/index/index_description`
- 参数：`page`, `page_size`
- 来源文档：`中证指数描述列表.md`
- 原始接口：`index_description_list_handler`

```text
中证指数描述列表.

Endpoint: ``api/v1/market/data/index/index_description``.
Method: ``GET``.
Documented endpoint: ``index_description_list_handler``.

Args:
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-index-minutes"><code>index_minutes</code></h4>

- 接口名称：指数历史分钟行情
- HTTP：`GET`
- Path：`api/v2/market/data/index_minutes`
- 参数：`symbol`, `interval_value`, `since_ts_millis`, `until_ts_millis`, `limit`
- 来源文档：`指数历史分钟行情.md`
- 原始接口：`index_minutes`

```text
指数历史分钟行情.
```

<h4 id="api-index-realtime-day-kline"><code>index_realtime_day_kline</code></h4>

- 接口名称：指数实时日K线
- HTTP：`GET`
- Path：`api/v4/market/data/index-realtime-day-kline`
- 参数：`symbols`
- 说明：`symbols` 支持 list/tuple（SDK 自动序列化为逗号分隔字符串）或已是逗号分隔/JSON 字符串的代码列表。
- 来源文档：`指数实时日K线.md`
- 原始接口：`index_realtime_day_kline`

```text
指数实时日K线.
```

<h4 id="api-index-realtime-minute-kline"><code>index_realtime_minute_kline</code></h4>

- 接口名称：指数实时分钟K线
- HTTP：`GET`
- Path：`api/v4/market/data/index-realtime-minute-kline`
- 参数：`symbols`
- 说明：`symbols` 支持 list/tuple（SDK 自动序列化为逗号分隔字符串）或已是逗号分隔/JSON 字符串的代码列表。
- 来源文档：`指数实时分钟K线.md`
- 原始接口：`index_realtime_minute_kline`

```text
指数实时分钟K线.
```

<h4 id="api-index-weight-list"><code>index_weight_list</code></h4>

- 接口名称：指数权重列表
- HTTP：`GET`
- Path：`api/v1/market/data/index/index_weight`
- 参数：`index_code`, `date`, `page`, `page_size`
- 来源文档：`指数权重列表.md`
- 原始接口：`index_weight_list_handler`

```text
指数权重列表.

Endpoint: ``api/v1/market/data/index/index_weight``.
Method: ``GET``.
Documented endpoint: ``index_weight_list_handler``.

Args:
    index_code: 指数代码，如 000300（沪深300），为空会被拒 (type: string; required: Y).
    date: 权重采集日期 YYYYMMDD（如 20260529），不传取最新期 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-index-weight-summary"><code>index_weight_summary</code></h4>

- 接口名称：指数权重汇总
- HTTP：`GET`
- Path：`api/v1/market/data/index/index_weight_summary`
- 参数：`index_code`, `page`, `page_size`
- 来源文档：`指数权重汇总.md`
- 原始接口：`index_weight_summary_handler`

```text
指数权重汇总.

Endpoint: ``api/v1/market/data/index/index_weight_summary``.
Method: ``GET``.
Documented endpoint: ``index_weight_summary_handler``.

Args:
    index_code: 指数代码，如 `000300` (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-sw-index-daily-quotes"><code>sw_index_daily_quotes</code></h4>

- 接口名称：申万指数日行情
- HTTP：`GET`
- Path：`api/v1/market/data/sw-index/daily-quotes`
- 参数：`index_code`, `trade_date`, `start_date`, `end_date`, `index_type`, `page`, `page_size`
- 来源文档：`申万指数日行情.md`
- 原始接口：`sw_index_daily_quotes`

```text
申万指数日行情.

Endpoint: ``api/v1/market/data/sw-index/daily-quotes``.
Method: ``GET``.
Documented endpoint: ``sw_index_daily_quotes``.

Args:
    index_code: 申万指数代码，如 ``801001``；也可带 ``.SI`` 后缀，如 ``801001.SI``，后缀不区分大小写 (type: string; required: N).
    trade_date: 单个交易日 ``YYYYMMDD``，用于查询当日全市场截面；与 ``start_date``/``end_date`` 互斥 (type: string; required: N).
    start_date: 起始日期 ``YYYYMMDD``，包含当天；不传 ``trade_date`` 时必填，且需与 ``end_date`` 同时提供 (type: string; required: N).
    end_date: 截止日期 ``YYYYMMDD``，包含当天；不传 ``trade_date`` 时必填，且需与 ``start_date`` 同时提供 (type: string; required: N).
    index_type: 指数分类，可取 ``一级行业`` / ``二级行业`` / ``三级行业`` / ``市场表征`` / ``风格指数`` / ``量化策略`` / ``新三板`` / ``大类风格``；空串视同未传 (type: string; required: N).
    page: Page number, starting from 1. If omitted, the server default is used unless ``limit`` or ``all_pages`` is set.
    page_size: Rows per page, default 50. The SDK validates this against the endpoint-specific maximum of 200.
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
    payloads when multi-page fetching is used with ``raw=True``。服务端
    数值字段以字符串返回，``trade_date`` 为 ``YYYY-MM-DD``。
```

<h4 id="api-sw-industry-constituent-history"><code>sw_industry_constituent_history</code></h4>

- 接口名称：申万行业成份股历史
- HTTP：`GET`
- Path：`api/v1/market/data/sw-industry/constituent-history`
- 参数：`industry_code`
- 来源文档：`申万行业成份股历史.md`
- 原始接口：`sw_industry_constituent_history`

```text
申万行业成份股历史.

Endpoint: ``api/v1/market/data/sw-industry/constituent-history``.
Method: ``GET``.
Documented endpoint: ``sw_industry_constituent_history``.

Args:
    industry_code: 行业代码，带 .SI 后缀，如 801010.SI (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-sw-industry-daily-metrics"><code>sw_industry_daily_metrics</code></h4>

- 接口名称：申万行业日度指标
- HTTP：`GET`
- Path：`api/v1/market/data/sw-industry/daily-metrics`
- 参数：`level`, `start_date`, `end_date`, `industry_code`, `page`, `page_size`
- 来源文档：`申万行业日度指标.md`
- 原始接口：`sw_industry_daily_metrics`

```text
申万行业日度指标.

Endpoint: ``api/v1/market/data/sw-industry/daily-metrics``.
Method: ``GET``.
Documented endpoint: ``sw_industry_daily_metrics``.

Args:
    level: 行业层级：1/2/3 (type: int; required: Y).
    start_date: 起始日期，YYYYMMDD (type: string; required: Y).
    end_date: 截止日期，YYYYMMDD (type: string; required: Y).
    industry_code: 行业代码，带 .SI 后缀，如 801010.SI (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-sw-industry-overview"><code>sw_industry_overview</code></h4>

- 接口名称：申万行业总览
- HTTP：`GET`
- Path：`api/v1/market/data/sw-industry/overview`
- 参数：`date`, `level`, `page`, `page_size`
- 来源文档：`申万行业总览.md`
- 原始接口：`sw_industry_overview`

```text
申万行业总览.

Endpoint: ``api/v1/market/data/sw-industry/overview``.
Method: ``GET``.
Documented endpoint: ``sw_industry_overview``.

Args:
    date: 交易日，格式 YYYYMMDD (type: string; required: Y).
    level: 行业层级：1/2/3，不传返回全部 (type: int; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

### ETF专题

<h4 id="api-etf-adjust-factor"><code>etf_adjust_factor</code></h4>

- 接口名称：ETF复权因子
- HTTP：`GET`
- Path：`api/v1/market/data/etf-adjust-factor`
- 参数：`symbol`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`ETF复权因子.md`
- 原始接口：`etf_adjust_factor`

```text
ETF复权因子.

Endpoint: ``api/v1/market/data/etf-adjust-factor``.
Method: ``GET``.
Documented endpoint: ``etf_adjust_factor``.

Args:
    symbol: ETF 代码，支持纯数字或带后缀格式；区间扫描必填 (type: string; required: N).
    trade_date: 交易日期 YYYYMMDD；空则默认当天，非交易日回退前一交易日 (type: string; required: N).
    start_date: 区间起始日期 YYYYMMDD；区间扫描必填且需配 symbol (type: string; required: N).
    end_date: 区间结束日期 YYYYMMDD；区间扫描必填且需配 symbol (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-etf-candlesticks"><code>etf_candlesticks</code></h4>

- 接口名称：ETFK线
- HTTP：`GET`
- Path：`api/v1/market/data/etf-candlesticks`
- 参数：`symbol`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit`
- 来源文档：`ETFK线.md`
- 原始接口：`etf_candlesticks`

```text
ETFK线.

Endpoint: ``api/v1/market/data/etf-candlesticks``.
Method: ``GET``.
Documented endpoint: ``etf_candlesticks``.

Args:
    symbol: ETF 代码，如 510300.XSHG、159915.XSHE；也接受 .SH、.SZ 短后缀 (type: string; required: Y).
    interval_unit: 周期单位：Minute/Day/Week/Month/Year (type: enum; required: Y).
    adjust_kind: 复权：None（默认，不复权）/Forward（前复权）/Backward（后复权） (type: enum; required: N).
    since_ts_millis: 开始时间戳，单位毫秒；分钟 K 线与 until 的跨度 ≤3 天 (type: int(ms); required: N).
    until_ts_millis: 结束时间戳，单位毫秒 (type: int(ms); required: Y).
    limit: 返回条数上限；未传 since 和 limit 时默认最多返回 50 根 K 线 (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-etf-components-all"><code>etf_components_all</code></h4>

- 接口名称：ETF成份列表
- HTTP：`GET`
- Path：`api/v2/market/data/etf-components-all`
- 参数：`symbol`
- 来源文档：`ETF成份列表.md`
- 原始接口：`etf_components_all`

```text
ETF成份列表.

Endpoint: ``api/v2/market/data/etf-components-all``.
Method: ``GET``.
Documented endpoint: ``etf_components_all``.

Args:
    symbol: ETF 标的代码；不传返回全部 ETF (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-etf-description-all"><code>etf_description_all</code></h4>

- 接口名称：ETF基础信息
- HTTP：`GET`
- Path：`api/v2/market/data/etf-description-all`
- 参数：-
- 来源文档：`ETF基础信息.md`
- 原始接口：`etf_description_all`

```text
ETF基础信息.

Endpoint: ``api/v1/market/data/etf-description-all``.
Method: ``GET``.
Documented endpoint: ``etf_description_all``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-etf-minutes"><code>etf_minutes</code></h4>

- 接口名称：ETF历史分钟行情
- HTTP：`GET`
- Path：`api/v2/market/data/etf_minutes`
- 参数：`symbol`, `interval_value`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit`
- 来源文档：`ETF历史分钟行情.md`
- 原始接口：`etf_minutes`

```text
ETF历史分钟行情.
```

<h4 id="api-etf-pcf-list"><code>etf_pcf_list</code></h4>

- 接口名称：ETF-PCF清单列表
- HTTP：`GET`
- Path：`api/v2/market/data/etf-pcf/etf-pcfs`
- 参数：`date`, `page`, `page_size`
- 来源文档：`ETF-PCF清单列表.md`
- 原始接口：`etf_pcf_list_handler`

```text
ETF-PCF清单列表.

Endpoint: ``api/v1/market/data/etf-pcf/etf-pcfs``.
Method: ``GET``.
Documented endpoint: ``etf_pcf_list_handler``.

Args:
    date: 日期 YYYYMMDD，必填 (type: int; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-etf-pre"><code>etf_pre</code></h4>

- 接口名称：ETF盘前数据
- HTTP：`GET`
- Path：`api/v2/market/data/etf-pre-data`
- 参数：`date`
- 来源文档：`ETF盘前数据.md`
- 原始接口：`get_etf_pre`

```text
ETF盘前数据.

Endpoint: ``api/v1/market/data/etf-pre-data``.
Method: ``GET``.
Documented endpoint: ``get_etf_pre``.

Args:
    date: 交易日 YYYYMMDD；不传则使用当日（CST） (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-etf-pre-single"><code>etf_pre_single</code></h4>

- 接口名称：单只ETF盘前数据
- HTTP：`GET`
- Path：`api/v2/market/data/etf-pre-single`
- 参数：`symbol`, `date`
- 来源文档：`单只ETF盘前数据.md`
- 原始接口：`get_etf_pre_single_handler`

```text
单只ETF盘前数据.

Endpoint: ``api/v1/market/data/etf-pre-single``.
Method: ``GET``.
Documented endpoint: ``get_etf_pre_single_handler``.

Args:
    symbol: ETF 标的代码，带交易所后缀，如 510300.XSHG、159915.XSHE (type: string; required: Y).
    date: 交易日 YYYYMMDD；不传则使用当日（CST） (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-etf-realtime-day-kline"><code>etf_realtime_day_kline</code></h4>

- 接口名称：ETF实时日K线
- HTTP：`GET`
- Path：`api/v4/market/data/etf-realtime-day-kline`
- 参数：`symbols`
- 说明：`symbols` 支持 list/tuple（SDK 自动序列化为逗号分隔字符串）或已是逗号分隔/JSON 字符串的代码列表。
- 来源文档：`ETF实时日K线.md`
- 原始接口：`etf_realtime_day_kline`

```text
ETF实时日K线.
```

<h4 id="api-etf-realtime-minute-kline"><code>etf_realtime_minute_kline</code></h4>

- 接口名称：ETF实时分钟K线
- HTTP：`GET`
- Path：`api/v4/market/data/etf-realtime-minute-kline`
- 参数：`symbols`
- 说明：`symbols` 支持 list/tuple（SDK 自动序列化为逗号分隔字符串）或已是逗号分隔/JSON 字符串的代码列表。
- 来源文档：`ETF实时分钟K线.md`
- 原始接口：`etf_realtime_minute_kline`

```text
ETF实时分钟K线.
```

### 公募基金

<h4 id="api-fund-asset-allocation"><code>fund_asset_allocation</code></h4>

- 接口名称：基金资产配置
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-asset-allocation`
- 参数：`fund_code`, `report_date`, `publish_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`基金资产配置.md`
- 原始接口：`get_fund_asset_allocation`

```text
基金资产配置.

Endpoint: ``api/v1/market/data/fund/fund-asset-allocation``.
Method: ``GET``.
Documented endpoint: ``get_fund_asset_allocation``.

Args:
    fund_code: 基金代码 (type: string; required: Y).
    report_date: 报告期 YYYYMMDD（与 start/end 互斥） (type: int; required: N).
    publish_date: 发布日期 YYYYMMDD (type: int; required: N).
    start_date: 报告期起始日期（需与 end_date 同传） (type: int; required: N).
    end_date: 报告期结束日期 (type: int; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-basicinfo"><code>fund_basicinfo</code></h4>

- 接口名称：基金基础信息
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-basicinfo`
- 参数：`fund_code`, `page`, `page_size`
- 来源文档：`基金基础信息.md`
- 原始接口：`get_fund_basicinfo`

```text
基金基础信息.

Endpoint: ``api/v1/market/data/fund/fund-basicinfo``.
Method: ``GET``.
Documented endpoint: ``get_fund_basicinfo``.

Args:
    fund_code: 基金代码；不传时查询全市场数据的默认分页 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-cal-return"><code>fund_cal_return</code></h4>

- 接口名称：基金收益
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-cal-return`
- 参数：`fund_code`, `cal-type`
- 来源文档：`基金收益.md`
- 原始接口：`get_fund_cal_return`

```text
基金收益.

Endpoint: ``api/v1/market/data/fund/fund-cal-return``.
Method: ``GET``.
Documented endpoint: ``get_fund_cal_return``.

Args:
    fund_code: 基金代码（6位数字） (type: string; required: Y).
    cal_type: 查询区间：1M / 3M / 6M / 1Y / 3Y / 5Y / YTD（请求字段名为 `cal-type`） (type: string; required: Y). Request key: ``cal-type``.
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-classification"><code>fund_classification</code></h4>

- 接口名称：基金分类
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-classification`
- 参数：`fund_code`, `classify_std`
- 来源文档：`基金分类.md`
- 原始接口：`get_fund_classification`

```text
基金分类.

Endpoint: ``api/v1/market/data/fund/fund-classification``.
Method: ``GET``.
Documented endpoint: ``get_fund_classification``.

Args:
    fund_code: 基金代码 (type: string; required: Y).
    classify_std: 分类标准：证监会基金分类/晨星基金分类/银河证券分类2017版，缺省全部 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``.
```

<h4 id="api-fund-company"><code>fund_company</code></h4>

- 接口名称：基金公司
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-company`
- 参数：`fund_company`, `page`, `page_size`
- 来源文档：`基金公司.md`
- 原始接口：`get_fund_company`

```text
基金公司.

Endpoint: ``api/v1/market/data/fund/fund-company``.
Method: ``GET``.
Documented endpoint: ``get_fund_company``.

Args:
    fund_company: 基金公司名称，精确匹配 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-fee"><code>fund_fee</code></h4>

- 接口名称：基金费率
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-fee`
- 参数：`fund_code`, `charge_type`, `client_type`, `page`, `page_size`
- 来源文档：`基金费率.md`
- 原始接口：`get_fund_fee`

```text
基金费率.

Endpoint: ``api/v1/market/data/fund/fund-fee``.
Method: ``GET``.
Documented endpoint: ``get_fund_fee``.

Args:
    fund_code: 基金代码 (type: string; required: Y).
    charge_type: 费率类型：日常申购费/日常赎回费/认购费/管理费/托管费/销售服务费 (type: string; required: N).
    client_type: 客户类型：一般/机构/养老金/REITs (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-holder-structure"><code>fund_holder_structure</code></h4>

- 接口名称：基金持有人结构
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-holder-structure`
- 参数：`fund_code`, `report_type`, `start_date`, `end_date`
- 来源文档：`基金持有人结构.md`
- 原始接口：`get_fund_holder_structure`

```text
基金持有人结构.

Endpoint: ``api/v1/market/data/fund/fund-holder-structure``.
Method: ``GET``.
Documented endpoint: ``get_fund_holder_structure``.

Args:
    fund_code: 基金代码 (type: string; required: Y).
    report_type: 报告类型：年度报告/中期报告/上市公告书/基金合同生效公告，缺省全部 (type: string; required: N).
    start_date: 报告期起始日期 YYYYMMDD (type: int; required: N).
    end_date: 报告期截止日期 YYYYMMDD (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``.
```

<h4 id="api-fund-index-fund"><code>fund_index_fund</code></h4>

- 接口名称：指数跟踪基金
- HTTP：`GET`
- Path：`api/v2/market/data/fund/index-fund`
- 参数：`index_code`, `scope`
- 来源文档：`指数跟踪基金.md`
- 原始接口：`get_fund_index_fund`

```text
指数跟踪基金.

Endpoint: ``api/v1/market/data/fund/index-fund``.
Method: ``GET``.
Documented endpoint: ``get_fund_index_fund``.

Args:
    index_code: 指数代码，支持裸码或带后缀 (type: string; required: Y).
    scope: `all` 全市场（默认）/ `etf` 仅场内 ETF (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``.
```

<h4 id="api-fund-list"><code>fund_list</code></h4>

- 接口名称：基金列表
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-list`
- 参数：`fund_code`, `fund_type`, `page`, `page_size`
- 来源文档：`基金列表.md`
- 原始接口：`get_fund_list`

```text
基金列表.

Endpoint: ``api/v1/market/data/fund/fund-list``.
Method: ``GET``.
Documented endpoint: ``get_fund_list``.

Args:
    fund_code: 基金代码 (type: string; required: N).
    fund_type: 基金类型，精确匹配（股票型/混合型/债券型/货币型/保本型/其他型/REITs） (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-manager"><code>fund_manager</code></h4>

- 接口名称：基金经理任职关系
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-manager`
- 参数：`fund_code`, `fund_manager`, `is_inoffice`, `page`, `page_size`
- 来源文档：`基金经理任职关系.md`
- 原始接口：`get_fund_manager`

```text
基金经理任职关系.

Endpoint: ``api/v1/market/data/fund/fund-manager``.
Method: ``GET``.
Documented endpoint: ``get_fund_manager``.

Args:
    fund_code: 基金代码（与 fund_manager 二选一） (type: string; required: N).
    fund_manager: 基金经理姓名（与 fund_code 二选一） (type: string; required: N).
    is_inoffice: 1 在任 / 0 离任 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-net-value"><code>fund_net_value</code></h4>

- 接口名称：基金净值明细
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-net-value`
- 参数：`fund_code`, `nav_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`基金净值明细.md`
- 原始接口：`get_fund_net_value`

```text
基金净值明细.

Endpoint: ``api/v1/market/data/fund/fund-net-value``.
Method: ``GET``.
Documented endpoint: ``get_fund_net_value``.

Args:
    fund_code: 基金代码 (type: string; required: Y).
    nav_date: 净值日期 YYYYMMDD（与 start/end 互斥） (type: int; required: N).
    start_date: 净值开始日期 YYYYMMDD（需与 end_date 同传） (type: int; required: N).
    end_date: 净值结束日期 YYYYMMDD (type: int; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-net-value-performance"><code>fund_net_value_performance</code></h4>

- 接口名称：基金净值收益表现
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-net-value-performance`
- 参数：`fund_code`, `stat_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`基金净值收益表现.md`
- 原始接口：`get_fund_net_value_performance`

```text
基金净值收益表现.

Endpoint: ``api/v1/market/data/fund/fund-net-value-performance``.
Method: ``GET``.
Documented endpoint: ``get_fund_net_value_performance``.

Args:
    fund_code: 基金代码 (type: string; required: Y).
    stat_date: 统计日期 YYYYMMDD（与 start/end 互斥） (type: int; required: N).
    start_date: 统计开始日期（需与 end_date 同传） (type: int; required: N).
    end_date: 统计结束日期 (type: int; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-new-found"><code>fund_new_found</code></h4>

- 接口名称：基金新发
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-new-found`
- 参数：`start_date`, `end_date`, `fund_type`, `page`, `page_size`
- 来源文档：`基金新发.md`
- 原始接口：`get_fund_new_found`

```text
基金新发.

Endpoint: ``api/v1/market/data/fund/fund-new-found``.
Method: ``GET``.
Documented endpoint: ``get_fund_new_found``.

Args:
    start_date: 成立日起始日期 YYYYMMDD（不传默认近 1 年） (type: int; required: N).
    end_date: 成立日截止日期 YYYYMMDD（不传默认今天） (type: int; required: N).
    fund_type: 基金类型过滤：混合型/债券型/股票型/货币型/其他型/保本型/REITs (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-overview"><code>fund_overview</code></h4>

- 接口名称：基金总览
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-overview`
- 参数：`page`, `page_size`
- 来源文档：`基金总览.md`
- 原始接口：`get_fund_overview`

```text
基金总览.

Endpoint: ``api/v1/market/data/fund/fund-overview``.
Method: ``GET``.
Documented endpoint: ``get_fund_overview``.

Args:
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-portfolio"><code>fund_portfolio</code></h4>

- 接口名称：基金持仓明细
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-portfolio`
- 参数：`fund_code`, `report_date`, `publish_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`基金持仓明细.md`
- 原始接口：`get_fund_portfolio`

```text
基金持仓明细.

Endpoint: ``api/v1/market/data/fund/fund-portfolio``.
Method: ``GET``.
Documented endpoint: ``get_fund_portfolio``.

Args:
    fund_code: 基金代码 (type: string; required: Y).
    report_date: 报告期 YYYYMMDD（与 start/end 互斥） (type: int; required: N).
    publish_date: 发布日期 YYYYMMDD (type: int; required: N).
    start_date: 报告期起始日期（需与 end_date 同传） (type: int; required: N).
    end_date: 报告期结束日期 (type: int; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-risk-level"><code>fund_risk_level</code></h4>

- 接口名称：基金风险等级
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-risk-level`
- 参数：`fund_code`, `history`
- 来源文档：`基金风险等级.md`
- 原始接口：`get_fund_risk_level`

```text
基金风险等级.

Endpoint: ``api/v1/market/data/fund/fund-risk-level``.
Method: ``GET``.
Documented endpoint: ``get_fund_risk_level``.

Args:
    fund_code: 基金代码 (type: string; required: Y).
    history: true 返回全部变更历史，缺省/false 仅当前有效 (type: bool; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``.
```

<h4 id="api-fund-share"><code>fund_share</code></h4>

- 接口名称：基金份额
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-share`
- 参数：`fund_code`, `stati_perd`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`基金份额.md`
- 原始接口：`get_fund_share`

```text
基金份额.

Endpoint: ``api/v1/market/data/fund/fund-share``.
Method: ``GET``.
Documented endpoint: ``get_fund_share``.

Args:
    fund_code: 基金代码 (type: string; required: Y).
    stati_perd: 统计周期：日/季度/年度/截止时点/半年/全部，默认日 (type: string; required: N).
    start_date: 开始日期 YYYYMMDD（按 trade_date 过滤） (type: int; required: N).
    end_date: 结束日期 YYYYMMDD (type: int; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fund-support-symbols"><code>fund_support_symbols</code></h4>

- 接口名称：基金支持标的
- HTTP：`GET`
- Path：`api/v1/market/data/fund/fund-support-symbols`
- 参数：`page`, `page_size`
- 来源文档：`基金支持标的.md`
- 原始接口：`get_fund_support_symbols`

```text
基金支持标的.

Endpoint: ``api/v1/market/data/fund/fund-support-symbols``.
Method: ``GET``.
Documented endpoint: ``get_fund_support_symbols``.

Args:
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
    payloads when multi-page fetching is used with ``raw=True``.
```

### 期货数据

<h4 id="api-china-futures-base-data"><code>china_futures_base_data</code></h4>

- 接口名称：中国期货基础数据
- HTTP：`GET`
- Path：`api/v1/market/data/futures/futures-base-data`
- 参数：`trade_date`, `symbol`
- 来源文档：`中国期货基础数据.md`
- 原始接口：`get_china_futures_base_data_handler`

```text
中国期货基础数据.

Endpoint: ``api/v1/market/data/futures/futures-base-data``.
Method: ``GET``.
Documented endpoint: ``get_china_futures_base_data_handler``.

Args:
    trade_date: 交易日 YYYYMMDD；不传则使用前一交易日（CST） (type: int; required: N).
    symbol: 不带交易所后缀的合约代码，如 ``CU2609``；请求不区分大小写；CZCE 真实合约必须使用四位年份代码（如 ``AP2612``）；不传或空表示该日全部 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-china-futures-lists"><code>china_futures_lists</code></h4>

- 接口名称：中国期货列表
- HTTP：`GET`
- Path：`api/v1/market/data/futures/futures-lists`
- 参数：`trade_date`
- 来源文档：`中国期货列表.md`
- 原始接口：`get_china_futures_lists_handler`

```text
中国期货列表.

Endpoint: ``api/v1/market/data/futures/futures-lists``.
Method: ``GET``.
Documented endpoint: ``get_china_futures_lists_handler``.

Args:
    trade_date: 交易日 YYYYMMDD；不传则使用前一交易日（CST） (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-eastmoney-futures-position"><code>eastmoney_futures_position</code></h4>

- 接口名称：东方财富期货持仓
- HTTP：`GET`
- Path：`api/v1/market/data/eastmoney-futures-position`
- 参数：`exchange`, `variety_code`, `contract_code`, `trade_date`, `start_date`, `end_date`, `member_name_abbr`, `page`, `page_size`
- 来源文档：`东方财富期货持仓.md`
- 原始接口：`get_eastmoney_futures_position`

```text
东方财富期货持仓.

Endpoint: ``api/v1/market/data/eastmoney-futures-position``.
Method: ``GET``.
Documented endpoint: ``get_eastmoney_futures_position``.

Args:
    exchange: 交易所代码：shfe / dce / czce / cffex / ine / gfe (type: string; required: N).
    variety_code: 品种代码，如 cu / au / al / IF (type: string; required: N).
    contract_code: 合约代码，如 CU2607 / AU2608 (type: string; required: N).
    trade_date: 交易日 YYYYMMDD；与 start_date/end_date 互斥 (type: string; required: N).
    start_date: 区间起始日 YYYYMMDD；需与 end_date 同时提供 (type: string; required: N).
    end_date: 区间结束日 YYYYMMDD；需与 start_date 同时提供 (type: string; required: N).
    member_name_abbr: 会员简称 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-ft-limit"><code>ft_limit</code></h4>

- 接口名称：期货合约涨跌停价
- HTTP：`GET`
- Path：`api/v1/market/data/futures/ft-limit`
- 参数：`ts_code`, `trade_date`, `start_date`, `end_date`, `cont`, `exchange`, `page`, `page_size`
- 来源文档：`期货合约涨跌停价.md`
- 原始接口：`ft_limit`

```text
期货合约涨跌停价.

Endpoint: ``api/v1/market/data/futures/ft-limit``.
Method: ``GET``.
Documented endpoint: ``ft_limit``.

Args:
    ts_code: 不带交易所后缀的合约代码，如 ``A2609``、``CU2608``；请求不区分大小写并兼容 Tushare 短后缀，响应统一返回完整交易所后缀 (type: string; required: N).
    trade_date: 单个交易日，格式 `YYYYMMDD`；不能与日期区间同时使用。`trade_date` 与 `start_date`+`end_date` 至少提供一组。 (type: integer; required: N).
    start_date: 开始交易日，格式 `YYYYMMDD`；须与 `end_date` 同时提供。 (type: integer; required: N).
    end_date: 结束交易日，格式 `YYYYMMDD`；须与 `start_date` 同时提供。 (type: integer; required: N).
    cont: 品种代码，例如 `CU`、`A`。 (type: string; required: N).
    exchange: 交易所代码：`SHFE`、`INE`、`CZCE`、`CFFEX`、`DCE`、`GFEX`。 (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fut-settle"><code>fut_settle</code></h4>

- 接口名称：期货每日结算参数
- HTTP：`GET`
- Path：`api/v1/market/data/futures/fut-settle`
- 参数：`ts_code`, `trade_date`, `start_date`, `end_date`, `exchange`, `page`, `page_size`
- 来源文档：`期货每日结算参数.md`
- 原始接口：`fut_settle`

```text
期货每日结算参数.

Endpoint: ``api/v1/market/data/futures/fut-settle``.
Method: ``GET``.
Documented endpoint: ``fut_settle``.

Args:
    ts_code: 不带交易所后缀的合约代码，如 ``A2609``；请求不区分大小写，CZCE 真实合约必须使用四位年份代码（如 ``AP2612``） (type: string; required: N).
    trade_date: 单个交易日，格式 `YYYYMMDD`；不能与日期区间同时使用。 (type: integer; required: N).
    start_date: 开始交易日，格式 `YYYYMMDD`；必须与 `end_date` 同时传入，且日期区间跨度不超过 31 天。 (type: integer; required: N).
    end_date: 结束交易日，格式 `YYYYMMDD`；必须与 `start_date` 同时传入。 (type: integer; required: N).
    exchange: 交易所代码：`SHFE`、`INE`、`CZCE`、`CFFEX`、`DCE`、`GFEX`。 (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fut-weekly-detail"><code>fut_weekly_detail</code></h4>

- 接口名称：期货主要品种交易周报
- HTTP：`GET`
- Path：`api/v1/market/data/futures/fut-weekly-detail`
- 参数：`week`, `prd`, `start_week`, `end_week`, `exchange`, `page`, `page_size`
- 来源文档：`期货主要品种交易周报.md`
- 原始接口：`fut_weekly_detail`

```text
期货主要品种交易周报.

Endpoint: ``api/v1/market/data/futures/fut-weekly-detail``.
Method: ``GET``.
Documented endpoint: ``fut_weekly_detail``.

Args:
    week: 单个统计周期，格式 `YYYYWW`，例如 `202601`。 (type: string; required: N).
    prd: 期货品种代码；支持逗号分隔，例如 `CU,AL`。 (type: string; required: N).
    start_week: 开始统计周期，格式 `YYYYWW`。 (type: string; required: N).
    end_week: 结束统计周期，格式 `YYYYWW`。 (type: string; required: N).
    exchange: 交易所代码：`SHFE`、`INE`、`CZCE`、`CFFEX`、`DCE`、`GFEX`。 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-fut-wsr"><code>fut_wsr</code></h4>

- 接口名称：期货仓单日报
- HTTP：`GET`
- Path：`api/v1/market/data/futures/fut-wsr`
- 参数：`trade_date`, `start_date`, `end_date`, `symbol`, `exchange`, `page`, `page_size`
- 来源文档：`期货仓单日报.md`
- 原始接口：`fut_wsr`

```text
期货仓单日报.

Endpoint: ``api/v1/market/data/futures/fut-wsr``.
Method: ``GET``.
Documented endpoint: ``fut_wsr``.

Args:
    trade_date: 单个交易日，格式 `YYYYMMDD`；不能与日期区间同时使用。 (type: integer; required: N).
    start_date: 开始交易日，格式 `YYYYMMDD`。 (type: integer; required: N).
    end_date: 结束交易日，格式 `YYYYMMDD`。 (type: integer; required: N).
    symbol: 品种代码，例如 `CU`、`A`、`SR`。 (type: string; required: N).
    exchange: 交易所代码：`SHFE`、`INE`、`CZCE`、`DCE`、`GFEX`。 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-futures-daily-kline"><code>futures_daily_kline</code></h4>

- 接口名称：期货官方日K与9999主连
- HTTP：`GET`
- Path：`api/v1/market/data/futures/daily-kline`
- 参数：`symbol`, `trade_date`, `start_date`, `end_date`, `rule_version`, `page`, `page_size`
- 来源文档：`期货官方日K与9999主连.md`
- 原始接口：`futures_daily_kline`

```text
期货官方日K与9999主连.

Endpoint: ``api/v1/market/data/futures/daily-kline``.
Method: ``GET``.
Documented endpoint: ``futures_daily_kline``.

Args:
    symbol: 期货合约或 9999 主连代码，交易所后缀可带可不带，如 ``A2405``、``A2405.DCE``、``A9999``、``A9999.DCE``；不带后缀时由服务端推断交易所。CZCE 真实合约必须使用四位年份代码（如 ``AP2612.CZCE``），三位代码返回成功空结果 (type: string; required: Y).
    trade_date: 单个交易日 ``YYYYMMDD``；与 ``start_date``、``end_date`` 二选一 (type: string; required: N).
    start_date: 范围查询起始交易日 ``YYYYMMDD``；必须与 ``end_date`` 成对传入，不能与 ``trade_date`` 同时传入 (type: string; required: N).
    end_date: 范围查询结束交易日 ``YYYYMMDD``；必须与 ``start_date`` 成对传入，且不能早于 ``start_date`` (type: string; required: N).
    rule_version: 9999 主连映射规则版本，默认 ``v1``；查询真实合约时无需传入 (type: string; required: N).
    page: Page number, starting from 1. If omitted, the server default is used unless ``limit`` or ``all_pages`` is set.
    page_size: Rows per page, default 50. The SDK validates this against the endpoint-specific maximum of 500.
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-futures-dominant-mapping"><code>futures_dominant_mapping</code></h4>

- 接口名称：期货主力合约映射
- HTTP：`GET`
- Path：`api/v1/market/data/futures/dominant-mapping`
- 参数：`trade_date`, `rule_version`
- 来源文档：`期货主力合约映射.md`
- 原始接口：`futures_dominant_mapping`

```text
期货主力合约映射.

Endpoint: ``api/v1/market/data/futures/dominant-mapping``.
Method: ``GET``.
Documented endpoint: ``futures_dominant_mapping``.

Args:
    trade_date: 主力映射生效交易日，格式 ``YYYYMMDD``，例如 ``20261123`` (type: string; required: Y).
    rule_version: 主力规则版本，支持 ``v1``、``v2``、``v3``、``v4``，区分大小写；省略或传空值时默认 ``v1``，传入不支持的版本返回空数组 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``。服务端返回
    ``data`` 数组（``trade_date`` / ``exchange`` / ``variety`` /
    ``dominant_symbol`` / ``rule_version``），不分页。
```

<h4 id="api-futures-kline"><code>futures_kline</code></h4>

- 接口名称：期货合约历史K线
- HTTP：`GET`
- Path：`api/v1/market/data/futures/kline`
- 参数：`symbol`, `interval`, `start`, `end`, `limit`
- 来源文档：`期货合约历史K线.md`
- 原始接口：`futures_kline`

```text
期货合约历史K线.

Endpoint: ``api/v1/market/data/futures/kline``.
Method: ``GET``.
Documented endpoint: ``futures_kline``.

Args:
    symbol: 期货合约代码 (type: string; required: Y).
    interval: K线周期，默认 ``daily`` (type: string; required: N).
    start: 起始时间戳，单位毫秒 (type: integer; required: N).
    end: 结束时间戳，单位毫秒，不能单独传 (type: integer; required: N).
    limit: 返回条数上限，0 按 1 处理 (type: integer; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-futures-kline-batch"><code>futures_kline_batch</code></h4>

- 接口名称：批量期货合约历史K线
- HTTP：`GET`
- Path：`api/v2/market/data/futures/kline/batch`
- 参数：`symbols`, `interval`, `start`, `end`, `limit`
- 来源文档：`批量期货合约历史K线.md`
- 原始接口：`futures_kline_batch`

```text
批量期货合约历史K线.

Endpoint: ``api/v2/market/data/futures/kline/batch``.
Method: ``GET``.
Documented endpoint: ``futures_kline_batch``.

Args:
    symbols: 1～20 个不带交易所后缀的期货合约代码；使用逗号分隔，兼容重复参数；CZCE 真实合约必须使用四位年份代码 (type: string; required: Y).
    interval: K 线周期，默认 ``daily`` (type: string; required: N).
    start: 起始时间戳，单位毫秒 (type: integer; required: N).
    end: 结束时间戳，单位毫秒，不能单独传 (type: integer; required: N).
    limit: 每个合约返回条数上限，默认 500 (type: integer; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-futures-minutes"><code>futures_minutes</code></h4>

- 接口名称：期货历史分钟K线
- HTTP：`GET`
- Path：`api/v2/market/data/futures_minutes`
- 参数：`symbol`, `symbols`, `interval`, `start`, `end`, `limit`
- 来源文档：`期货历史分钟K线.md`
- 原始接口：`futures_minutes`

```text
期货历史分钟K线.

Endpoint: ``api/v2/market/data/futures_minutes``.
Method: ``GET``.
Documented endpoint: ``futures_minutes``.

Args:
    symbol: 单个期货合约代码，不带交易所后缀，如 ``A2611``；请求不区分大小写，CZCE 真实合约必须使用四位年份代码；与 ``symbols`` 二选一 (type: string; required: N).
    symbols: 1～20 个不带交易所后缀的期货合约代码；使用逗号分隔，兼容重复参数；CZCE 真实合约必须使用四位年份代码；与 ``symbol`` 二选一 (type: string; required: N).
    interval: 分钟周期，默认 ``1min`` (type: string; required: N).
    start: 起始时间戳，单位毫秒；必填 (type: integer; required: Y).
    end: 结束时间戳，单位毫秒；必填，不能单独传 (type: integer; required: Y).
    limit: 返回条数上限，范围 1～10000，批量时按每个合约分别限制 (type: integer; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-futures-minutes-single"><code>futures_minutes_single</code></h4>

- 接口名称：期货历史分钟K线单合约
- HTTP：`GET`
- Path：`api/v2/market/data/futures_minutes/single`
- 参数：`symbol`, `interval`, `start`, `end`, `limit`
- 来源文档：`期货历史分钟K线单合约.md`
- 原始接口：`futures_minutes_single`

```text
期货历史分钟K线单合约.

Endpoint: ``api/v2/market/data/futures_minutes/single``.
Method: ``GET``.
Documented endpoint: ``futures_minutes_single``.

Args:
    symbol: 单个期货合约代码，使用不带交易所后缀的裸代码，如 ``A2611``，不区分大小写；只接受 ``symbol``，传 ``symbols`` 会返回 HTTP 400 (type: string; required: Y).
    interval: 分钟周期，默认 ``1min``；可选 ``1min`` / ``5min`` / ``15min`` / ``30min`` / ``60min`` (type: string; required: N).
    start: 起始时间戳，单位毫秒，闭区间，按北京时间解释；必须与 ``end`` 同时传入 (type: integer; required: Y).
    end: 结束时间戳，单位毫秒，闭区间；与 ``start`` 的时间跨度不得超过 3 个自然日（含首尾） (type: integer; required: Y).
    limit: 返回的最新 K 线条数，默认 500，范围 1～10000 (type: integer; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``。``data.total``
    为查询范围内聚合后的总记录数，不受 ``limit`` 截断。
```

<h4 id="api-futures-minutes-realtime"><code>futures_minutes_realtime</code></h4>

- 接口名称：期货实时分钟K线
- HTTP：`GET`
- Path：`api/v4/market/data/futures_minutes/realtime`
- 参数：`symbols`
- 来源文档：`期货实时分钟K线.md`
- 原始接口：`futures_minutes_realtime`

```text
期货实时分钟K线.

Endpoint: ``api/v4/market/data/futures_minutes/realtime``.
Method: ``GET``.
Documented endpoint: ``futures_minutes_realtime``.

Args:
    symbols: 逗号分隔的不带交易所后缀的期货合约代码列表，1～20 个；CZCE 真实合约必须使用四位年份代码 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-futures-nanhua-index-kline"><code>futures_nanhua_index_kline</code></h4>

- 接口名称：南华期货指数日K线
- HTTP：`GET`
- Path：`api/v1/market/data/futures/nanhua-index-kline`
- 参数：`code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`南华期货指数日K线.md`
- 原始接口：`futures_nanhua_index_kline`

```text
南华期货指数日K线.

Endpoint: ``api/v1/market/data/futures/nanhua-index-kline``.
Method: ``GET``.
Documented endpoint: ``futures_nanhua_index_kline``.

Args:
    code: 指数代码，如 AD_NH、AG_NH；与 trade_date 至少传一个 (type: string; required: N).
    trade_date: 交易日期（YYYYMMDD）；传入时为单日截面模式，忽略 start_date/end_date (type: string; required: N).
    start_date: 起始日期（YYYYMMDD），区间模式下界 (type: string; required: N).
    end_date: 结束日期（YYYYMMDD），区间模式上界；不得早于 start_date (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-futures-realtime-day-kline"><code>futures_realtime_day_kline</code></h4>

- 接口名称：期货实时日K线
- HTTP：`GET`
- Path：`api/v4/market/data/futures-realtime-day-kline`
- 参数：`symbols`
- 来源文档：`期货实时日K线.md`
- 原始接口：`futures_realtime_day_kline`

```text
期货实时日K线.

Endpoint: ``api/v4/market/data/futures-realtime-day-kline``.
Method: ``GET``.
Documented endpoint: ``futures_realtime_day_kline``.

Args:
    symbols: 1～20 个不带交易所后缀的期货合约代码；使用逗号分隔，兼容重复参数；CZCE 真实合约必须使用四位年份代码 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-index-fut-depth"><code>index_fut_depth</code></h4>

- 接口名称：股指期货与指数深度行情
- HTTP：`GET`
- Path：`api/v1/market/data/index-fut/depth`
- 参数：`trade_date`, `start_date`, `end_date`, `code_prefix`
- 来源文档：`股指期货与指数深度行情.md`
- 原始接口：`index_fut_depth`

```text
股指期货与指数深度行情.

Endpoint: ``api/v1/market/data/index-fut/depth``.
Method: ``GET``.
Documented endpoint: ``index_fut_depth``.

Args:
    trade_date: 单日查询日期 YYYYMMDD；不传日期参数时查询最新交易日，与 start_date、end_date 互斥 (type: string; required: N).
    start_date: 历史区间起始交易日 YYYYMMDD；必须与 end_date 同时传入 (type: string; required: N).
    end_date: 历史区间结束交易日 YYYYMMDD；必须与 start_date 同时传入，区间不能超过 3 年 (type: string; required: N).
    code_prefix: 品种筛选，支持 ``IF`` / ``IC`` / ``IM`` / ``IH``，不区分大小写；不传返回全部品种 (type: string; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``。服务端返回
    ``data`` 对象（``count`` / ``futures`` / ``index`` / ``instrument_map``），
    SDK 直接返回该对象（``as_dataframe=True`` 时为单行 DataFrame，
    嵌套数组保留原样）。
```

<h4 id="api-major-contract"><code>major_contract</code></h4>

- 接口名称：重大合同
- HTTP：`GET`
- Path：`api/v1/market/data/corporate/contract`
- 参数：`start_date`, `end_date`
- 来源文档：`重大合同.md`
- 原始接口：`major_contract`

```text
重大合同.

Endpoint: ``api/v1/market/data/corporate/contract``.
Method: ``GET``.
Documented endpoint: ``major_contract``.

Args:
    start_date: 起始日期（YYYYMMDD），区间跨度 ≤ 3 天 (type: string; required: Y).
    end_date: 结束日期（YYYYMMDD），区间跨度 ≤ 3 天 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-major-contract-by-symbol"><code>major_contract_by_symbol</code></h4>

- 接口名称：重大合同按标的
- HTTP：`GET`
- Path：`api/v1/market/data/corporate/contract/by-symbol`
- 参数：`symbol`, `page`, `page_size`
- 来源文档：`重大合同按标的.md`
- 原始接口：`major_contract_by_symbol`

```text
重大合同按标的.

Endpoint: ``api/v1/market/data/corporate/contract/by-symbol``.
Method: ``GET``.
Documented endpoint: ``major_contract_by_symbol``.

Args:
    symbol: 证券代码（标的） (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-major-contract-summary"><code>major_contract_summary</code></h4>

- 接口名称：重大合同汇总
- HTTP：`GET`
- Path：`api/v1/market/data/corporate/contract/summary`
- 参数：`page`, `page_size`
- 来源文档：`重大合同汇总.md`
- 原始接口：`major_contract_summary`

```text
重大合同汇总.

Endpoint: ``api/v1/market/data/corporate/contract/summary``.
Method: ``GET``.
Documented endpoint: ``major_contract_summary``.

Args:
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
    payloads when multi-page fetching is used with ``raw=True``.
```

### 债券专题

<h4 id="api-convertible-bond-candlesticks"><code>convertible_bond_candlesticks</code></h4>

- 接口名称：可转债历史K线
- HTTP：`GET`
- Path：`api/v1/market/data/convertible-bond-candlesticks`
- 参数：`symbol`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit`
- 来源文档：`可转债历史K线.md`
- 原始接口：`convertible_bond_candlesticks`

```text
可转债历史K线.

Endpoint: ``api/v1/market/data/convertible-bond-candlesticks``.
Method: ``GET``.
Documented endpoint: ``convertible_bond_candlesticks``.

Args:
    symbol: 单只可转债代码，如 113042.SH；也接受 .XSHG、.XSHE 后缀 (type: string; required: Y).
    interval_unit: 周期单位：Day/Week/Month/Year，大小写不敏感 (type: enum; required: Y).
    adjust_kind: 复权：None（默认，不复权）/Forward（前复权）/Backward（后复权） (type: enum; required: N).
    since_ts_millis: 起始时间戳，单位毫秒；不得晚于 until，且与 until 相差不超过 12 个自然月 (type: int(ms); required: Y).
    until_ts_millis: 结束时间戳，单位毫秒 (type: int(ms); required: Y).
    limit: 保留最新 K 线条数上限；省略返回窗口内全部记录 (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-convertible-bond-candlesticks-batch"><code>convertible_bond_candlesticks_batch</code></h4>

- 接口名称：批量可转债历史K线
- HTTP：`GET`
- Path：`api/v2/market/data/convertible-bond-candlesticks/batch`
- 参数：`symbols`, `interval_unit`, `adjust_kind`, `since_ts_millis`, `until_ts_millis`, `limit`
- 来源文档：`批量可转债历史K线.md`
- 原始接口：`convertible_bond_candlesticks_batch`

```text
批量可转债历史K线.

Endpoint: ``api/v2/market/data/convertible-bond-candlesticks/batch``.
Method: ``GET``.
Documented endpoint: ``convertible_bond_candlesticks_batch``.

Args:
    symbols: 1～20 个可转债代码；使用逗号分隔，兼容重复参数和 JSON 字符串数组 (type: string; required: Y).
    interval_unit: 周期单位：Day/Week/Month/Year，大小写不敏感 (type: enum; required: Y).
    adjust_kind: 复权：None（默认，不复权）/Forward（前复权）/Backward（后复权） (type: enum; required: N).
    since_ts_millis: 起始时间戳，单位毫秒；不得晚于 until，且与 until 相差不超过 12 个自然月 (type: int(ms); required: Y).
    until_ts_millis: 结束时间戳，单位毫秒 (type: int(ms); required: Y).
    limit: 每个标的最新 K 线条数上限；省略返回窗口内全部记录 (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-convertible-bond-minute-candlesticks"><code>convertible_bond_minute_candlesticks</code></h4>

- 接口名称：可转债历史分钟K线
- HTTP：`GET`
- Path：`api/v2/market/data/convertible-bond-minute-candlesticks`
- 参数：`symbol`, `symbols`, `interval_value`, `since_ts_millis`, `until_ts_millis`, `limit`
- 来源文档：`可转债历史分钟K线.md`
- 原始接口：`convertible_bond_minute_candlesticks`

```text
可转债历史分钟K线.

Endpoint: ``api/v2/market/data/convertible-bond-minute-candlesticks``.
Method: ``GET``.
Documented endpoint: ``convertible_bond_minute_candlesticks``.

Args:
    symbol: 单只可转债代码（与 symbols 二选一，不能同时传） (type: string; required: N).
    symbols: 1～20 个可转债代码；使用逗号分隔，兼容重复参数和 JSON 字符串数组（与 symbol 二选一） (type: string; required: N).
    interval_value: 分钟周期：仅支持 1、5、15，默认 1 (type: enum; required: N).
    since_ts_millis: 起始时间戳，单位毫秒；单只、批量都必须提供 (type: int(ms); required: Y).
    until_ts_millis: 结束时间戳，单位毫秒；不得早于 since，且单次跨度不超过 30 个北京时间自然日（包含起止日期，非交易日也计入） (type: int(ms); required: Y).
    limit: 每只标的聚合后最多返回条数，范围 1～1000；省略返回窗口内全部记录 (type: int; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-convertible-bond-realtime-day-kline"><code>convertible_bond_realtime_day_kline</code></h4>

- 接口名称：可转债实时日K线
- HTTP：`GET`
- Path：`api/v4/market/data/convertible-bond-realtime-day-kline`
- 参数：`symbols`
- 来源文档：`可转债实时日K线.md`
- 原始接口：`convertible_bond_realtime_day_kline`

```text
可转债实时日K线.

Endpoint: ``api/v4/market/data/convertible-bond-realtime-day-kline``.
Method: ``GET``.
Documented endpoint: ``convertible_bond_realtime_day_kline``.

Args:
    symbols: 1～20 个可转债代码的逗号分隔列表，如 ``113042.SH,123107.SZ``；也兼容 JSON 字符串数组格式；支持带交易所后缀和可推断市场的六码裸代码 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-convertible-bond-realtime-minute-kline"><code>convertible_bond_realtime_minute_kline</code></h4>

- 接口名称：可转债实时分钟K线
- HTTP：`GET`
- Path：`api/v4/market/data/convertible-bond-realtime-minute-kline`
- 参数：`symbols`
- 来源文档：`可转债实时分钟K线.md`
- 原始接口：`convertible_bond_realtime_minute_kline`

```text
可转债实时分钟K线.

Endpoint: ``api/v4/market/data/convertible-bond-realtime-minute-kline``.
Method: ``GET``.
Documented endpoint: ``convertible_bond_realtime_minute_kline``.

Args:
    symbols: 1～20 个可转债代码的逗号分隔列表，如 ``113042.SH,123107.SZ``；也兼容 JSON 字符串数组格式；支持带交易所后缀和可推断市场的六码裸代码 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-szse-convertible-bond-directed-trades"><code>szse_convertible_bond_directed_trades</code></h4>

- 接口名称：深交所可转债定向成交
- HTTP：`GET`
- Path：`api/v1/market/data/convertible-bond/szse/directed-trades`
- 参数：`security_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`深交所可转债定向成交.md`
- 原始接口：`szse_convertible_bond_directed_trades`

```text
深交所可转债定向成交.

Endpoint: ``api/v1/market/data/convertible-bond/szse/directed-trades``.
Method: ``GET``.
Documented endpoint: ``szse_convertible_bond_directed_trades``.

Args:
    security_code: 六位可转债证券代码，例如 `123001`。 (type: string; required: N).
    trade_date: 单个交易日，格式 `YYYYMMDD`；不能与 `start_date`、`end_date` 同时使用。 (type: integer; required: N).
    start_date: 查询开始日期，格式 `YYYYMMDD`。 (type: integer; required: N).
    end_date: 查询结束日期，格式 `YYYYMMDD`。 (type: integer; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-szse-convertible-bond-matching-trades"><code>szse_convertible_bond_matching_trades</code></h4>

- 接口名称：深交所可转债匹配成交
- HTTP：`GET`
- Path：`api/v1/market/data/convertible-bond/szse/matching-trades`
- 参数：`security_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`深交所可转债匹配成交.md`
- 原始接口：`szse_convertible_bond_matching_trades`

```text
深交所可转债匹配成交.

Endpoint: ``api/v1/market/data/convertible-bond/szse/matching-trades``.
Method: ``GET``.
Documented endpoint: ``szse_convertible_bond_matching_trades``.

Args:
    security_code: 六位可转债证券代码，例如 `123001`。 (type: string; required: N).
    trade_date: 单个交易日，格式 `YYYYMMDD`；不能与 `start_date`、`end_date` 同时使用。 (type: integer; required: N).
    start_date: 查询开始日期，格式 `YYYYMMDD`。 (type: integer; required: N).
    end_date: 查询结束日期，格式 `YYYYMMDD`。 (type: integer; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-szse-convertible-bond-negotiated-trades"><code>szse_convertible_bond_negotiated_trades</code></h4>

- 接口名称：深交所可转债协议成交
- HTTP：`GET`
- Path：`api/v1/market/data/convertible-bond/szse/negotiated-trades`
- 参数：`security_code`, `trade_date`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`深交所可转债协议成交.md`
- 原始接口：`szse_convertible_bond_negotiated_trades`

```text
深交所可转债协议成交.

Endpoint: ``api/v1/market/data/convertible-bond/szse/negotiated-trades``.
Method: ``GET``.
Documented endpoint: ``szse_convertible_bond_negotiated_trades``.

Args:
    security_code: 六位可转债证券代码，例如 `123001`。 (type: string; required: N).
    trade_date: 单个交易日，格式 `YYYYMMDD`；不能与 `start_date`、`end_date` 同时使用。 (type: integer; required: N).
    start_date: 查询开始日期，格式 `YYYYMMDD`。 (type: integer; required: N).
    end_date: 查询结束日期，格式 `YYYYMMDD`。 (type: integer; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

### 宏观经济

<h4 id="api-baidu-financial-calendar"><code>baidu_financial_calendar</code></h4>

- 接口名称：百度财经日历
- HTTP：`GET`
- Path：`api/v1/market/data/finance/financial-calendar/baidu`
- 参数：`start_date`, `end_date`, `category`, `page`, `page_size`
- 来源文档：`百度财经日历.md`
- 原始接口：`baidu_financial_calendar`

```text
百度财经日历.

Endpoint: ``api/v1/market/data/finance/financial-calendar/baidu``.
Method: ``GET``.
Documented endpoint: ``baidu_financial_calendar``.

Args:
    start_date: 起始日期 (type: string; required: Y).
    end_date: 结束日期（与 start_date 间隔 ≤ 3 天） (type: string; required: Y).
    category: 筛选大类：`economic` / `ipo` / `report_time` / `trade_reminder`；不传返回全部 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-chinabond-yield-daily"><code>chinabond_yield_daily</code></h4>

- 接口名称：中债收益率曲线日度
- HTTP：`GET`
- Path：`api/v1/market/data/chinabond-yield-daily`
- 参数：`start_date`, `end_date`, `curve_name`, `page`, `page_size`
- 来源文档：`中债收益率曲线日度.md`
- 原始接口：`chinabond_yield_daily`

```text
中债收益率曲线日度.

Endpoint: ``api/v1/market/data/chinabond-yield-daily``.
Method: ``GET``.
Documented endpoint: ``chinabond_yield_daily``.

Args:
    start_date: 开始日期，格式 YYYYMMDD (type: string; required: Y).
    end_date: 结束日期，格式 YYYYMMDD，不能早于 start_date (type: string; required: Y).
    curve_name: 收益率曲线名称，精确匹配，不能是空白字符串 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-credit-monthly"><code>consumer_credit_monthly</code></h4>

- 接口名称：社融信贷
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-credit-loans`
- 参数：`page`, `page_size`
- 来源文档：`社融信贷.md`
- 原始接口：`consumer_credit_monthly`

```text
社融信贷.

Endpoint: ``api/v1/market/data/economic/china-credit-loans``.
Method: ``GET``.
Documented endpoint: ``consumer_credit_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-customs-trade-monthly"><code>consumer_customs_trade_monthly</code></h4>

- 接口名称：进出口
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-customs-trade`
- 参数：-
- 来源文档：`进出口.md`
- 原始接口：`consumer_customs_trade_monthly`

```text
进出口.

Endpoint: ``api/v1/market/data/economic/china-customs-trade``.
Method: ``GET``.
Documented endpoint: ``consumer_customs_trade_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-fiscal-revenue-monthly"><code>consumer_fiscal_revenue_monthly</code></h4>

- 接口名称：财政收入
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-fiscal-revenue`
- 参数：-
- 来源文档：`财政收入.md`
- 原始接口：`consumer_fiscal_revenue_monthly`

```text
财政收入.

Endpoint: ``api/v1/market/data/economic/china-fiscal-revenue``.
Method: ``GET``.
Documented endpoint: ``consumer_fiscal_revenue_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-fixed-asset-monthly"><code>consumer_fixed_asset_monthly</code></h4>

- 接口名称：固定资产投资
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-fixed-asset-investment`
- 参数：-
- 来源文档：`固定资产投资.md`
- 原始接口：`consumer_fixed_asset_monthly`

```text
固定资产投资.

Endpoint: ``api/v1/market/data/economic/china-fixed-asset-investment``.
Method: ``GET``.
Documented endpoint: ``consumer_fixed_asset_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-gdp-quarterly"><code>consumer_gdp_quarterly</code></h4>

- 接口名称：GDP
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-gdp`
- 参数：-
- 来源文档：`GDP.md`
- 原始接口：`consumer_gdp_quarterly`

```text
GDP.

Endpoint: ``api/v1/market/data/economic/china-gdp``.
Method: ``GET``.
Documented endpoint: ``consumer_gdp_quarterly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-industrial-added-value-monthly"><code>consumer_industrial_added_value_monthly</code></h4>

- 接口名称：工业增加值
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-industrial-added-value`
- 参数：-
- 来源文档：`工业增加值.md`
- 原始接口：`consumer_industrial_added_value_monthly`

```text
工业增加值.

Endpoint: ``api/v1/market/data/economic/china-industrial-added-value``.
Method: ``GET``.
Documented endpoint: ``consumer_industrial_added_value_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-money-supply-monthly"><code>consumer_money_supply_monthly</code></h4>

- 接口名称：货币供应
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-money-supply`
- 参数：`page`, `page_size`
- 来源文档：`货币供应.md`
- 原始接口：`consumer_money_supply_monthly`

```text
货币供应.

Endpoint: ``api/v1/market/data/economic/china-money-supply``.
Method: ``GET``.
Documented endpoint: ``consumer_money_supply_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-pmi-monthly"><code>consumer_pmi_monthly</code></h4>

- 接口名称：PMI
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-pmi`
- 参数：`page`, `page_size`
- 来源文档：`PMI.md`
- 原始接口：`consumer_pmi_monthly`

```text
PMI.

Endpoint: ``api/v1/market/data/economic/china-pmi``.
Method: ``GET``.
Documented endpoint: ``consumer_pmi_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-ppi-monthly"><code>consumer_ppi_monthly</code></h4>

- 接口名称：PPI
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-ppi`
- 参数：`page`, `page_size`
- 来源文档：`PPI.md`
- 原始接口：`consumer_ppi_monthly`

```text
PPI.

Endpoint: ``api/v1/market/data/economic/china-ppi``.
Method: ``GET``.
Documented endpoint: ``consumer_ppi_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-price-index-monthly"><code>consumer_price_index_monthly</code></h4>

- 接口名称：CPI
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-cpi`
- 参数：`page`, `page_size`
- 来源文档：`CPI.md`
- 原始接口：`consumer_price_index_monthly`

```text
CPI.

Endpoint: ``api/v1/market/data/economic/china-cpi``.
Method: ``GET``.
Documented endpoint: ``consumer_price_index_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-consumer-retail-sales-monthly"><code>consumer_retail_sales_monthly</code></h4>

- 接口名称：社零
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-retail-sales`
- 参数：-
- 来源文档：`社零.md`
- 原始接口：`consumer_retail_sales_monthly`

```text
社零.

Endpoint: ``api/v1/market/data/economic/china-retail-sales``.
Method: ``GET``.
Documented endpoint: ``consumer_retail_sales_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-hibor-daily"><code>hibor_daily</code></h4>

- 接口名称：HIBOR日度利率
- HTTP：`GET`
- Path：`api/v1/market/data/hibor-daily`
- 参数：`start_date`, `end_date`, `page`, `page_size`
- 来源文档：`HIBOR日度利率.md`
- 原始接口：`hibor_daily`

```text
HIBOR日度利率.

Endpoint: ``api/v1/market/data/hibor-daily``.
Method: ``GET``.
Documented endpoint: ``hibor_daily``.

Args:
    start_date: 开始日期，格式 YYYYMMDD (type: string; required: Y).
    end_date: 结束日期，格式 YYYYMMDD，不能早于 start_date (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-libor-daily"><code>libor_daily</code></h4>

- 接口名称：国际基准利率日度
- HTTP：`GET`
- Path：`api/v1/market/data/libor-daily`
- 参数：`start_date`, `end_date`, `currency`, `tenor`, `page`, `page_size`
- 来源文档：`国际基准利率日度.md`
- 原始接口：`libor_daily`

```text
国际基准利率日度.

Endpoint: ``api/v1/market/data/libor-daily``.
Method: ``GET``.
Documented endpoint: ``libor_daily``.

Args:
    start_date: 开始日期，格式 YYYYMMDD (type: string; required: Y).
    end_date: 结束日期，格式 YYYYMMDD，不能早于 start_date (type: string; required: Y).
    currency: 币种代码，精确匹配、大小写不敏感，例如 USD，不能是空白字符串 (type: string; required: N).
    tenor: 期限，精确匹配、大小写不敏感，例如 3M（等价 3m），不能是空白字符串 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-lpr-monthly"><code>lpr_monthly</code></h4>

- 接口名称：LPR
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-lpr`
- 参数：-
- 来源文档：`LPR.md`
- 原始接口：`lpr_monthly`

```text
LPR.

Endpoint: ``api/v1/market/data/economic/china-lpr``.
Method: ``GET``.
Documented endpoint: ``lpr_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-reserve-ratio-monthly"><code>reserve_ratio_monthly</code></h4>

- 接口名称：存款准备金率
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-reserve-ratio`
- 参数：-
- 来源文档：`存款准备金率.md`
- 原始接口：`reserve_ratio_monthly`

```text
存款准备金率.

Endpoint: ``api/v1/market/data/economic/china-reserve-ratio``.
Method: ``GET``.
Documented endpoint: ``reserve_ratio_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-shibor-daily"><code>shibor_daily</code></h4>

- 接口名称：SHIBOR日度利率
- HTTP：`GET`
- Path：`api/v1/market/data/shibor-daily`
- 参数：`start_date`, `end_date`, `page`, `page_size`
- 来源文档：`SHIBOR日度利率.md`
- 原始接口：`shibor_daily`

```text
SHIBOR日度利率.

Endpoint: ``api/v1/market/data/shibor-daily``.
Method: ``GET``.
Documented endpoint: ``shibor_daily``.

Args:
    start_date: 开始日期，格式 YYYYMMDD (type: string; required: Y).
    end_date: 结束日期，格式 YYYYMMDD，不能早于 start_date (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-shibor-quote-daily"><code>shibor_quote_daily</code></h4>

- 接口名称：SHIBOR报价日度
- HTTP：`GET`
- Path：`api/v1/market/data/shibor-quote-daily`
- 参数：`start_date`, `end_date`, `bank`, `page`, `page_size`
- 来源文档：`SHIBOR报价日度.md`
- 原始接口：`shibor_quote_daily`

```text
SHIBOR报价日度.

Endpoint: ``api/v1/market/data/shibor-quote-daily``.
Method: ``GET``.
Documented endpoint: ``shibor_quote_daily``.

Args:
    start_date: 开始日期，格式 YYYYMMDD (type: string; required: Y).
    end_date: 结束日期，格式 YYYYMMDD，不能早于 start_date (type: string; required: Y).
    bank: 报价行名称，精确匹配，不能是空白字符串 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-tax-revenue-monthly"><code>tax_revenue_monthly</code></h4>

- 接口名称：税收
- HTTP：`GET`
- Path：`api/v1/market/data/economic/china-tax-revenue`
- 参数：-
- 来源文档：`税收.md`
- 原始接口：`tax_revenue_monthly`

```text
税收.

Endpoint: ``api/v1/market/data/economic/china-tax-revenue``.
Method: ``GET``.
Documented endpoint: ``tax_revenue_monthly``.

Args:
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-us-economic"><code>us_economic</code></h4>

- 接口名称：美国经济指标
- HTTP：`GET`
- Path：`api/v1/market/data/economic/us-economic`
- 参数：`type`
- 来源文档：`美国经济指标.md`
- 原始接口：`us_economic`

```text
美国经济指标.

Endpoint: ``api/v1/market/data/economic/us-economic``.
Method: ``GET``.
Documented endpoint: ``us_economic``.

Args:
    type: 指标类型，枚举值见下表 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-wallstreetcn-financial-calendar"><code>wallstreetcn_financial_calendar</code></h4>

- 接口名称：华尔街见闻财经日历
- HTTP：`GET`
- Path：`api/v1/market/data/finance/financial-calendar/wallstreetcn`
- 参数：`start_date`, `end_date`, `page`, `page_size`
- 来源文档：`华尔街见闻财经日历.md`
- 原始接口：`wallstreetcn_financial_calendar`

```text
华尔街见闻财经日历.

Endpoint: ``api/v1/market/data/finance/financial-calendar/wallstreetcn``.
Method: ``GET``.
Documented endpoint: ``wallstreetcn_financial_calendar``.

Args:
    start_date: 起始日期 (type: string; required: Y).
    end_date: 结束日期（与 start_date 间隔 ≤ 3 天） (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-wz-index-daily"><code>wz_index_daily</code></h4>

- 接口名称：温州民间融资综合利率指数日度
- HTTP：`GET`
- Path：`api/v1/market/data/wz-index-daily`
- 参数：`start_date`, `end_date`, `page`, `page_size`
- 来源文档：`温州民间融资综合利率指数日度.md`
- 原始接口：`wz_index_daily`

```text
温州民间融资综合利率指数日度.

Endpoint: ``api/v1/market/data/wz-index-daily``.
Method: ``GET``.
Documented endpoint: ``wz_index_daily``.

Args:
    start_date: 开始日期，格式 YYYYMMDD (type: string; required: Y).
    end_date: 结束日期，格式 YYYYMMDD，不能早于 start_date (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

### 大模型语料

<h4 id="api-market-announcements"><code>market_announcements</code></h4>

- 接口名称：全市场公告列表
- HTTP：`GET`
- Path：`api/v2/market/data/announcements/market-announcements`
- 参数：`keyword`, `category`, `stock_code`, `start_date`, `end_date`, `plate`, `column_type`, `page`, `page_size`
- 来源文档：`全市场公告列表.md`
- 原始接口：`market_v2_announcements_market_announcements`

```text
全市场公告列表.

Endpoint: ``api/v2/market/data/announcements/market-announcements``.
Method: ``GET``.
Documented endpoint: ``market_v2_announcements_market_announcements``.

Args:
    keyword: 公告标题关键字，子串匹配；去首尾空格后最长 60 字符 (type: string; required: N).
    category: 公告分类，22 个允许值逗号分隔多选，任一命中即返回 (type: string; required: N).
    stock_code: 股票代码；支持裸代码、短后缀、长后缀与冒号格式 (type: string; required: N).
    start_date: 起始日期 YYYYMMDD；单独提供时查询该单日 (type: string; required: N).
    end_date: 结束日期 YYYYMMDD；不能单独提供，须与 start_date 成对使用 (type: string; required: N).
    plate: 板块，取值 ``sh`` / ``sz`` / ``sz_chi_next`` / ``sh_star`` / ``bj``，逗号分隔多选 (type: string; required: N).
    column_type: 栏目，取值 ``stock`` / ``hke`` / ``fund`` / ``bond``，逗号分隔多选 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-parsed-stock-reports"><code>parsed_stock_reports</code></h4>

- 接口名称：解析后个股研报
- HTTP：`GET`
- Path：`api/v3/market/data/stock-reports`
- 参数：`stock_code`, `start_date`, `end_date`, `report_type`, `download_url`, `page`, `page_size`
- 来源文档：`解析后个股研报.md`
- 原始接口：`stock_reports_v3`

```text
解析后个股研报.

Endpoint: ``api/v3/market/data/stock-reports``.
Method: ``GET``.
Documented endpoint: ``stock_reports_v3``.

Args:
    stock_code: 股票代码，支持裸六码、``.SH`` / ``.SZ`` / ``.BJ`` 或 ``.XSHG`` / ``.XSHE`` / ``.BJSE`` 后缀 (type: string; required: N).
    start_date: 披露日期闭区间起点 YYYYMMDD (type: string; required: Y).
    end_date: 披露日期闭区间终点 YYYYMMDD，与 ``start_date`` 跨度不超过一年 (type: string; required: Y).
    report_type: 研报类型，当前只支持 ``stock`` (type: string; required: N).
    download_url: 解析包地址，精确匹配 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``。日期
    严格使用 ``YYYYMMDD``；``rating_raw``、``rating_action`` 保留上游
    原文，缺失时为 ``null``。
```

<h4 id="api-parsed-stock-reports-preview"><code>parsed_stock_reports_preview</code></h4>

- 接口名称：解析后个股研报预览
- HTTP：`GET`
- Path：`api/v3/market/data/stock-reports/preview`
- 参数：`download_url`
- 来源文档：`解析后个股研报.md`
- 原始接口：`stock_reports_preview`

```text
解析后个股研报预览.

Endpoint: ``api/v3/market/data/stock-reports/preview``.
Method: ``GET``.
Documented endpoint: ``stock_reports_preview``.

Args:
    download_url: 列表返回的解析包地址，原样传回即可；服务端接受 ``http`` / ``https`` URL 或列表返回的相对路径 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    默认返回单行 pandas ``DataFrame``；``as_dataframe=False`` 时返回 ``data``
    对象（含摘要原文 ``snippet``、正文预览 ``content_preview``、解析包
    大小 ``package_size_bytes`` 与素材数 ``asset_count``），``raw=True``
    时返回完整 JSON 信封。
```

<h4 id="api-parsed-stock-reports-download"><code>parsed_stock_reports_download</code></h4>

- 接口名称：解析后个股研报下载
- HTTP：`GET`
- Path：`api/v3/market/data/stock-reports/download`
- 参数：`download_url`
- 来源文档：`解析后个股研报.md`
- 说明：返回 ``application/zip`` 二进制流，非 JSON 信封；文件名取自解析包地址中的研报标识，形如 ``{report_id}.zip``；支持 ``ETag`` / ``304`` 条件下载。

```text
下载解析后个股研报 ZIP 解析包.

Endpoint: ``api/v3/market/data/stock-reports/download``.
Method: ``GET``.

Args:
    download_url: 列表返回的解析包地址 (type: string; required: Y).
    save_dir: 保存目录（默认为当前目录），目录不存在时自动创建；文件名取自解析包地址中的研报标识，形如 ``{report_id}.zip``。

Returns:
    落盘后的文件路径；服务端返回 2xx 但正文为空时返回空字符串。

Raises:
    FtshareHTTPError: If the server returns a non-2xx HTTP status.
```

<h4 id="api-parsed-industry-reports"><code>parsed_industry_reports</code></h4>

- 接口名称：解析后行业研报
- HTTP：`GET`
- Path：`api/v3/market/data/industry-reports`
- 参数：`start_date`, `end_date`, `sw_l1_code`, `sw_l2_code`, `page`, `page_size`
- 来源文档：`解析后行业研报.md`
- 原始接口：`industry_reports`

```text
解析后行业研报.

Endpoint: ``api/v3/market/data/industry-reports``.
Method: ``GET``.
Documented endpoint: ``industry_reports``.

Args:
    start_date: 披露日期闭区间起点 YYYYMMDD (type: string; required: Y).
    end_date: 披露日期闭区间终点 YYYYMMDD，与 ``start_date`` 跨度不超过一年 (type: string; required: Y).
    sw_l1_code: 申万一级行业代码，六位数字；与 ``sw_l2_code`` 同时传入时按 AND 语义精确匹配 (type: string; required: N).
    sw_l2_code: 申万二级行业代码，六位数字 (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``。行业
    筛选只支持代码；``sw_l1_name``、``sw_l2_name`` 只出现在响应中。
```

<h4 id="api-parsed-industry-reports-preview"><code>parsed_industry_reports_preview</code></h4>

- 接口名称：解析后行业研报预览
- HTTP：`GET`
- Path：`api/v3/market/data/industry-reports/preview`
- 参数：`download_url`
- 来源文档：`解析后行业研报.md`
- 原始接口：`industry_reports_preview`

```text
解析后行业研报预览.

Endpoint: ``api/v3/market/data/industry-reports/preview``.
Method: ``GET``.
Documented endpoint: ``industry_reports_preview``.

Args:
    download_url: 列表返回的解析包地址，原样传回即可；服务端接受 ``http`` / ``https`` URL 或列表返回的相对路径 (type: string; required: Y).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    默认返回单行 pandas ``DataFrame``；``as_dataframe=False`` 时返回 ``data``
    对象（含摘要原文 ``snippet``、正文预览 ``content_preview``、相关股票
    ``relevant_stocks`` 与解析包规模信息），``raw=True`` 时返回完整 JSON
    信封。
```

<h4 id="api-parsed-industry-reports-download"><code>parsed_industry_reports_download</code></h4>

- 接口名称：解析后行业研报下载
- HTTP：`GET`
- Path：`api/v3/market/data/industry-reports/download`
- 参数：`download_url`
- 来源文档：`解析后行业研报.md`
- 说明：返回 ``application/zip`` 二进制流，非 JSON 信封；文件名取自解析包地址中的研报标识，形如 ``{report_id}.zip``；支持 ``ETag`` / ``304`` 条件下载。

```text
下载解析后行业研报 ZIP 解析包.

Endpoint: ``api/v3/market/data/industry-reports/download``.
Method: ``GET``.

Args:
    download_url: 列表返回的解析包地址 (type: string; required: Y).
    save_dir: 保存目录（默认为当前目录），目录不存在时自动创建；文件名取自解析包地址中的研报标识，形如 ``{report_id}.zip``。

Returns:
    落盘后的文件路径；服务端返回 2xx 但正文为空时返回空字符串。

Raises:
    FtshareHTTPError: If the server returns a non-2xx HTTP status.
```

<h4 id="api-periodic-reports"><code>periodic_reports</code></h4>

- 接口名称：定期报告列表
- HTTP：`GET`
- Path：`api/v2/market/data/announcements/periodic-reports`
- 参数：`stock_code`, `report_type`, `report_year`, `document_variant`, `page`, `page_size`
- 来源文档：`定期报告列表.md`
- 原始接口：`market_v2_announcements_periodic_reports`

```text
定期报告列表.

Endpoint: ``api/v2/market/data/announcements/periodic-reports``.
Method: ``GET``.
Documented endpoint: ``market_v2_announcements_periodic_reports``.

Args:
    stock_code: 股票代码；支持裸代码、短后缀与长后缀（不支持冒号格式） (type: string; required: N).
    report_type: 报告类型：``annual`` / ``semi_annual`` / ``q1`` / ``q3`` (type: string; required: N).
    report_year: 报告年份，如 2025 (type: integer; required: N).
    document_variant: 文件版本类型：``full`` / ``summary`` / ``english`` (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-semantic-search-news"><code>semantic_search_news</code></h4>

- 接口名称：新闻语义搜索
- HTTP：`GET`
- Path：`api/v3/market/data/semantic-search-news`
- 参数：`query`, `limit`, `year`, `start_time`, `end_time`
- 来源文档：`新闻语义搜索.md`
- 原始接口：`semantic_search_news_handler`

```text
新闻语义搜索.

Endpoint: ``api/v1/market/data/semantic-search-news``.
Method: ``GET``.
Documented endpoint: ``semantic_search_news_handler``.

Args:
    query: 搜索文字 (type: string; required: Y).
    limit: 返回条数，默认由服务端决定 (type: int; required: N).
    year: 年份，限定搜索范围 (type: int; required: N).
    start_time: 起始时间（带时区），与 end_time 同传时区间不超过 3 天 (type: datetime; required: N).
    end_time: 结束时间（带时区），与 start_time 同传时区间不超过 3 天 (type: datetime; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, raw JSON when ``raw=True``, or raw page
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-shareholders-meeting"><code>shareholders_meeting</code></h4>

- 接口名称：股东大会
- HTTP：`GET`
- Path：`api/v1/market/data/corporate/meeting`
- 参数：`page`, `page_size`
- 来源文档：`股东大会.md`
- 原始接口：`shareholders_meeting`

```text
股东大会.

Endpoint: ``api/v1/market/data/corporate/meeting``.
Method: ``GET``.
Documented endpoint: ``shareholders_meeting``.

Args:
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-announcements"><code>stock_announcements</code></h4>

- 接口名称：公告列表
- HTTP：`GET`
- Path：`api/v2/market/data/announcements/stock-announcements`
- 参数：`stock_code`, `start_date`, `end_date`, `type`, `page`, `page_size`
- 来源文档：`公告列表.md`
- 原始接口：`stock_announcements`

```text
公告列表.

Endpoint: ``api/v2/market/data/announcements/stock-announcements``.
Method: ``GET``.
Documented endpoint: ``stock_announcements``.

Args:
    stock_code: 证券代码（按标的查询时必填） (type: string; required: N).
    start_date: 开始日期 YYYYMMDD（按日期范围查询时必填） (type: string; required: N).
    end_date: 结束日期 YYYYMMDD，不填默认当前时间 (type: string; required: N).
    type: 查询类型，当前只支持 `stock` (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-announcements-download"><code>stock_announcements_download</code></h4>

- 接口名称：公告正文下载
- HTTP：`GET`
- Path：`api/v2/market/data/announcements/stock-announcements/{url_hash}`
- 参数：`url_hash`, `save_dir`
- 来源文档：`公告列表.md`
- 说明：`stock_announcements` 的正文附件路由，下载 PDF 并落盘，返回文件路径；服务端返回 2xx 但正文为空时返回空字符串。

```text
下载公告正文.

Endpoint: ``api/v2/market/data/announcements/stock-announcements/{url_hash}``.
Method: ``GET``.

Args:
    url_hash: 公告文件 URL 哈希，取自 ``stock_announcements`` 列表响应的 `url_hash` 字段 (type: string; required: Y).
    save_dir: 保存目录（默认为当前目录），目录不存在时自动创建；文件名固定为 `{url_hash}.pdf`。

Returns:
    落盘后的文件路径；服务端返回 2xx 但正文为空时返回空字符串。

Raises:
    FtshareHTTPError: If the server returns a non-2xx HTTP status.
```

<h4 id="api-stock-reports"><code>stock_reports</code></h4>

- 接口名称：研报列表
- HTTP：`GET`
- Path：`api/v2/market/data/report/stock-reports`
- 参数：`stock_code`, `start_date`, `end_date`, `type`, `page`, `page_size`
- 来源文档：`研报列表.md`
- 原始接口：`stock_reports`

```text
研报列表.

Endpoint: ``api/v2/market/data/report/stock-reports``.
Method: ``GET``.
Documented endpoint: ``stock_reports``.

Args:
    stock_code: 证券代码（按标的查询时必填） (type: string; required: N).
    start_date: 开始日期 YYYYMMDD（按日期范围查询时必填） (type: string; required: N).
    end_date: 结束日期 YYYYMMDD，不填默认当前时间 (type: string; required: N).
    type: 查询类型，当前只支持 `stock` (type: string; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-stock-prospectuses"><code>stock_prospectuses</code></h4>

- 接口名称：招股书列表
- HTTP：`GET`
- Path：`api/v2/market/data/announcements/stock-prospectuses`
- 参数：`stock_code`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`招股书列表.md`
- 原始接口：`stock_prospectuses`

```text
招股书列表.

Endpoint: ``api/v2/market/data/announcements/stock-prospectuses``.
Method: ``GET``.
Documented endpoint: ``stock_prospectuses``.

Args:
    stock_code: 股票代码；按标的查询时必填，支持裸代码、短后缀和长后缀 (type: string; required: N).
    start_date: 披露日期 YYYYMMDD；未提供 stock_code 时必填 (type: string; required: N).
    end_date: 披露日期 YYYYMMDD；不填默认等于 start_date，传入时必须等于 start_date (type: string; required: N).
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
    payloads when multi-page fetching is used with ``raw=True``.

```

### 现货数据

<h4 id="api-bullion-price"><code>bullion_price</code></h4>

- 接口名称：贵金属价格
- HTTP：`GET`
- Path：`api/v1/market/data/bullion/price`
- 参数：`symbol`, `start_date`, `end_date`, `page`, `page_size`
- 来源文档：`贵金属价格.md`
- 原始接口：`get_bullion_price`

```text
贵金属价格.

Endpoint: ``api/v1/market/data/bullion/price``.
Method: ``GET``.
Documented endpoint: ``get_bullion_price``.

Args:
    symbol: 标的代码，如 XAUUSD、AU9999 (type: string; required: Y).
    start_date: 查询起始日期 YYYYMMDD (type: int; required: Y).
    end_date: 查询结束日期 YYYYMMDD；与 start_date 跨度 ≤3 天 (type: int; required: Y).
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
    payloads when multi-page fetching is used with ``raw=True``.
```

<h4 id="api-sge-spot-description-all"><code>sge_spot_description_all</code></h4>

- 接口名称：上金所现货品种
- HTTP：`GET`
- Path：`api/v1/market/data/sge-spot-description-all`
- 参数：`category`, `active_only`
- 来源文档：`上金所现货品种.md`
- 原始接口：`sge_spot_description_all`

```text
上金所现货品种.

Endpoint: ``api/v1/market/data/sge-spot-description-all``.
Method: ``GET``.
Documented endpoint: ``sge_spot_description_all``.

Args:
    category: 品种分类筛选：``spot_full`` 现货实盘 / ``spot_forward`` 现货即期 / ``spot_deferred`` 现货延期交收；不传返回全部分类 (type: string; required: N).
    active_only: ``true`` 仅返回活跃品种（17 只）；不传、``false`` 或空串返回全部（含已下架品种） (type: bool; required: N).
    raw: Return the decoded JSON payload without tabular extraction.
    fields: Optional field list or comma-separated field string applied after extraction.
    as_dataframe: Return a pandas ``DataFrame`` by default; set to ``False`` for Python rows.
    **kwargs: Extra request parameters forwarded unchanged. Useful when the service adds parameters before the SDK is regenerated.

Returns:
    A pandas ``DataFrame`` by default, Python rows when
    ``as_dataframe=False``, or raw JSON when ``raw=True``.
```

<h4 id="api-eastmoney-all-board-daily-kline"><code>eastmoney_all_board_daily_kline</code></h4>

- Path：`api/v1/market/data/eastmoney-all-board-daily-ohlc`
- 参数：`start_date, end_date, page, page_size`
- 来源文档：`东方财富全板块日线OHLC.md`

<h4 id="api-report-announcement-list"><code>report_announcement_list</code></h4>

- Path：`api/v1/market/data/report-announcements/list`
- 参数：`date, sec_code, page, page_size`
- 来源文档：`报告公告列表.md`

<h4 id="api-report-announcement-summary"><code>report_announcement_summary</code></h4>

- Path：`api/v2/market/data/report-announcements/summary`
- 参数：`announcement_id`
- 来源文档：`报告公告摘要.md`

<h4 id="api-stock-candlesticks-batch"><code>stock_candlesticks_batch</code></h4>

- Path：`api/v2/market/data/stock-candlesticks/batch`
- 参数：`symbols, interval_unit, adjust_kind, since_ts_millis, until_ts_millis, limit`
- 来源文档：`批量股票K线.md`

<h4 id="api-stock-ggmx"><code>stock_ggmx</code></h4>

- Path：`api/v1/market/data/holder/stock-ggmx`
- 参数：`stock_code, change_direction, start_date, end_date, page, page_size`
- 来源文档：`董监高持股变动.md`

<h4 id="api-stock-intraday-auction-volume-symbol"><code>stock_intraday_auction_volume_symbol</code></h4>

- Path：`api/v1/market/data/intraday-auction-volume/symbol`
- 参数：`symbol, trade_date, page, page_size`
- 来源文档：`单标的连续竞价成交量.md`

<h4 id="api-stock-minutes-batch"><code>stock_minutes_batch</code></h4>

- Path：`api/v2/market/data/stock_minutes/batch`
- 参数：`symbols, interval_value, adjust_kind, since_ts_millis, until_ts_millis, limit`
- 来源文档：`批量股票历史分钟行情.md`

<h4 id="api-ths-all-board-kline"><code>ths_all_board_kline</code></h4>

- Path：`api/v1/market/data/ths-all-board-kline`
- 参数：`start_date, end_date, page, page_size`
- 来源文档：`同花顺全板块K线.md`

<h4 id="api-ths-board-list"><code>ths_board_list</code></h4>

- Path：`api/v1/market/data/ths-board-list`
- 参数：`-`
- 来源文档：`同花顺板块列表.md`

<h4 id="api-hsi-daily-weight"><code>hsi_daily_weight</code></h4>

- Path：`api/v1/market/data/hk/hsi-daily-weight`
- 参数：`trade_date, start_date, end_date, index_slug, stock_code, page, page_size`
- 来源文档：`恒生指数每日权重.md`

<h4 id="api-stk-ah-comparison"><code>stk_ah_comparison</code></h4>

- Path：`api/v1/market/data/hk/stk-ah-comparison`
- 参数：`hk_code, ts_code, trade_date, start_date, end_date, page, page_size`
- 来源文档：`AH股对比.md`

<h4 id="api-sw-index-history-minutes"><code>sw_index_history_minutes</code></h4>

- Path：`api/v1/market/data/sw-index/history-minutes`
- 参数：`index_code, start_date, end_date, page, page_size`
- 来源文档：`申万指数历史分钟K线.md`

<h4 id="api-index-minutes-batch"><code>index_minutes_batch</code></h4>

- Path：`api/v2/market/data/index_minutes/batch`
- 参数：`symbols, interval_value, since_ts_millis, until_ts_millis, limit`
- 来源文档：`批量指数历史分钟行情.md`

<h4 id="api-etf-minutes-batch"><code>etf_minutes_batch</code></h4>

- Path：`api/v2/market/data/etf_minutes/batch`
- 参数：`symbols, interval_value, adjust_kind, since_ts_millis, until_ts_millis, limit`
- 来源文档：`批量ETF历史分钟行情.md`

<h4 id="api-eastmoney-futures-strange"><code>eastmoney_futures_strange</code></h4>

- Path：`api/v1/market/data/eastmoney-futures-strange`
- 参数：`exchange, variety, contract, trade_date`
- 来源文档：`东方财富期货龙虎榜.md`

<h4 id="api-member-build-process"><code>member_build_process</code></h4>

- Path：`api/v2/market/data/member-build-process`
- 参数：`exchange, member_name, instrument_id, start_date, end_date, contract_multiplier, page, page_size`
- 来源文档：`会员建仓过程.md`

<h4 id="api-member-position-ranking"><code>member_position_ranking</code></h4>

- Path：`api/v2/market/data/member-position-ranking`
- 参数：`exchange, instrument_id, trade_date, direction, page, page_size`
- 来源文档：`会员持仓排名.md`

<h4 id="api-cb-lists"><code>cb_lists</code></h4>

- Path：`api/v1/market/data/cb/cb-lists`
- 参数：`-`
- 来源文档：`可转债列表.md`

<h4 id="api-etf-announcements"><code>etf_announcements</code></h4>

- Path：`api/v2/market/data/announcements/etf-announcements`
- 参数：`etf_code, start_date, end_date, page, page_size`
- 来源文档：`ETF公告列表.md`

<h4 id="api-etf-announcements-download"><code>etf_announcements_download</code></h4>

- 接口名称：ETF公告正文下载
- HTTP：`GET`
- Path：`api/v2/market/data/announcements/etf-announcements/{url_hash}`
- 参数：`url_hash`, `save_dir`
- 来源文档：`ETF公告列表.md`
- 说明：`etf_announcements` 的正文附件路由，下载 PDF 并落盘，返回文件路径；服务端返回 2xx 但正文为空时返回空字符串。

```text
下载ETF公告正文.

Endpoint: ``api/v2/market/data/announcements/etf-announcements/{url_hash}``.
Method: ``GET``.

Args:
    url_hash: 公告文件 URL 哈希，取自 ``etf_announcements`` 列表响应的 `url_hash` 字段 (type: string; required: Y).
    save_dir: 保存目录（默认为当前目录），目录不存在时自动创建；文件名固定为 `{url_hash}.pdf`。

Returns:
    落盘后的文件路径；服务端返回 2xx 但正文为空时返回空字符串。

Raises:
    FtshareHTTPError: If the server returns a non-2xx HTTP status.
```

<h4 id="api-etf-candlesticks-batch"><code>etf_candlesticks_batch</code></h4>

- Path：`api/v2/market/data/etf-candlesticks/batch`
- 参数：`symbols, interval_unit, adjust_kind, since_ts_millis, until_ts_millis, limit`
- 来源文档：`批量ETFK线.md`

<h4 id="api-etf-component-details"><code>etf_component_details</code></h4>

- Path：`api/v2/market/data/etf-component-details`
- 参数：`symbol, trade_date`
- 来源文档：`ETF成分证券明细.md`

<h4 id="api-etf-net-value"><code>etf_net_value</code></h4>

- Path：`api/v2/market/data/etf-net-value`
- 参数：`etf_code, nav_date, start_date, end_date, page, page_size`
- 来源文档：`ETF净值.md`

<h4 id="api-etf-pcf-infos"><code>etf_pcf_infos</code></h4>

- Path：`api/v2/market/data/etf-pcf/etf-pcf-infos`
- 参数：`symbol, trade_date, start_date, end_date, page, page_size`
- 来源文档：`ETF申赎清单.md`
- 说明：单标的单日查询时服务端返回裸对象，SDK 直接返回 `data` 对象（默认为单行 DataFrame）；区间/多行查询仍返回行列表。

<h4 id="api-etf-share"><code>etf_share</code></h4>

- Path：`api/v2/market/data/etf-share`
- 参数：`etf_code, stati_perd, start_date, end_date, page, page_size`
- 来源文档：`ETF份额.md`

<h4 id="api-index-candlesticks-batch"><code>index_candlesticks_batch</code></h4>

- Path：`api/v2/market/data/index-candlesticks/batch`
- 参数：`symbols, interval_unit, adjust_kind, since_ts_millis, until_ts_millis, limit`
- 来源文档：`批量指数K线.md`

<h4 id="api-stock-dividends-effective"><code>stock_dividends_effective</code></h4>

- Path：`api/v2/market/data/stock-dividends-effective`
- 参数：`symbol, since_date, until_date, page, page_size`
- 来源文档：`股票有效分红记录.md`

<h4 id="api-news-reaction-snapshot"><code>news_reaction_snapshot</code></h4>

- 接口名称：消息量价共振
- HTTP：`GET`
- Path：`api/v3/market/data/news-reaction-snapshot`
- 参数：`symbol`, `start_date`, `end_date`, `lookback_hours`, `page`, `page_size`
- 来源文档：`消息量价共振.md`
- 原始接口：`news_reaction_snapshot`
- 说明：返回 `code/message/data` 分页信封，快照记录位于 `data.records`；`symbol`、`start_date`、`end_date` 必填，`lookback_hours` 仅 `24` 或 `48`，日期跨度不超过 31 天，`page_size` 上限 200。
