from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, or_
from sqlalchemy.orm import Session

from app.dependencies.auth import get_current_admin, get_db
from app.models.lead import Lead, LeadStatus
from app.schemas.lead import LeadCreate, LeadListResponse, LeadResponse, LeadUpdate

router = APIRouter(prefix="/leads", tags=["Leads"])


@router.post("", response_model=LeadResponse, status_code=status.HTTP_201_CREATED)
def create_lead(payload: LeadCreate, db: Annotated[Session, Depends(get_db)]) -> Lead:
    lead = Lead(**payload.model_dump())
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead


@router.get("", response_model=LeadListResponse)
def list_leads(
    _: Annotated[object, Depends(get_current_admin)],
    db: Annotated[Session, Depends(get_db)],
    search: str | None = Query(default=None, max_length=120),
    status_filter: LeadStatus | None = Query(default=None, alias="status"),
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> LeadListResponse:
    query = db.query(Lead)
    if search:
        term = f"%{search.strip()}%"
        query = query.filter(or_(Lead.name.ilike(term), Lead.email.ilike(term), Lead.message.ilike(term)))
    if status_filter:
        query = query.filter(Lead.status == status_filter)
    total = query.with_entities(func.count(Lead.id)).scalar() or 0
    items = query.order_by(Lead.created_at.desc()).offset(offset).limit(limit).all()
    return LeadListResponse(items=items, total=total)


@router.patch("/{lead_id}", response_model=LeadResponse)
def update_lead(
    lead_id: int,
    payload: LeadUpdate,
    _: Annotated[object, Depends(get_current_admin)],
    db: Annotated[Session, Depends(get_db)],
) -> Lead:
    lead = db.get(Lead, lead_id)
    if not lead:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found")
    lead.status = payload.status
    db.commit()
    db.refresh(lead)
    return lead
