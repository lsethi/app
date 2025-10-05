from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from bson import ObjectId
from datetime import datetime

from models.test import TestSeries, Question, TestSession, SubmitAnswers
from utils.auth import get_current_user_id
from database import db

router = APIRouter(prefix="/test-series", tags=["test-series"])

@router.get("/", response_model=List[TestSeries])
async def get_test_series(
    category: Optional[str] = Query(None),
    difficulty: Optional[str] = Query(None),
    limit: int = Query(10, ge=1, le=100),
    skip: int = Query(0, ge=0)
):
    """Get all test series with optional filtering."""
    query = {}
    
    if category:
        query["category"] = category
    if difficulty:
        query["difficulty"] = difficulty
    
    test_series = await db.test_series.find(query).skip(skip).limit(limit).to_list(limit)
    return [TestSeries(**ts) for ts in test_series]

@router.get("/{test_series_id}", response_model=TestSeries)
async def get_test_series_detail(test_series_id: str):
    """Get a specific test series by ID."""
    try:
        test_series = await db.test_series.find_one({"_id": ObjectId(test_series_id)})
        if not test_series:
            raise HTTPException(status_code=404, detail="Test series not found")
        return TestSeries(**test_series)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{test_series_id}/start")
async def start_test(test_series_id: str, current_user_id: str = Depends(get_current_user_id)):
    """Start a new test session."""
    try:
        # Check if test series exists
        test_series = await db.test_series.find_one({"_id": ObjectId(test_series_id)})
        if not test_series:
            raise HTTPException(status_code=404, detail="Test series not found")
        
        # Get random questions for this test
        questions = await db.questions.aggregate([
            {"$sample": {"size": test_series["questions"]}}
        ]).to_list(test_series["questions"])
        
        if len(questions) < test_series["questions"]:
            raise HTTPException(status_code=400, detail="Not enough questions available for this test")
        
        # Create test session
        session_data = {
            "user_id": ObjectId(current_user_id),
            "test_series_id": ObjectId(test_series_id),
            "total_questions": len(questions),
            "started_at": datetime.utcnow()
        }
        
        result = await db.test_sessions.insert_one(session_data)
        
        # Return questions without correct answers
        test_questions = []
        for q in questions:
            test_questions.append({
                "id": str(q["_id"]),
                "question": q["question"],
                "options": q["options"],
                "subject": q["subject"],
                "difficulty": q["difficulty"]
            })
        
        return {
            "session_id": str(result.inserted_id),
            "test_series": TestSeries(**test_series).dict(),
            "questions": test_questions,
            "total_questions": len(questions),
            "duration": test_series["duration"]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/sessions/{session_id}/submit")
async def submit_test(
    session_id: str, 
    submission: SubmitAnswers, 
    current_user_id: str = Depends(get_current_user_id)
):
    """Submit test answers and get results."""
    try:
        # Get test session
        session = await db.test_sessions.find_one({"_id": ObjectId(session_id), "user_id": ObjectId(current_user_id)})
        if not session:
            raise HTTPException(status_code=404, detail="Test session not found")
        
        if session.get("completed_at"):
            raise HTTPException(status_code=400, detail="Test already submitted")
        
        # Calculate score
        correct_answers = 0
        detailed_results = []
        
        for answer in submission.answers:
            question = await db.questions.find_one({"_id": ObjectId(answer["question_id"])})
            if question:
                is_correct = question["correct_answer"] == answer["selected_answer"]
                if is_correct:
                    correct_answers += 1
                
                detailed_results.append({
                    "question_id": answer["question_id"],
                    "question": question["question"],
                    "options": question["options"],
                    "correct_answer": question["correct_answer"],
                    "selected_answer": answer["selected_answer"],
                    "is_correct": is_correct,
                    "explanation": question["explanation"]
                })
        
        score = (correct_answers / session["total_questions"]) * 100
        
        # Update test session
        await db.test_sessions.update_one(
            {"_id": ObjectId(session_id)},
            {
                "$set": {
                    "answers": submission.answers,
                    "score": score,
                    "time_spent": submission.time_spent,
                    "completed_at": datetime.utcnow()
                }
            }
        )
        
        # Update test series attempt count
        await db.test_series.update_one(
            {"_id": session["test_series_id"]},
            {"$inc": {"attempts": 1}}
        )
        
        return {
            "session_id": session_id,
            "score": score,
            "correct_answers": correct_answers,
            "total_questions": session["total_questions"],
            "time_spent": submission.time_spent,
            "percentage": round(score, 2),
            "detailed_results": detailed_results
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/user/results")
async def get_user_test_results(current_user_id: str = Depends(get_current_user_id)):
    """Get user's test results."""
    try:
        sessions = await db.test_sessions.find({
            "user_id": ObjectId(current_user_id),
            "completed_at": {"$exists": True}
        }).sort("completed_at", -1).to_list(100)
        
        results = []
        for session in sessions:
            test_series = await db.test_series.find_one({"_id": session["test_series_id"]})
            if test_series:
                results.append({
                    "session_id": str(session["_id"]),
                    "test_series": TestSeries(**test_series).dict(),
                    "score": session["score"],
                    "percentage": round(session["score"], 2),
                    "total_questions": session["total_questions"],
                    "time_spent": session.get("time_spent"),
                    "completed_at": session["completed_at"]
                })
        
        return {"test_results": results}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))