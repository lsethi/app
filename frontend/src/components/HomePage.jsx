import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Button } from './ui/button';
import { Card, CardContent } from './ui/card';
import { Badge } from './ui/badge';
import { Users, Award, BookOpen, Clock, ChevronRight, Play, Star } from 'lucide-react';
import { userStats } from '../data/mock';
import { api } from '../services/api';

const HomePage = () => {
  const [examCategories, setExamCategories] = useState([]);
  const [courses, setCourses] = useState([]);
  const [liveClasses, setLiveClasses] = useState([]);
  const [loading, setLoading] = useState(true);

  const stats = [
    {
      icon: Users,
      label: "Registered Students",
      value: userStats.registeredStudents,
      color: "bg-green-100 text-green-600"
    },
    {
      icon: Award,
      label: "Student Selections",
      value: userStats.studentSelections,
      color: "bg-yellow-100 text-yellow-600"
    },
    {
      icon: BookOpen,
      label: "Tests Attempted",
      value: userStats.testsAttempted,
      color: "bg-purple-100 text-purple-600"
    },
    {
      icon: Clock,
      label: "Classes Attended",
      value: userStats.classesAttended,
      color: "bg-blue-100 text-blue-600"
    }
  ];

  useEffect(() => {
    const loadData = async () => {
      try {
        const [categoriesData, coursesData, liveClassesData] = await Promise.all([
          api.getExamCategories(),
          api.getCourses({ limit: 3 }),
          api.getLiveClasses({ limit: 3 })
        ]);
        
        setExamCategories(categoriesData);
        setCourses(coursesData);
        setLiveClasses(liveClassesData);
      } catch (error) {
        console.error('Failed to load data:', error);
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, []);

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="bg-gradient-to-br from-teal-50 to-blue-50 py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div>
              <h1 className="text-5xl lg:text-6xl font-bold text-gray-900 mb-6">
                One Destination for{' '}
                <span className="text-teal-600">Complete</span>{' '}
                Exam Preparation
              </h1>
              <div className="flex items-center space-x-4 mb-8">
                <div className="flex items-center text-teal-600">
                  <Play className="h-5 w-5 mr-2" />
                  <span className="font-medium">Learn</span>
                </div>
                <ChevronRight className="h-5 w-5 text-gray-400" />
                <div className="flex items-center text-teal-600">
                  <BookOpen className="h-5 w-5 mr-2" />
                  <span className="font-medium">Practice</span>
                </div>
                <ChevronRight className="h-5 w-5 text-gray-400" />
                <div className="flex items-center text-teal-600">
                  <Award className="h-5 w-5 mr-2" />
                  <span className="font-medium">Improve</span>
                </div>
                <ChevronRight className="h-5 w-5 text-gray-400" />
                <div className="flex items-center text-teal-600">
                  <Users className="h-5 w-5 mr-2" />
                  <span className="font-medium">Succeed</span>
                </div>
              </div>
              <p className="text-xl text-gray-600 mb-8">
                Start your preparation for selections. For Free!
              </p>
              <div className="flex flex-col sm:flex-row gap-4">
                <Link to="/get-started">
                  <Button size="lg" className="bg-teal-600 hover:bg-teal-700 text-white px-8 py-3">
                    Get Started For Free
                  </Button>
                </Link>
                <div className="flex space-x-4">
                  <a href="#" className="block">
                    <img
                      src="https://upload.wikimedia.org/wikipedia/commons/7/78/Google_Play_Store_badge_EN.svg"
                      alt="Get it on Google Play"
                      className="h-12"
                    />
                  </a>
                  <a href="#" className="block">
                    <img
                      src="https://upload.wikimedia.org/wikipedia/commons/3/3c/Download_on_the_App_Store_Badge.svg"
                      alt="Download on the App Store"
                      className="h-12"
                    />
                  </a>
                </div>
              </div>
            </div>
            <div className="relative">
              <img
                src="https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=600&h=400&fit=crop"
                alt="Students studying"
                className="rounded-lg shadow-2xl w-full"
              />
              <div className="absolute -bottom-6 -left-6 bg-white p-4 rounded-lg shadow-lg">
                <div className="flex items-center space-x-2">
                  <div className="bg-green-100 p-2 rounded-full">
                    <Award className="h-6 w-6 text-green-600" />
                  </div>
                  <div>
                    <p className="font-semibold text-gray-900">4+ Lac</p>
                    <p className="text-sm text-gray-600">Selections</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="py-16 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-8">
            {stats.map((stat, index) => {
              const Icon = stat.icon;
              return (
                <Card key={index} className="text-center border-0 shadow-lg hover:shadow-xl transition-shadow duration-300">
                  <CardContent className="p-6">
                    <div className={`inline-flex p-3 rounded-full ${stat.color} mb-4`}>
                      <Icon className="h-8 w-8" />
                    </div>
                    <p className="text-sm font-medium text-gray-600 mb-2">{stat.label}</p>
                    <p className="text-2xl font-bold text-gray-900">{stat.value}</p>
                  </CardContent>
                </Card>
              );
            })}
          </div>
        </div>
      </section>

      {/* Exam Categories */}
      <section className="py-16 bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-12">
            <h2 className="text-3xl font-bold text-gray-900 mb-4">Popular Exam Categories</h2>
            <p className="text-xl text-gray-600">Choose from a wide range of competitive exams</p>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {examCategories.slice(0, 6).map((exam) => (
              <Card key={exam.id} className="hover:shadow-lg transition-shadow duration-300 cursor-pointer group">
                <CardContent className="p-6">
                  <div className="flex items-center justify-between mb-4">
                    <div className="flex items-center space-x-3">
                      <div className="bg-teal-100 p-2 rounded-full">
                        <span className="text-2xl">{exam.icon}</span>
                      </div>
                      <div>
                        <h3 className="font-semibold text-gray-900 group-hover:text-teal-600 transition-colors">
                          {exam.name}
                        </h3>
                        <p className="text-sm text-gray-600">{exam.enrolled.toLocaleString()} enrolled</p>
                      </div>
                    </div>
                    <ChevronRight className="h-5 w-5 text-gray-400 group-hover:text-teal-600 transition-colors" />
                  </div>
                  <div className="flex items-center justify-between text-sm text-gray-600">
                    <span>{exam.tests} tests available</span>
                    <Badge variant="secondary" className="bg-teal-100 text-teal-700">
                      {exam.category.toUpperCase()}
                    </Badge>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
          <div className="text-center mt-8">
            <Link to="/exams">
              <Button variant="outline" className="border-teal-600 text-teal-600 hover:bg-teal-600 hover:text-white">
                Explore all exams
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* SuperCoaching Section */}
      <section className="py-16 bg-gradient-to-r from-pink-50 to-purple-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-12">
            <div className="inline-flex items-center space-x-2 mb-4">
              <span className="text-3xl font-bold text-pink-600">Super</span>
              <span className="text-3xl font-bold text-gray-900">coaching</span>
            </div>
            <p className="text-xl text-gray-600 mb-2">
              with India's Super Teachers{' '}  
              <span className="font-bold text-gray-900">Crack any government exam</span>
            </p>
          </div>
          
          <div className="text-center">
            <Link to="/super-coaching">
              <Button size="lg" className="bg-pink-600 hover:bg-pink-700 text-white px-8 py-3">
                Explore SuperCoaching
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* Featured Courses */}
      <section className="py-16 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-12">
            <h2 className="text-3xl font-bold text-gray-900 mb-4">Featured Courses</h2>
            <p className="text-xl text-gray-600">Comprehensive courses designed by experts</p>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {courses.map((course) => (
              <Card key={course.id} className="hover:shadow-lg transition-shadow duration-300">
                <div className="relative">
                  <img
                    src={course.thumbnail}
                    alt={course.title}
                    className="w-full h-48 object-cover rounded-t-lg"
                  />
                  <div className="absolute top-4 right-4">
                    <Badge className="bg-yellow-100 text-yellow-800">
                      {course.rating} ⭐
                    </Badge>
                  </div>
                </div>
                <CardContent className="p-6">
                  <h3 className="font-semibold text-lg text-gray-900 mb-2">{course.title}</h3>
                  <p className="text-gray-600 mb-3">{course.instructor}</p>
                  <div className="flex items-center justify-between text-sm text-gray-600 mb-4">
                    <span>{course.duration}</span>
                    <span>{course.lectures} lectures</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <div className="flex items-center space-x-2">
                      <span className="text-lg font-bold text-teal-600">₹{course.price}</span>
                      <span className="text-sm text-gray-500 line-through">₹{course.originalPrice}</span>
                    </div>
                    <Link to={`/courses/${course.id}`}>
                      <Button size="sm" className="bg-teal-600 hover:bg-teal-700">
                        Enroll Now
                      </Button>
                    </Link>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Live Classes */}
      <section className="py-16 bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-12">
            <h2 className="text-3xl font-bold text-gray-900 mb-4">Upcoming Live Classes</h2>
            <p className="text-xl text-gray-600">Join live interactive sessions with expert teachers</p>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {liveClasses.map((liveClass) => (
              <Card key={liveClass.id} className="hover:shadow-lg transition-shadow duration-300">
                <CardContent className="p-6">
                  <div className="flex items-center justify-between mb-4">
                    <Badge variant={liveClass.isFree ? "default" : "secondary"} className="bg-red-100 text-red-700">
                      {liveClass.isFree ? "FREE" : "PAID"}
                    </Badge>
                    <span className="text-sm text-gray-600">{liveClass.category.toUpperCase()}</span>
                  </div>
                  <h3 className="font-semibold text-lg text-gray-900 mb-2">{liveClass.title}</h3>
                  <p className="text-gray-600 mb-3">By {liveClass.instructor}</p>
                  <div className="space-y-2 text-sm text-gray-600 mb-4">
                    <div className="flex items-center justify-between">
                      <span>Date:</span>
                      <span>{new Date(liveClass.date).toLocaleDateString()}</span>
                    </div>
                    <div className="flex items-center justify-between">
                      <span>Time:</span>
                      <span>{liveClass.time}</span>
                    </div>
                    <div className="flex items-center justify-between">
                      <span>Duration:</span>
                      <span>{liveClass.duration}</span>
                    </div>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-gray-600">{liveClass.enrolled} enrolled</span>
                    <Button size="sm" className="bg-teal-600 hover:bg-teal-700">
                      Join Class
                    </Button>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
};

export default HomePage;