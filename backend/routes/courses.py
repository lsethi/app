from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from bson import ObjectId
from datetime import datetime

from models.course import Course, ExamCategory, Enrollment
from utils.auth import get_current_user_id
from database import db

router = APIRouter(prefix="/courses", tags=["courses"])

@router.get("/", response_model=List[Course])
async def get_courses(
    category: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    limit: int = Query(10, ge=1, le=100),
    skip: int = Query(0, ge=0)
):
    """Get all courses with optional filtering."""
    query = {"is_active": True}
    
    if category:
        query["category"] = category
    
    if search:
        query["$or"] = [
            {"title": {"$regex": search, "$options": "i"}},
            {"instructor": {"$regex": search, "$options": "i"}},
            {"description": {"$regex": search, "$options": "i"}}
        ]
    
    courses = await db.courses.find(query).skip(skip).limit(limit).to_list(limit)
    return [Course(**course) for course in courses]

@router.get("/{course_id}", response_model=Course)
async def get_course(course_id: str):
    """Get a specific course by ID."""
    try:
        course = await db.courses.find_one({"_id": ObjectId(course_id)})
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        return Course(**course)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{course_id}/enroll")
async def enroll_course(course_id: str, current_user_id: str = Depends(get_current_user_id)):
    """Enroll user in a course."""
    try:
        # Check if course exists
        course = await db.courses.find_one({"_id": ObjectId(course_id)})
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        
        # Check if already enrolled
        existing_enrollment = await db.enrollments.find_one({
            "user_id": ObjectId(current_user_id),
            "course_id": ObjectId(course_id)
        })
        if existing_enrollment:
            raise HTTPException(status_code=400, detail="Already enrolled in this course")
        
        # Create enrollment
        enrollment_data = {
            "user_id": ObjectId(current_user_id),
            "course_id": ObjectId(course_id),
            "enrolled_at": datetime.utcnow(),
            "progress": 0,
            "completed_lectures": []
        }
        
        result = await db.enrollments.insert_one(enrollment_data)
        
        # Update course student count
        await db.courses.update_one(
            {"_id": ObjectId(course_id)},
            {"$inc": {"students": 1}}
        )
        
        return {
            "message": "Successfully enrolled in course",
            "enrollment_id": str(result.inserted_id),
            "course": Course(**course).dict()
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/user/enrolled")
async def get_enrolled_courses(current_user_id: str = Depends(get_current_user_id)):
    """Get user's enrolled courses."""
    try:
        # Get enrollments
        enrollments = await db.enrollments.find({"user_id": ObjectId(current_user_id)}).to_list(100)
        
        enrolled_courses = []
        for enrollment in enrollments:
            course = await db.courses.find_one({"_id": enrollment["course_id"]})
            if course:
                course_data = Course(**course).dict()
                course_data["enrollment"] = {
                    "enrolled_at": enrollment["enrolled_at"],
                    "progress": enrollment["progress"]
                }
                enrolled_courses.append(course_data)
        
        return {"enrolled_courses": enrolled_courses}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))