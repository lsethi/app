# Testbook Clone - API Contracts & Integration Plan

## API Contracts

### Authentication Endpoints
```
POST /api/auth/register
Body: { email, password, fullName, phone }
Response: { user, token }

POST /api/auth/login  
Body: { email, password }
Response: { user, token }

GET /api/auth/profile
Headers: Authorization: Bearer <token>
Response: { user }
```

### User Management
```
GET /api/users/dashboard
Headers: Authorization: Bearer <token>
Response: { enrolledCourses, testResults, progress }

PUT /api/users/profile
Headers: Authorization: Bearer <token>
Body: { fullName, phone, avatar }
Response: { user }
```

### Courses Endpoints
```
GET /api/courses
Query: ?category=ssc&search=mathematics
Response: { courses[], total, page }

GET /api/courses/:id
Response: { course, lectures[], instructor }

POST /api/courses/:id/enroll
Headers: Authorization: Bearer <token>
Response: { enrollment, course }

GET /api/users/enrolled-courses
Headers: Authorization: Bearer <token>
Response: { enrolledCourses[] }
```

### Test Series Endpoints
```
GET /api/test-series
Query: ?category=police&difficulty=hard
Response: { testSeries[], total }

GET /api/test-series/:id
Response: { testSeries, tests[] }

POST /api/test-series/:id/start
Headers: Authorization: Bearer <token>
Response: { testSession, questions[] }

POST /api/test-sessions/:id/submit
Headers: Authorization: Bearer <token>
Body: { answers[] }
Response: { result, score, analysis }
```

### Exam Categories
```
GET /api/exam-categories
Response: { categories[] }

GET /api/exam-categories/:category/courses
Response: { courses[] }
```

### Live Classes
```
GET /api/live-classes
Query: ?upcoming=true&category=ssc
Response: { liveClasses[] }

POST /api/live-classes/:id/join
Headers: Authorization: Bearer <token>
Response: { joinUrl, classDetails }
```

## Mock Data Migration Plan

### Current Mock Data in `/frontend/src/data/mock.js`:
- `examCategories` → MongoDB collection: `exam_categories`
- `courses` → MongoDB collection: `courses`
- `testSeries` → MongoDB collection: `test_series`
- `liveClasses` → MongoDB collection: `live_classes`
- `mockQuestions` → MongoDB collection: `questions`

### New Collections to Add:
- `users` - User accounts and profiles
- `enrollments` - Course enrollments
- `test_sessions` - Test attempts and results
- `user_progress` - Learning progress tracking

## Frontend Integration Plan

### Components to Update:

1. **Header.jsx**
   - Replace localStorage auth check with API call
   - Update login/logout to use auth endpoints
   - Add real search functionality

2. **HomePage.jsx**
   - Replace mock data imports with API calls
   - Add course enrollment functionality
   - Connect live class joining

3. **New Components to Create**
   - `LoginPage.jsx` - Authentication forms
   - `Dashboard.jsx` - User dashboard
   - `CourseDetail.jsx` - Individual course pages
   - `TestTaking.jsx` - Mock test interface
   - `Profile.jsx` - User profile management

### State Management:
- Use React Context for user authentication
- Implement loading states for API calls
- Add error handling for failed requests

## Database Schema

### Users Collection
```javascript
{
  _id: ObjectId,
  email: String (unique),
  password: String (hashed),
  fullName: String,
  phone: String,
  avatar: String,
  createdAt: Date,
  lastLogin: Date
}
```

### Enrollments Collection
```javascript
{
  _id: ObjectId,
  userId: ObjectId,
  courseId: ObjectId,
  enrolledAt: Date,
  progress: Number (0-100),
  completedLectures: [ObjectId]
}
```

### Test Sessions Collection
```javascript
{
  _id: ObjectId,
  userId: ObjectId,
  testSeriesId: ObjectId,
  answers: [{ questionId: ObjectId, selectedAnswer: Number }],
  score: Number,
  totalQuestions: Number,
  timeSpent: Number,
  completedAt: Date
}
```

## Implementation Priority

1. **Phase 1**: Authentication system
2. **Phase 2**: Course management and enrollment
3. **Phase 3**: Test taking functionality
4. **Phase 4**: User dashboard and progress tracking
5. **Phase 5**: Live classes integration

## Security Considerations
- JWT token authentication
- Password hashing with bcrypt
- Input validation and sanitization
- Rate limiting on API endpoints
- CORS configuration for frontend domain