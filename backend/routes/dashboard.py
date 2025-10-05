from fastapi import APIRouter, HTTPException, Depends
from bson import ObjectId
from datetime import datetime, timedelta

from utils.auth import get_current_user_id
from database import db

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/")
async def get_user_dashboard(current_user_id: str = Depends(get_current_user_id)):
    """Get user dashboard data."""
    try:
        # Get user info
        user = await db.users.find_one({"_id": ObjectId(current_user_id)})
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Get enrolled courses
        enrollments = await db.enrollments.find({"user_id": ObjectId(current_user_id)}).to_list(100)
        enrolled_courses = []
        for enrollment in enrollments:
            course = await db.courses.find_one({"_id": enrollment["course_id"]})
            if course:
                enrolled_courses.append({
                    "course_id": str(course["_id"]),
                    "title": course["title"],
                    "instructor": course["instructor"],
                    "thumbnail": course["thumbnail"],
                    "progress": enrollment["progress"],
                    "enrolled_at": enrollment["enrolled_at"]
                })
        
        # Get recent test results
        recent_tests = await db.test_sessions.find({
            "user_id": ObjectId(current_user_id),
            "completed_at": {"$exists": True}
        }).sort("completed_at", -1).limit(5).to_list(5)
        
        test_results = []
        for session in recent_tests:
            test_series = await db.test_series.find_one({"_id": session["test_series_id"]})
            if test_series:
                test_results.append({
                    "test_title": test_series["title"],
                    "score": session["score"],
                    "percentage": round(session["score"], 2),
                    "completed_at": session["completed_at"]
                })
        
        # Get upcoming live classes
        upcoming_classes = await db.live_classes.find().limit(3).to_list(3)
        
        # Calculate statistics
        total_courses = len(enrolled_courses)
        total_tests = len(recent_tests)
        avg_score = sum([result["score"] for result in test_results]) / len(test_results) if test_results else 0
        
        return {
            "user": {
                "id": str(user["_id"]),
                "full_name": user["full_name"],
                "email": user["email"],
                "avatar": user.get("avatar")
            },
            "stats": {
                "total_courses": total_courses,
                "total_tests": total_tests,
                "average_score": round(avg_score, 2)
            },
            "enrolled_courses": enrolled_courses,
            "recent_test_results": test_results,
            "upcoming_classes": upcoming_classes
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))