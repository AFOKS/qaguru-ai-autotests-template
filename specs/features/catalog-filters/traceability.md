# Трассировка: фильтры и пагинация каталога

Требование -> кейс -> автотест. Автотесты - в `tests/api/test_catalog.py`. Общая картина покрытия по всем BS: `make trace`.

| BS | Кейс | Автотест |
|---|---|---|
| BS-8 | TD-CAT-01 | нет автотеста |
| BS-8 | TD-CAT-02 | test_limit_outside_range_rejected |
| BS-8 | TD-CAT-03 | test_skip_zero_returns_first_page |
| BS-8 | TD-CAT-04 | test_negative_skip_rejected |
| BS-9 | TD-CAT-05 | test_price_filter_bounds_inclusive |
| BS-9, BS-10 | TD-CAT-06 | test_price_and_stock_filters_combined |
| BS-10 | TD-CAT-07 | test_in_stock_filter_shows_only_available_books |
| BS-10 | TD-CAT-11 | test_invalid_in_stock_rejected |
| BS-11 | TD-CAT-08 | нет автотеста |
| BS-11 | TD-CAT-09 | нет автотеста |
| BS-11 | TD-CAT-10 | нет автотеста |

Автоматизированы семь кейсов, остальные - практика: попроси агента "напиши тест на TD-CAT-08", он возьмет скилл `create-test`.
