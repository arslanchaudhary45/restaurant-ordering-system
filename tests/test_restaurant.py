"""Unit tests for restaurant core logic."""
import pytest

import restaurant as core


@pytest.fixture
def empty_store(tmp_path, monkeypatch):
    monkeypatch.setattr(core, "DATA_FILE", str(tmp_path / "menu.json"))
    return tmp_path


def _sample(**overrides):
    data = {'title': None, 'name': 'Daal Fry', 'category': 'Mains', 'price': 400, 'description': 'Yellow daal with tarka.', 'available': True}
    data.update(overrides)
    return data


def test_add_and_list(empty_store):
    record = core.add_record(_sample())
    assert record["id"] == 1
    records = core.list_records()
    assert len(records) == 1
    assert records[0]["id"] == record["id"]


def test_add_requires_required_fields(empty_store):
    with pytest.raises(core.RestaurantError):
        core.add_record(_sample(name=""))


def test_search_finds_matching_text(empty_store):
    core.add_record(_sample())
    needle = str(_sample()["name"])[:4]
    assert len(core.list_records(search=needle)) == 1
    assert core.list_records(search="zzzz-no-match") == []


def test_update_and_delete(empty_store):
    record = core.add_record(_sample())
    updated = core.update_record(record["id"], {"price": 450})
    assert updated["id"] == record["id"]
    assert core.delete_record(record["id"])["id"] == record["id"]
    assert core.list_records() == []
    with pytest.raises(core.RestaurantError):
        core.get_record(record["id"])


def test_stats_counts(empty_store):
    core.add_record(_sample())
    core.add_record(_sample())
    assert core.stats()["total"] == 2


def test_update_missing_record_raises(empty_store):
    with pytest.raises(core.RestaurantError):
        core.update_record(999, {"price": 450})



def test_create_order_totals(empty_store, tmp_path, monkeypatch):
    monkeypatch.setattr(core, "ORDERS_FILE", str(tmp_path / "orders.json"))
    dish = core.add_record(_sample())
    order = core.create_order("Arslan", {dish["id"]: 2})
    assert order["total"] == 800
    assert order["status"] == "received"
    assert len(core.load_orders()) == 1
    core.set_order_status(order["id"], "delivered")
    assert core.load_orders()[0]["status"] == "delivered"


def test_create_order_empty_raises(empty_store, tmp_path, monkeypatch):
    monkeypatch.setattr(core, "ORDERS_FILE", str(tmp_path / "orders.json"))
    with pytest.raises(core.RestaurantError):
        core.create_order("Arslan", {})

