import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

// Create axios instance
const apiClient = axios.create({
  baseURL: API,
  timeout: 10000,
});

// Add token to requests
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('testbook_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// API functions
export const api = {
  // Courses
  getCourses: async (params = {}) => {
    const response = await apiClient.get('/courses', { params });
    return response.data;
  },

  getCourse: async (courseId) => {
    const response = await apiClient.get(`/courses/${courseId}`);
    return response.data;
  },

  enrollCourse: async (courseId) => {
    const response = await apiClient.post(`/courses/${courseId}/enroll`);
    return response.data;
  },

  getEnrolledCourses: async () => {
    const response = await apiClient.get('/courses/user/enrolled');
    return response.data;
  },

  // Exam Categories
  getExamCategories: async () => {
    const response = await apiClient.get('/exam-categories');
    return response.data;
  },

  getCoursesByCategory: async (category) => {
    const response = await apiClient.get(`/exam-categories/${category}/courses`);
    return response.data;
  },

  // Test Series
  getTestSeries: async (params = {}) => {
    const response = await apiClient.get('/test-series', { params });
    return response.data;
  },

  getTestSeriesDetail: async (testSeriesId) => {
    const response = await apiClient.get(`/test-series/${testSeriesId}`);
    return response.data;
  },

  startTest: async (testSeriesId) => {
    const response = await apiClient.post(`/test-series/${testSeriesId}/start`);
    return response.data;
  },

  submitTest: async (sessionId, answers, timeSpent) => {
    const response = await apiClient.post(`/test-series/sessions/${sessionId}/submit`, {
      answers,
      time_spent: timeSpent
    });
    return response.data;
  },

  getUserTestResults: async () => {
    const response = await apiClient.get('/test-series/user/results');
    return response.data;
  },

  // Live Classes
  getLiveClasses: async (params = {}) => {
    const response = await apiClient.get('/live-classes', { params });
    return response.data;
  },

  joinLiveClass: async (classId) => {
    const response = await apiClient.post(`/live-classes/${classId}/join`);
    return response.data;
  },

  // Dashboard
  getDashboard: async () => {
    const response = await apiClient.get('/dashboard');
    return response.data;
  },

  // User Profile
  getProfile: async () => {
    const response = await apiClient.get('/auth/profile');
    return response.data;
  }
};

export default api;