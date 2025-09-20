from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session
from app import models, schemas
from app.db import get_db
from app.access import get_current_user
from app.services.cloud_service import upload_avatar
from app.services.rate_limit import limiter, ME_LIMIT
from fastapi import Request
router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=schemas.UserOut)
@limiter.limit(ME_LIMIT)
def read_me(request: Request, current_user: models.User = Depends(get_current_user)):
    return current_user


@router.post("/avatar", response_model=schemas.UserOut)
def update_avatar(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    import tempfile, shutil, os

    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name

    url = upload_avatar(tmp_path)
    os.remove(tmp_path)

    current_user.avatar_url = url
    db.add(current_user)
    db.commit()
    db.refresh(current_user)
    return current_user
