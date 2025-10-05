from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from bson import ObjectId
from datetime import datetime

from models.live_class import LiveClass
from utils.auth import get_current_user_id
from database import db

router = APIRouter(prefix="/live-classes", tags=["live-classes"])

@router.get("/", response_model=List[LiveClass])
async def get_live_classes(
    upcoming: Optional[bool] = Query(None),
    category: Optional[str] = Query(None),
    limit: int = Query(10, ge=1, le=100),
    skip: int = Query(0, ge=0)
):
    """Get live classes with optional filtering."""
    query = {}
    
    if category:
        query["category"] = category
    
    if upcoming is not None and upcoming:
        # Filter for upcoming classes (this is simplified - in real app, you'd parse the date string)
        pass
    
    live_classes = await db.live_classes.find(query).skip(skip).limit(limit).to_list(limit)
    return [LiveClass(**lc) for lc in live_classes]

@router.post("/{class_id}/join")
async def join_live_class(class_id: str, current_user_id: str = Depends(get_current_user_id)):
    """Join a live class."""
    try:
        # Check if class exists
        live_class = await db.live_classes.find_one({"_id": ObjectId(class_id)})
        if not live_class:
            raise HTTPException(status_code=404, detail="Live class not found")
        
        # In a real app, you would:
        # 1. Check if the class is currently live
        # 2. Generate a unique join URL or meeting ID
        # 3. Integrate with video conferencing platform (Zoom, Meet, etc.)
        
        # For now, we'll simulate joining
        await db.live_classes.update_one(
            {"_id": ObjectId(class_id)},
            {"$inc": {"enrolled": 1}}
        )
        
        return {
            "message": "Successfully joined live class",
            "class": LiveClass(**live_class).dict(),
            "join_url": f"https://meet.testbook.com/class/{class_id}",  # Simulated URL
            "meeting_id": f"TB-{class_id[:8]}"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))