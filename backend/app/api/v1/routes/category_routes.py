import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db_session
from app.models import CategoryResponse
from app.services import CategoryService
from app.exceptions import (
    DatabaseOperationException,
    FailedToGetCategoriesException,
    CategoryNotFoundException,
)

router = APIRouter(prefix="/categories", tags=["categories"])

logger = logging.getLogger("api.v1.categories")


# ============================================================================
# GET Endpoints
# ============================================================================


@router.get("/", response_model=list[CategoryResponse])
def get_all_categories(db: Session = Depends(get_db_session)) -> list[CategoryResponse]:
    service = CategoryService(db, logger=logger)
    try:
        categories = service.get_all_categories()
    except FailedToGetCategoriesException as e:
        logger.exception("Failed to map categories")
        raise HTTPException(status_code=500, detail="Failed to retrieve categories") from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching categories")
        raise HTTPException(status_code=500, detail="Failed to retrieve categories") from e
    except Exception as e:
        logger.exception("Unhandled error fetching categories")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e

    if not categories:
        raise HTTPException(status_code=404, detail="No categories found")

    return categories


@router.get("/{category_id}", response_model=CategoryResponse)
def get_category_by_id(
    category_id: int,
    db: Session = Depends(get_db_session),
) -> CategoryResponse:
    service = CategoryService(db, logger=logger)

    try:
        category = service.get_category_by_id(category_id)
    except CategoryNotFoundException as e:
        logger.warning("Category not found: %s", e)
        raise HTTPException(status_code=404, detail="Category not found") from e
    except FailedToGetCategoriesException as e:
        logger.exception("Failed to map category")
        raise HTTPException(status_code=500, detail="Failed to retrieve category") from e
    except DatabaseOperationException as e:
        logger.exception("Database error fetching category")
        raise HTTPException(
            status_code=500, detail="Failed to retrieve category from database"
        ) from e
    except Exception as e:
        logger.exception("Unhandled error fetching category")
        raise HTTPException(status_code=500, detail="Internal Server Error") from e

    return category