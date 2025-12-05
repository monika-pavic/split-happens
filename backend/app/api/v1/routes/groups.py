from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.db.config import get_db, get_db_session
from backend.app.db.operations.groups import update_existing_group
from backend.app.models.groups import GroupCreate, GroupResponse

router = APIRouter(prefix="/groups", tags=["groups"])


@router.get("/", response_model=list[GroupResponse])
def get_groups(db: Session = Depends(get_db)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.get("/{groups_id}", response_model=GroupResponse)
def get_group(groups_id: int, db: AsyncSession = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.post("/", response_model=GroupResponse)
def create_group(group_data: GroupCreate, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.put("/{group_id}", response_model=GroupResponse)
def update_group(group_id: int, group_data: GroupCreate, db: Session = Depends(get_db_session)):

    group = update_existing_group(db, group_id, group_data)

    if group is None:
        raise HTTPException(status_code=404, detail="Group not found")

    return group


@router.delete("/{group_id}")
def delete_debit(group_id: int, db: Session = Depends(get_db)):
    raise HTTPException(status_code=501, detail="Not implemented")