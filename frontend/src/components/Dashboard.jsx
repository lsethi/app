import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Badge } from './ui/badge';
import { 
  User, 
  BookOpen, 
  Award, 
  Clock, 
  TrendingUp,
  Calendar,
  Play,
  ChevronRight
} from 'lucide-react';
import { useAuth } from '../contexts/AuthContext';
import { api } from '../services/api';

const Dashboard = () => {
  const { user } = useAuth();
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadDashboard = async () => {
      try {
        const data = await api.getDashboard();
        setDashboardData(data);
      } catch (error) {
        console.error('Failed to load dashboard:', error);
      } finally {
        setLoading(false);
      }
    };

    loadDashboard();
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-teal-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading your dashboard...</p>
        </div>
      </div>
    );
  }

  const stats = [
    {
      icon: BookOpen,
      label: "Enrolled Courses",
      value: dashboardData?.stats?.total_courses || 0,
      color: "bg-blue-100 text-blue-600"
    },
    {
      icon: Award,
      label: "Tests Taken",
      value: dashboardData?.stats?.total_tests || 0,
      color: "bg-green-100 text-green-600"
    },
    {
      icon: TrendingUp,
      label: "Average Score",
      value: `${dashboardData?.stats?.average_score || 0}%`,
      color: "bg-yellow-100 text-yellow-600"
    }
  ];

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">
            Welcome back, {user?.full_name}!
          </h1>
          <p className="text-gray-600 mt-2">
            Here's your learning progress and upcoming activities.
          </p>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          {stats.map((stat, index) => {
            const Icon = stat.icon;
            return (
              <Card key={index}>
                <CardContent className="p-6">
                  <div className="flex items-center">
                    <div className={`p-3 rounded-full ${stat.color} mr-4`}>
                      <Icon className="h-6 w-6" />
                    </div>
                    <div>
                      <p className="text-sm font-medium text-gray-600">{stat.label}</p>
                      <p className="text-2xl font-bold text-gray-900">{stat.value}</p>
                    </div>
                  </div>
                </CardContent>
              </Card>
            );
          })}
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Enrolled Courses */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center justify-between">
                My Courses
                <Link to="/my-courses">
                  <Button variant="ghost" size="sm">
                    View All <ChevronRight className="h-4 w-4 ml-1" />
                  </Button>
                </Link>
              </CardTitle>
            </CardHeader>
            <CardContent>
              {dashboardData?.enrolled_courses?.length > 0 ? (
                <div className="space-y-4">
                  {dashboardData.enrolled_courses.slice(0, 3).map((course) => (
                    <div key={course.course_id} className="flex items-center space-x-4">
                      <img
                        src={course.thumbnail}
                        alt={course.title}
                        className="w-16 h-16 rounded-lg object-cover"
                      />
                      <div className="flex-1">
                        <h4 className="font-semibold text-gray-900">{course.title}</h4>
                        <p className="text-sm text-gray-600">By {course.instructor}</p>
                        <div className="mt-2">
                          <div className="flex items-center justify-between text-sm">
                            <span className="text-gray-600">Progress</span>
                            <span className="font-medium">{course.progress}%</span>
                          </div>
                          <div className="w-full bg-gray-200 rounded-full h-2 mt-1">
                            <div
                              className="bg-teal-600 h-2 rounded-full"
                              style={{ width: `${course.progress}%` }}
                            ></div>
                          </div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="text-center py-8">
                  <BookOpen className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                  <p className="text-gray-600">No enrolled courses yet</p>
                  <Link to="/courses">
                    <Button className="mt-4 bg-teal-600 hover:bg-teal-700">
                      Browse Courses
                    </Button>
                  </Link>
                </div>
              )}
            </CardContent>
          </Card>

          {/* Recent Test Results */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center justify-between">
                Recent Test Results
                <Link to="/test-results">
                  <Button variant="ghost" size="sm">
                    View All <ChevronRight className="h-4 w-4 ml-1" />
                  </Button>
                </Link>
              </CardTitle>
            </CardHeader>
            <CardContent>
              {dashboardData?.recent_test_results?.length > 0 ? (
                <div className="space-y-4">
                  {dashboardData.recent_test_results.map((result, index) => (
                    <div key={index} className="flex items-center justify-between">
                      <div>
                        <h4 className="font-semibold text-gray-900">{result.test_title}</h4>
                        <p className="text-sm text-gray-600">
                          {new Date(result.completed_at).toLocaleDateString()}
                        </p>
                      </div>
                      <div className="text-right">
                        <Badge 
                          variant={result.percentage >= 80 ? "default" : result.percentage >= 60 ? "secondary" : "destructive"}
                          className={
                            result.percentage >= 80 
                              ? "bg-green-100 text-green-800" 
                              : result.percentage >= 60 
                              ? "bg-yellow-100 text-yellow-800" 
                              : "bg-red-100 text-red-800"
                          }
                        >
                          {result.percentage}%
                        </Badge>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="text-center py-8">
                  <Award className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                  <p className="text-gray-600">No test results yet</p>
                  <Link to="/test-series">
                    <Button className="mt-4 bg-teal-600 hover:bg-teal-700">
                      Take a Test
                    </Button>
                  </Link>
                </div>
              )}
            </CardContent>
          </Card>
        </div>

        {/* Upcoming Live Classes */}
        <Card className="mt-8">
          <CardHeader>
            <CardTitle className="flex items-center justify-between">
              Upcoming Live Classes
              <Link to="/live-classes">
                <Button variant="ghost" size="sm">
                  View All <ChevronRight className="h-4 w-4 ml-1" />
                </Button>
              </Link>
            </CardTitle>
          </CardHeader>
          <CardContent>
            {dashboardData?.upcoming_classes?.length > 0 ? (
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {dashboardData.upcoming_classes.map((liveClass) => (
                  <Card key={liveClass.id} className="border">
                    <CardContent className="p-4">
                      <div className="flex items-center justify-between mb-2">
                        <Badge variant={liveClass.is_free ? "default" : "secondary"} className="bg-red-100 text-red-700">
                          {liveClass.is_free ? "FREE" : "PAID"}
                        </Badge>
                        <span className="text-sm text-gray-600">{liveClass.category.toUpperCase()}</span>
                      </div>
                      <h4 className="font-semibold text-gray-900 mb-2">{liveClass.title}</h4>
                      <p className="text-sm text-gray-600 mb-2">By {liveClass.instructor}</p>
                      <div className="text-sm text-gray-600 mb-3">
                        <div className="flex items-center justify-between">
                          <span>Date:</span>
                          <span>{new Date(liveClass.date).toLocaleDateString()}</span>
                        </div>
                        <div className="flex items-center justify-between">
                          <span>Time:</span>
                          <span>{liveClass.time}</span>
                        </div>
                      </div>
                      <Button size="sm" className="w-full bg-teal-600 hover:bg-teal-700">
                        <Play className="h-4 w-4 mr-2" />
                        Join Class
                      </Button>
                    </CardContent>
                  </Card>
                ))}
              </div>
            ) : (
              <div className="text-center py-8">
                <Calendar className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                <p className="text-gray-600">No upcoming classes</p>
              </div>
            )}
          </CardContent>
        </Card>
      </div>
    </div>
  );
};

export default Dashboard;