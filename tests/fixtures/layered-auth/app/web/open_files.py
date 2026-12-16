"""PLANTED: mounted with no dependencies at all."""

from fastapi import APIRouter

router = APIRouter(prefix="/open")


@router.get("/files/{file_id}", response_model=dict)
def open_file(file_id: int) -> dict[str, int]:
    return {"id": file_id}
