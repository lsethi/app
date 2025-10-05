#!/usr/bin/env python3
"""
Comprehensive Backend API Testing for Testbook Clone
Tests all major API endpoints including authentication, courses, test series, and live classes.
"""

import requests
import json
import sys
from datetime import datetime

# Get the backend URL from frontend .env
BACKEND_URL = "https://testbook-clone-2.preview.emergentagent.com/api"

class TestbookAPITester:
    def __init__(self):
        self.base_url = BACKEND_URL
        self.session = requests.Session()
        self.access_token = None
        self.test_user_data = {
            "email": "john.doe@testbook.com",
            "password": "SecurePass123!",
            "full_name": "John Doe",
            "phone": "+91-9876543210"
        }
        self.results = {
            "passed": 0,
            "failed": 0,
            "errors": []
        }
    
    def log_result(self, test_name, success, message="", response_data=None):
        """Log test results"""
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status}: {test_name}")
        if message:
            print(f"   {message}")
        if response_data and not success:
            print(f"   Response: {response_data}")
        
        if success:
            self.results["passed"] += 1
        else:
            self.results["failed"] += 1
            self.results["errors"].append(f"{test_name}: {message}")
        print()
    
    def test_api_health(self):
        """Test basic API health check"""
        print("🔍 Testing API Health Check...")
        try:
            response = self.session.get(f"{self.base_url}/")
            if response.status_code == 200:
                data = response.json()
                if "message" in data and "Testbook Clone API" in data["message"]:
                    self.log_result("API Health Check", True, f"API is running: {data['message']}")
                    return True
                else:
                    self.log_result("API Health Check", False, f"Unexpected response format: {data}")
            else:
                self.log_result("API Health Check", False, f"Status code: {response.status_code}, Response: {response.text}")
        except Exception as e:
            self.log_result("API Health Check", False, f"Connection error: {str(e)}")
        return False
    
    def test_user_registration(self):
        """Test user registration endpoint"""
        print("🔍 Testing User Registration...")
        try:
            response = self.session.post(
                f"{self.base_url}/auth/register",
                json=self.test_user_data
            )
            
            if response.status_code == 200:
                data = response.json()
                if "access_token" in data and "user" in data:
                    self.access_token = data["access_token"]
                    user_info = data["user"]
                    if user_info["email"] == self.test_user_data["email"]:
                        self.log_result("User Registration", True, f"User registered successfully: {user_info['full_name']}")
                        return True
                    else:
                        self.log_result("User Registration", False, "User data mismatch", data)
                else:
                    self.log_result("User Registration", False, "Missing access_token or user in response", data)
            elif response.status_code == 400:
                # User might already exist, try to login instead
                print("   User already exists, will test login instead")
                return self.test_user_login()
            else:
                self.log_result("User Registration", False, f"Status code: {response.status_code}", response.text)
        except Exception as e:
            self.log_result("User Registration", False, f"Request error: {str(e)}")
        return False
    
    def test_user_login(self):
        """Test user login endpoint"""
        print("🔍 Testing User Login...")
        try:
            login_data = {
                "email": self.test_user_data["email"],
                "password": self.test_user_data["password"]
            }
            response = self.session.post(
                f"{self.base_url}/auth/login",
                json=login_data
            )
            
            if response.status_code == 200:
                data = response.json()
                if "access_token" in data and "user" in data:
                    self.access_token = data["access_token"]
                    user_info = data["user"]
                    self.log_result("User Login", True, f"Login successful: {user_info['full_name']}")
                    return True
                else:
                    self.log_result("User Login", False, "Missing access_token or user in response", data)
            else:
                self.log_result("User Login", False, f"Status code: {response.status_code}", response.text)
        except Exception as e:
            self.log_result("User Login", False, f"Request error: {str(e)}")
        return False
    
    def test_protected_profile(self):
        """Test protected profile endpoint"""
        print("🔍 Testing Protected Profile Endpoint...")
        if not self.access_token:
            self.log_result("Protected Profile", False, "No access token available")
            return False
        
        try:
            headers = {"Authorization": f"Bearer {self.access_token}"}
            response = self.session.get(
                f"{self.base_url}/auth/profile",
                headers=headers
            )
            
            if response.status_code == 200:
                data = response.json()
                if "email" in data and data["email"] == self.test_user_data["email"]:
                    self.log_result("Protected Profile", True, f"Profile retrieved: {data['full_name']}")
                    return True
                else:
                    self.log_result("Protected Profile", False, "Profile data mismatch", data)
            else:
                self.log_result("Protected Profile", False, f"Status code: {response.status_code}", response.text)
        except Exception as e:
            self.log_result("Protected Profile", False, f"Request error: {str(e)}")
        return False
    
    def test_get_courses(self):
        """Test get courses endpoint"""
        print("🔍 Testing Get Courses...")
        try:
            response = self.session.get(f"{self.base_url}/courses/")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    if len(data) > 0:
                        course = data[0]
                        required_fields = ["title", "instructor", "price", "category"]
                        if all(field in course for field in required_fields):
                            self.log_result("Get Courses", True, f"Retrieved {len(data)} courses")
                            return True
                        else:
                            self.log_result("Get Courses", False, "Missing required fields in course data", course)
                    else:
                        self.log_result("Get Courses", True, "No courses found (empty database)")
                        return True
                else:
                    self.log_result("Get Courses", False, "Response is not a list", data)
            else:
                self.log_result("Get Courses", False, f"Status code: {response.status_code}", response.text)
        except Exception as e:
            self.log_result("Get Courses", False, f"Request error: {str(e)}")
        return False
    
    def test_get_exam_categories(self):
        """Test get exam categories endpoint"""
        print("🔍 Testing Get Exam Categories...")
        try:
            response = self.session.get(f"{self.base_url}/exam-categories/")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    if len(data) > 0:
                        category = data[0]
                        required_fields = ["name", "category", "enrolled", "tests"]
                        if all(field in category for field in required_fields):
                            self.log_result("Get Exam Categories", True, f"Retrieved {len(data)} exam categories")
                            return True
                        else:
                            self.log_result("Get Exam Categories", False, "Missing required fields in category data", category)
                    else:
                        self.log_result("Get Exam Categories", True, "No exam categories found (empty database)")
                        return True
                else:
                    self.log_result("Get Exam Categories", False, "Response is not a list", data)
            else:
                self.log_result("Get Exam Categories", False, f"Status code: {response.status_code}", response.text)
        except Exception as e:
            self.log_result("Get Exam Categories", False, f"Request error: {str(e)}")
        return False
    
    def test_get_test_series(self):
        """Test get test series endpoint"""
        print("🔍 Testing Get Test Series...")
        try:
            response = self.session.get(f"{self.base_url}/test-series/")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    if len(data) > 0:
                        test_series = data[0]
                        required_fields = ["title", "tests", "duration", "price", "category"]
                        if all(field in test_series for field in required_fields):
                            self.log_result("Get Test Series", True, f"Retrieved {len(data)} test series")
                            return True
                        else:
                            self.log_result("Get Test Series", False, "Missing required fields in test series data", test_series)
                    else:
                        self.log_result("Get Test Series", True, "No test series found (empty database)")
                        return True
                else:
                    self.log_result("Get Test Series", False, "Response is not a list", data)
            else:
                self.log_result("Get Test Series", False, f"Status code: {response.status_code}", response.text)
        except Exception as e:
            self.log_result("Get Test Series", False, f"Request error: {str(e)}")
        return False
    
    def test_get_live_classes(self):
        """Test get live classes endpoint"""
        print("🔍 Testing Get Live Classes...")
        try:
            response = self.session.get(f"{self.base_url}/live-classes/")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    if len(data) > 0:
                        live_class = data[0]
                        required_fields = ["title", "instructor", "date", "time", "category"]
                        if all(field in live_class for field in required_fields):
                            self.log_result("Get Live Classes", True, f"Retrieved {len(data)} live classes")
                            return True
                        else:
                            self.log_result("Get Live Classes", False, "Missing required fields in live class data", live_class)
                    else:
                        self.log_result("Get Live Classes", True, "No live classes found (empty database)")
                        return True
                else:
                    self.log_result("Get Live Classes", False, "Response is not a list", data)
            else:
                self.log_result("Get Live Classes", False, f"Status code: {response.status_code}", response.text)
        except Exception as e:
            self.log_result("Get Live Classes", False, f"Request error: {str(e)}")
        return False
    
    def test_database_initialization(self):
        """Test if database has been initialized with sample data"""
        print("🔍 Testing Database Initialization...")
        try:
            # Check if we have any data in the database
            endpoints_to_check = [
                ("/courses/", "courses"),
                ("/exam-categories/", "exam categories"),
                ("/test-series/", "test series"),
                ("/live-classes/", "live classes")
            ]
            
            empty_collections = []
            for endpoint, name in endpoints_to_check:
                response = self.session.get(f"{self.base_url}{endpoint}")
                if response.status_code == 200:
                    data = response.json()
                    if isinstance(data, list) and len(data) == 0:
                        empty_collections.append(name)
            
            if empty_collections:
                self.log_result("Database Initialization", False, 
                              f"Empty collections found: {', '.join(empty_collections)}. Database may need initialization.")
                return False
            else:
                self.log_result("Database Initialization", True, "Database appears to be initialized with sample data")
                return True
                
        except Exception as e:
            self.log_result("Database Initialization", False, f"Error checking database: {str(e)}")
        return False
    
    def run_all_tests(self):
        """Run all API tests"""
        print("🚀 Starting Testbook Clone Backend API Tests")
        print("=" * 60)
        print(f"Backend URL: {self.base_url}")
        print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        
        # Test sequence
        tests = [
            ("API Health Check", self.test_api_health),
            ("Database Initialization", self.test_database_initialization),
            ("User Registration", self.test_user_registration),
            ("Protected Profile Access", self.test_protected_profile),
            ("Get Courses", self.test_get_courses),
            ("Get Exam Categories", self.test_get_exam_categories),
            ("Get Test Series", self.test_get_test_series),
            ("Get Live Classes", self.test_get_live_classes),
        ]
        
        for test_name, test_func in tests:
            try:
                test_func()
            except Exception as e:
                self.log_result(test_name, False, f"Unexpected error: {str(e)}")
        
        # Print summary
        print("=" * 60)
        print("📊 TEST SUMMARY")
        print("=" * 60)
        print(f"✅ Passed: {self.results['passed']}")
        print(f"❌ Failed: {self.results['failed']}")
        print(f"📈 Success Rate: {(self.results['passed'] / (self.results['passed'] + self.results['failed']) * 100):.1f}%")
        
        if self.results['errors']:
            print("\n🚨 FAILED TESTS:")
            for error in self.results['errors']:
                print(f"   • {error}")
        
        print(f"\nTest completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        return self.results['failed'] == 0

if __name__ == "__main__":
    tester = TestbookAPITester()
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)