from decimal import Decimal

import allure
import pytest

from tests.support.asserts import assert_status, assert_validation_error

pytestmark = [allure.epic("BookShelf API"), allure.feature("Каталог")]


@allure.title("Каталог: limit за границей 1..100 - ошибка 422 по полю limit")
@pytest.mark.req("BS-8")
@pytest.mark.parametrize("limit", [0, 101])
def test_limit_outside_range_rejected(api, limit):
    response = api.list_books(limit=limit)

    assert_validation_error(response, "limit")


@allure.title("Каталог: skip=0 - выдача с первой книги, ничего не пропущено")
@pytest.mark.req("BS-8")
def test_skip_zero_returns_first_page(api, books):
    token = books.payload()["title"]
    created = {books.book(title=f"{token} {price}", price=price)["id"]
               for price in (100, 200, 300)}

    response = api.list_books(search=token, skip=0, limit=100)

    assert_status(response, 200)
    body = response.json()
    assert body["total"] == len(created)
    assert {item["id"] for item in body["items"]} == created


@allure.title("Каталог: skip=-1 - ошибка 422 по полю skip")
@pytest.mark.req("BS-8")
def test_negative_skip_rejected(api):
    response = api.list_books(skip=-1)

    assert_validation_error(response, "skip")


@allure.title("Каталог: цена ровно на границах фильтра - книги в выдаче")
@pytest.mark.req("BS-9")
def test_price_filter_bounds_inclusive(api, books):
    token = books.payload()["title"]
    for price in (100, 200, 300):
        books.book(title=f"{token} {price}", price=price)

    response = api.list_books(search=token, min_price=100, max_price=200, limit=100)

    assert_status(response, 200)
    prices = sorted(Decimal(str(item["price"])) for item in response.json()["items"])
    assert prices == [Decimal("100"), Decimal("200")]


@allure.title("Каталог: фильтр цены вместе с in_stock=true - в выдаче только подходящая книга")
@pytest.mark.req("BS-9", "BS-10")
def test_price_and_stock_filters_combined(api, books):
    token = books.payload()["title"]
    data = {"in stock": (150, 5), "sold out": (150, 0),
            "too expensive": (300, 5), "too expensive sold out": (300, 0)}
    created = {label: books.book(title=f"{token} {label}", price=price, stock=stock)
               for label, (price, stock) in data.items()}

    response = api.list_books(search=token, min_price=100, max_price=200,
                              in_stock=True, limit=100)

    assert_status(response, 200)
    found = {item["id"] for item in response.json()["items"]}
    assert found == {created["in stock"]["id"]}


@allure.title("Каталог: in_stock=true - в выдаче книги с остатком 1 и 5, без остатка нет")
@pytest.mark.req("BS-10")
def test_in_stock_filter_shows_only_available_books(api, books):
    token = books.payload()["title"]
    created = {stock: books.book(title=f"{token} stock {stock}", stock=stock)
               for stock in (0, 1, 5)}

    response = api.list_books(search=token, in_stock=True, limit=100)

    assert_status(response, 200)
    found = {item["id"]: item["stock"] for item in response.json()["items"]}
    assert found == {created[1]["id"]: 1, created[5]["id"]: 5}


@allure.title("Каталог: in_stock=invalid - ошибка 422")
@pytest.mark.req("BS-10")
def test_invalid_in_stock_rejected(api):
    response = api.list_books(in_stock="invalid")

    assert_status(response, 422)
