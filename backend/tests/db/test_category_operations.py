import pytest

from app.db.operations.category_operations import CategoryOperations


# --------------------------------------------------
# GET ALL
# --------------------------------------------------

def test_get_all_categories(db):
    ops = CategoryOperations(db)

    categories = ops.get_all_categories()

    assert isinstance(categories, list)
    assert len(categories) > 0   # nicht exakt 2!


# --------------------------------------------------
# GET BY ID
# --------------------------------------------------

def test_get_category_by_id(db):
    ops = CategoryOperations(db)

    categories = ops.get_all_categories()
    first = categories[0]

    found = ops.get_category_by_id(first.id)

    assert found is not None
    assert found.id == first.id


def test_get_category_by_id_not_found(db):
    ops = CategoryOperations(db)

    result = ops.get_category_by_id(999999)

    assert result is None


# --------------------------------------------------
# GET BY NAME (Case-Insensitive)
# --------------------------------------------------

def test_get_category_by_name_case_insensitive(db):
    ops = CategoryOperations(db)

    categories = ops.get_all_categories()
    first = categories[0]

    name_lower = first.name.lower()
    name_upper = first.name.upper()

    found_lower = ops.get_category_by_name(name_lower)
    found_upper = ops.get_category_by_name(name_upper)

    assert found_lower is not None
    assert found_upper is not None
    assert found_lower.id == first.id
