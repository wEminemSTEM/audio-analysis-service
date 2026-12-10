import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.test_item import TestItem


@pytest.mark.integration
def test_saved_item_round_trips_through_postgres(db_session: Session):
    expected = "round trip check"
    item = TestItem(message=expected)
    db_session.add(item)
    db_session.flush()

    assert item.id is not None

    db_session.expire_all()
    fetched = db_session.scalars(select(TestItem).where(TestItem.id == item.id)).one()

    assert fetched.created_at is not None
    assert fetched.message == expected
