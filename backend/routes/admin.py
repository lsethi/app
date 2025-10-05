from fastapi import APIRouter, HTTPException, Depends, UploadFile, File
from typing import List, Optional
from bson import ObjectId
from datetime import datetime

from models.course import Course, ExamCategory
from models.test import TestSeries, Question
from models.live_class import LiveClass
from models.user import UserResponse
from utils.auth import get_current_admin_user
from database import db

router = APIRouter(prefix="/admin", tags=["admin"])

# Course Management
@router.post("/courses", response_model=Course)
async def create_course(
    title: str,
    instructor: str,
    duration: str,
    price: int,
    original_price: int,
    lectures: int,
    category: str,
    thumbnail: str,
    description: str,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Create a new course."""
    course_data = {
        "title": title,
        "instructor": instructor,
        "duration": duration,
        "price": price,
        "original_price": original_price,
        "rating": 0.0,
        "students": 0,
        "lectures": lectures,
        "category": category,
        "thumbnail": thumbnail,
        "description": description,
        "created_at": datetime.utcnow(),
        "is_active": True
    }
    
    result = await db.courses.insert_one(course_data)
    course_data["_id"] = result.inserted_id
    return Course(**course_data)

@router.put("/courses/{course_id}", response_model=Course)
async def update_course(
    course_id: str,
    title: Optional[str] = None,
    instructor: Optional[str] = None,
    duration: Optional[str] = None,
    price: Optional[int] = None,
    original_price: Optional[int] = None,
    lectures: Optional[int] = None,
    category: Optional[str] = None,
    thumbnail: Optional[str] = None,
    description: Optional[str] = None,
    is_active: Optional[bool] = None,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Update a course."""
    update_data = {}
    if title is not None:
        update_data["title"] = title
    if instructor is not None:
        update_data["instructor"] = instructor
    if duration is not None:
        update_data["duration"] = duration
    if price is not None:
        update_data["price"] = price
    if original_price is not None:
        update_data["original_price"] = original_price
    if lectures is not None:
        update_data["lectures"] = lectures
    if category is not None:
        update_data["category"] = category
    if thumbnail is not None:
        update_data["thumbnail"] = thumbnail
    if description is not None:
        update_data["description"] = description
    if is_active is not None:
        update_data["is_active"] = is_active
    
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    
    result = await db.courses.update_one(
        {"_id": ObjectId(course_id)},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Course not found")
    
    course = await db.courses.find_one({"_id": ObjectId(course_id)})
    return Course(**course)

@router.delete("/courses/{course_id}")
async def delete_course(
    course_id: str,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Delete a course."""
    result = await db.courses.delete_one({"_id": ObjectId(course_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": "Course deleted successfully"}

# Test Series Management
@router.post("/test-series", response_model=TestSeries)
async def create_test_series(
    title: str,
    tests: int,
    duration: str,
    price: int,
    original_price: int,
    category: str,
    difficulty: str,
    questions: int,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Create a new test series."""
    test_series_data = {
        "title": title,
        "tests": tests,
        "duration": duration,
        "price": price,
        "original_price": original_price,
        "attempts": 0,
        "category": category,
        "difficulty": difficulty,
        "questions": questions
    }
    
    result = await db.test_series.insert_one(test_series_data)
    test_series_data["_id"] = result.inserted_id
    return TestSeries(**test_series_data)

@router.put("/test-series/{test_series_id}", response_model=TestSeries)
async def update_test_series(
    test_series_id: str,
    title: Optional[str] = None,
    tests: Optional[int] = None,
    duration: Optional[str] = None,
    price: Optional[int] = None,
    original_price: Optional[int] = None,
    category: Optional[str] = None,
    difficulty: Optional[str] = None,
    questions: Optional[int] = None,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Update a test series."""
    update_data = {}
    if title is not None:
        update_data["title"] = title
    if tests is not None:
        update_data["tests"] = tests
    if duration is not None:
        update_data["duration"] = duration
    if price is not None:
        update_data["price"] = price
    if original_price is not None:
        update_data["original_price"] = original_price
    if category is not None:
        update_data["category"] = category
    if difficulty is not None:
        update_data["difficulty"] = difficulty
    if questions is not None:
        update_data["questions"] = questions
    
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    
    result = await db.test_series.update_one(
        {"_id": ObjectId(test_series_id)},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Test series not found")
    
    test_series = await db.test_series.find_one({"_id": ObjectId(test_series_id)})
    return TestSeries(**test_series)

@router.delete("/test-series/{test_series_id}")
async def delete_test_series(
    test_series_id: str,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Delete a test series."""
    result = await db.test_series.delete_one({"_id": ObjectId(test_series_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Test series not found")
    return {"message": "Test series deleted successfully"}

# Question Management
@router.post("/questions", response_model=Question)
async def create_question(
    question: str,
    options: List[str],
    correct_answer: int,
    explanation: str,
    subject: str,
    difficulty: str,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Create a new question."""
    if len(options) < 2:
        raise HTTPException(status_code=400, detail="At least 2 options required")
    if correct_answer >= len(options):
        raise HTTPException(status_code=400, detail="Invalid correct answer index")
    
    question_data = {
        "question": question,
        "options": options,
        "correct_answer": correct_answer,
        "explanation": explanation,
        "subject": subject,
        "difficulty": difficulty
    }
    
    result = await db.questions.insert_one(question_data)
    question_data["_id"] = result.inserted_id
    return Question(**question_data)

@router.put("/questions/{question_id}", response_model=Question)
async def update_question(
    question_id: str,
    question: Optional[str] = None,
    options: Optional[List[str]] = None,
    correct_answer: Optional[int] = None,
    explanation: Optional[str] = None,
    subject: Optional[str] = None,
    difficulty: Optional[str] = None,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Update a question."""
    update_data = {}
    if question is not None:
        update_data["question"] = question
    if options is not None:
        if len(options) < 2:
            raise HTTPException(status_code=400, detail="At least 2 options required")
        update_data["options"] = options
    if correct_answer is not None:
        update_data["correct_answer"] = correct_answer
    if explanation is not None:
        update_data["explanation"] = explanation
    if subject is not None:
        update_data["subject"] = subject
    if difficulty is not None:
        update_data["difficulty"] = difficulty
    
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    
    result = await db.questions.update_one(
        {"_id": ObjectId(question_id)},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Question not found")
    
    question = await db.questions.find_one({"_id": ObjectId(question_id)})
    return Question(**question)

@router.delete("/questions/{question_id}")
async def delete_question(
    question_id: str,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Delete a question."""
    result = await db.questions.delete_one({"_id": ObjectId(question_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Question not found")
    return {"message": "Question deleted successfully"}

@router.get("/questions")
async def get_all_questions(
    subject: Optional[str] = None,
    difficulty: Optional[str] = None,
    limit: int = 50,
    skip: int = 0,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Get all questions for admin."""
    query = {}
    if subject:
        query["subject"] = subject
    if difficulty:
        query["difficulty"] = difficulty
    
    questions = await db.questions.find(query).skip(skip).limit(limit).to_list(limit)
    return [Question(**q) for q in questions]

# Live Class Management
@router.post("/live-classes", response_model=LiveClass)
async def create_live_class(
    title: str,
    instructor: str,
    date: str,
    time: str,
    duration: str,
    category: str,
    is_free: bool = True,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Create a new live class."""
    live_class_data = {
        "title": title,
        "instructor": instructor,
        "date": date,
        "time": time,
        "duration": duration,
        "enrolled": 0,
        "is_free": is_free,
        "category": category
    }
    
    result = await db.live_classes.insert_one(live_class_data)
    live_class_data["_id"] = result.inserted_id
    return LiveClass(**live_class_data)

@router.put("/live-classes/{class_id}", response_model=LiveClass)
async def update_live_class(
    class_id: str,
    title: Optional[str] = None,
    instructor: Optional[str] = None,
    date: Optional[str] = None,
    time: Optional[str] = None,
    duration: Optional[str] = None,
    category: Optional[str] = None,
    is_free: Optional[bool] = None,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Update a live class."""
    update_data = {}
    if title is not None:
        update_data["title"] = title
    if instructor is not None:
        update_data["instructor"] = instructor
    if date is not None:
        update_data["date"] = date
    if time is not None:
        update_data["time"] = time
    if duration is not None:
        update_data["duration"] = duration
    if category is not None:
        update_data["category"] = category
    if is_free is not None:
        update_data["is_free"] = is_free
    
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    
    result = await db.live_classes.update_one(
        {"_id": ObjectId(class_id)},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Live class not found")
    
    live_class = await db.live_classes.find_one({"_id": ObjectId(class_id)})
    return LiveClass(**live_class)

@router.delete("/live-classes/{class_id}")
async def delete_live_class(
    class_id: str,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Delete a live class."""
    result = await db.live_classes.delete_one({"_id": ObjectId(class_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Live class not found")
    return {"message": "Live class deleted successfully"}

# Exam Category Management
@router.post("/exam-categories", response_model=ExamCategory)
async def create_exam_category(
    name: str,
    icon: str,
    category: str,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Create a new exam category."""
    category_data = {
        "name": name,
        "icon": icon,
        "category": category,
        "enrolled": 0,
        "tests": 0
    }
    
    result = await db.exam_categories.insert_one(category_data)
    category_data["_id"] = result.inserted_id
    return ExamCategory(**category_data)

@router.put("/exam-categories/{category_id}", response_model=ExamCategory)
async def update_exam_category(
    category_id: str,
    name: Optional[str] = None,
    icon: Optional[str] = None,
    category: Optional[str] = None,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Update an exam category."""
    update_data = {}
    if name is not None:
        update_data["name"] = name
    if icon is not None:
        update_data["icon"] = icon
    if category is not None:
        update_data["category"] = category
    
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    
    result = await db.exam_categories.update_one(
        {"_id": ObjectId(category_id)},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Category not found")
    
    category = await db.exam_categories.find_one({"_id": ObjectId(category_id)})
    return ExamCategory(**category)

@router.delete("/exam-categories/{category_id}")
async def delete_exam_category(
    category_id: str,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Delete an exam category."""
    result = await db.exam_categories.delete_one({"_id": ObjectId(category_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"message": "Category deleted successfully"}

# User Management
@router.get("/users")
async def get_all_users(
    limit: int = 50,
    skip: int = 0,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Get all users for admin."""
    users = await db.users.find().skip(skip).limit(limit).to_list(limit)
    return [
        UserResponse(
            id=str(user["_id"]),
            email=user["email"],
            full_name=user["full_name"],
            phone=user.get("phone"),
            avatar=user.get("avatar"),
            created_at=user["created_at"],
            last_login=user.get("last_login"),
            is_admin=user.get("is_admin", False)
        ) for user in users
    ]

@router.put("/users/{user_id}/admin")
async def toggle_admin_status(
    user_id: str,
    is_admin: bool,
    admin_user_id: str = Depends(get_current_admin_user)
):
    """Toggle admin status for a user."""
    result = await db.users.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"is_admin": is_admin}}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {"message": f"User admin status updated to {is_admin}"}

# Dashboard Stats
@router.get("/stats")
async def get_admin_stats(admin_user_id: str = Depends(get_current_admin_user)):
    """Get admin dashboard statistics."""
    total_users = await db.users.count_documents({})
    total_courses = await db.courses.count_documents({})
    total_test_series = await db.test_series.count_documents({})
    total_questions = await db.questions.count_documents({})
    total_live_classes = await db.live_classes.count_documents({})
    total_enrollments = await db.enrollments.count_documents({})
    total_test_sessions = await db.test_sessions.count_documents({"completed_at": {"$exists": True}})
    
    return {
        "total_users": total_users,
        "total_courses": total_courses,
        "total_test_series": total_test_series,
        "total_questions": total_questions,
        "total_live_classes": total_live_classes,
        "total_enrollments": total_enrollments,
        "total_test_sessions": total_test_sessions
    }