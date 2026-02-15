import pytest
from app.db.operations.group_operations import GroupOperations
from app.db.operations.user_operation import UserOperations
from app.models.user_model import UserCreate
from app.models.group_model import GroupCreate
from app.exceptions import EntityNotFound


def create_user(db, username):
    ops = UserOperations(db)
    return ops.create_new_user(
        UserCreate(
            username=username,
            email=f"{username}@mail.com",
            password="Password1!",
            firstname="A",
            lastname="B",
        )
    )

def test_create_group(db):
    ops = GroupOperations(db)

    group = ops.create_new_group(
        GroupCreate(
            title="TestGroup",
            password="1234",
            group_members=[]
        )
    )

    assert group.id is not None
    assert group.title == "TestGroup"


def test_get_all_groups(db):
    ops = GroupOperations(db)

    ops.create_new_group(GroupCreate(title="G1", password="1234", group_members=[]))
    ops.create_new_group(GroupCreate(title="G2", password="1234", group_members=[]))

    groups = ops.get_all_groups()
    assert len(groups) == 2


def test_delete_group(db):
    ops = GroupOperations(db)

    group = ops.create_new_group(
        GroupCreate(
            title="DeleteGroup",
            password="1234",
            group_members=[]
        )
    )

    result = ops.delete_group(group.id)
    assert result is True

    with pytest.raises(EntityNotFound):
        ops.delete_group(group.id)


def test_upsert_group_member(db):
    group_ops = GroupOperations(db)
    user = create_user(db, "user1")

    group = group_ops.create_new_group(
        GroupCreate(
            title="G1",
            password="1234",
            group_members=[]
        )
    )

    group_ops.upsert_group_member(group.id, user.id, 1)

    assert group_ops.is_user_member(group.id, user.id)
