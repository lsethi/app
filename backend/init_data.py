import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

async def init_database():
    """Initialize database with mock data."""
    print("Initializing database with mock data...")
    
    # Clear existing data
    await db.exam_categories.delete_many({})
    await db.courses.delete_many({})
    await db.test_series.delete_many({})
    await db.live_classes.delete_many({})
    await db.questions.delete_many({})
    
    # Insert exam categories
    exam_categories = [
        {
            "name": "Delhi Police Head Constable",
            "icon": "🛡️",
            "category": "police",
            "enrolled": 45000,
            "tests": 120
        },
        {
            "name": "SSC GD Constable",
            "icon": "🛡️",
            "category": "ssc",
            "enrolled": 98000,
            "tests": 150
        },
        {
            "name": "SSC MTS",
            "icon": "📋",
            "category": "ssc",
            "enrolled": 76000,
            "tests": 90
        },
        {
            "name": "SSC Head Constable AWO Traffic",
            "icon": "🚦",
            "category": "ssc",
            "enrolled": 34000,
            "tests": 85
        },
        {
            "name": "SSC CPO",
            "icon": "👮",
            "category": "ssc",
            "enrolled": 67000,
            "tests": 110
        },
        {
            "name": "Delhi Police Driver",
            "icon": "🚗",
            "category": "police",
            "enrolled": 23000,
            "tests": 65
        },
        {
            "name": "Delhi Police MTS",
            "icon": "🛡️",
            "category": "police",
            "enrolled": 45000,
            "tests": 95
        },
        {
            "name": "SSC Stenographer",
            "icon": "⌨️",
            "category": "ssc",
            "enrolled": 34000,
            "tests": 75
        }
    ]
    await db.exam_categories.insert_many(exam_categories)
    print("✅ Exam categories inserted")
    
    # Insert courses
    courses = [
        {
            "title": "SSC GD Complete Course",
            "instructor": "Rakesh Yadav",
            "duration": "6 months",
            "price": 2999,
            "original_price": 4999,
            "rating": 4.8,
            "students": 98000,
            "lectures": 180,
            "category": "ssc",
            "thumbnail": "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=400&h=250&fit=crop",
            "description": "Complete preparation course for SSC GD Constable exam with video lectures, notes, and mock tests.",
            "created_at": datetime.utcnow(),
            "is_active": True
        },
        {
            "title": "Delhi Police Head Constable Masterclass",
            "instructor": "Ankit Avasthi",
            "duration": "4 months",
            "price": 3499,
            "original_price": 5999,
            "rating": 4.9,
            "students": 45000,
            "lectures": 220,
            "category": "police",
            "thumbnail": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=250&fit=crop",
            "description": "Comprehensive course for Delhi Police Head Constable with expert guidance and practice tests.",
            "created_at": datetime.utcnow(),
            "is_active": True
        },
        {
            "title": "SSC MTS Foundation Course",
            "instructor": "Neetu Singh",
            "duration": "3 months",
            "price": 1999,
            "original_price": 3499,
            "rating": 4.7,
            "students": 76000,
            "lectures": 150,
            "category": "ssc",
            "thumbnail": "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=400&h=250&fit=crop",
            "description": "Foundation course for SSC MTS exam covering all subjects with detailed explanations.",
            "created_at": datetime.utcnow(),
            "is_active": True
        }
    ]
    await db.courses.insert_many(courses)
    print("✅ Courses inserted")
    
    # Insert test series
    test_series = [
        {
            "title": "SSC GD Mock Test Series",
            "tests": 50,
            "duration": "3 hours each",
            "price": 999,
            "original_price": 1999,
            "attempts": 242000,
            "category": "ssc",
            "difficulty": "Moderate",
            "questions": 100
        },
        {
            "title": "Delhi Police Complete Test Series",
            "tests": 75,
            "duration": "2.5 hours each",
            "price": 1299,
            "original_price": 2499,
            "attempts": 156000,
            "category": "police",
            "difficulty": "Hard",
            "questions": 120
        },
        {
            "title": "SSC MTS Practice Tests",
            "tests": 40,
            "duration": "2 hours each",
            "price": 799,
            "original_price": 1499,
            "attempts": 89000,
            "category": "ssc",
            "difficulty": "Easy",
            "questions": 80
        }
    ]
    await db.test_series.insert_many(test_series)
    print("✅ Test series inserted")
    
    # Insert live classes
    live_classes = [
        {
            "title": "SSC GD Mathematics - Algebra Concepts",
            "instructor": "Rakesh Yadav",
            "date": "2025-01-06",
            "time": "10:00 AM",
            "duration": "2 hours",
            "enrolled": 5600,
            "is_free": True,
            "category": "ssc"
        },
        {
            "title": "Delhi Police Current Affairs",
            "instructor": "Ankit Avasthi",
            "date": "2025-01-06",
            "time": "4:00 PM",
            "duration": "1.5 hours",
            "enrolled": 3400,
            "is_free": False,
            "category": "police"
        },
        {
            "title": "English Grammar for SSC",
            "instructor": "Neetu Singh",
            "date": "2025-01-07",
            "time": "6:00 PM",
            "duration": "2 hours",
            "enrolled": 7800,
            "is_free": True,
            "category": "ssc"
        }
    ]
    await db.live_classes.insert_many(live_classes)
    print("✅ Live classes inserted")
    
    # Insert sample questions
    questions = [
        {
            "question": "What is the capital of India?",
            "options": ["Mumbai", "New Delhi", "Kolkata", "Chennai"],
            "correct_answer": 1,
            "explanation": "New Delhi is the capital of India.",
            "subject": "General Knowledge",
            "difficulty": "Easy"
        },
        {
            "question": "If 25% of a number is 50, what is the number?",
            "options": ["200", "150", "250", "300"],
            "correct_answer": 0,
            "explanation": "25% of 200 = (25/100) × 200 = 50",
            "subject": "Mathematics",
            "difficulty": "Medium"
        },
        {
            "question": "Who wrote 'Gitanjali'?",
            "options": ["Rabindranath Tagore", "Sarojini Naidu", "Bankim Chandra", "Kavi Pradeep"],
            "correct_answer": 0,
            "explanation": "Rabindranath Tagore wrote Gitanjali and won the Nobel Prize for Literature.",
            "subject": "Literature",
            "difficulty": "Medium"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["Venus", "Mars", "Jupiter", "Saturn"],
            "correct_answer": 1,
            "explanation": "Mars is known as the Red Planet due to its reddish appearance.",
            "subject": "Science",
            "difficulty": "Easy"
        },
        {
            "question": "What is the square root of 144?",
            "options": ["10", "11", "12", "13"],
            "correct_answer": 2,
            "explanation": "√144 = 12 because 12 × 12 = 144",
            "subject": "Mathematics",
            "difficulty": "Easy"
        }
    ]
    await db.questions.insert_many(questions)
    print("✅ Questions inserted")
    
    print("🎉 Database initialization completed successfully!")

if __name__ == "__main__":
    asyncio.run(init_database())