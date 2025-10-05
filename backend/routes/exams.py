from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from bson import ObjectId

from models.course import ExamCategory
from models.test import TestSeries
from database import db

router = APIRouter(prefix="/exam-categories", tags=["exam-categories"])

@router.get("/", response_model=List[ExamCategory])
async def get_exam_categories():
    """Get all exam categories."""
    categories = await db.exam_categories.find().to_list(100)
    return [ExamCategory(**category) for category in categories]

@router.get("/{category_name}/courses")
async def get_courses_by_category(category_name: str):
    """Get courses by exam category."""
    courses = await db.courses.find({"category": category_name, "is_active": True}).to_list(100)
    return {"courses": courses}