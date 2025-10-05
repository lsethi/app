// Mock data for Testbook clone

export const examCategories = [
  {
    id: 1,
    name: "Delhi Police Head Constable",
    icon: "🛡️",
    category: "police",
    enrolled: 45000,
    tests: 120
  },
  {
    id: 2,
    name: "SSC GD Constable",
    icon: "🛡️",
    category: "ssc",
    enrolled: 98000,
    tests: 150
  },
  {
    id: 3,
    name: "SSC MTS",
    icon: "📋",
    category: "ssc",
    enrolled: 76000,
    tests: 90
  },
  {
    id: 4,
    name: "SSC Head Constable AWO Traffic",
    icon: "🚦",
    category: "ssc",
    enrolled: 34000,
    tests: 85
  },
  {
    id: 5,
    name: "SSC CPO",
    icon: "👮",
    category: "ssc",
    enrolled: 67000,
    tests: 110
  },
  {
    id: 6,
    name: "Delhi Police Driver",
    icon: "🚗",
    category: "police",
    enrolled: 23000,
    tests: 65
  },
  {
    id: 7,
    name: "Delhi Police MTS",
    icon: "🛡️",
    category: "police",
    enrolled: 45000,
    tests: 95
  },
  {
    id: 8,
    name: "SSC Stenographer",
    icon: "⌨️",
    category: "ssc",
    enrolled: 34000,
    tests: 75
  }
];

export const courses = [
  {
    id: 1,
    title: "SSC GD Complete Course",
    instructor: "Rakesh Yadav",
    duration: "6 months",
    price: 2999,
    originalPrice: 4999,
    rating: 4.8,
    students: 98000,
    lectures: 180,
    category: "ssc",
    thumbnail: "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=400&h=250&fit=crop",
    description: "Complete preparation course for SSC GD Constable exam with video lectures, notes, and mock tests."
  },
  {
    id: 2,
    title: "Delhi Police Head Constable Masterclass",
    instructor: "Ankit Avasthi",
    duration: "4 months",
    price: 3499,
    originalPrice: 5999,
    rating: 4.9,
    students: 45000,
    lectures: 220,
    category: "police",
    thumbnail: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=250&fit=crop",
    description: "Comprehensive course for Delhi Police Head Constable with expert guidance and practice tests."
  },
  {
    id: 3,
    title: "SSC MTS Foundation Course",
    instructor: "Neetu Singh",
    duration: "3 months",
    price: 1999,
    originalPrice: 3499,
    rating: 4.7,
    students: 76000,
    lectures: 150,
    category: "ssc",
    thumbnail: "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=400&h=250&fit=crop",
    description: "Foundation course for SSC MTS exam covering all subjects with detailed explanations."
  }
];

export const testSeries = [
  {
    id: 1,
    title: "SSC GD Mock Test Series",
    tests: 50,
    duration: "3 hours each",
    price: 999,
    originalPrice: 1999,
    attempts: 242000,
    category: "ssc",
    difficulty: "Moderate",
    questions: 100
  },
  {
    id: 2,
    title: "Delhi Police Complete Test Series",
    tests: 75,
    duration: "2.5 hours each",
    price: 1299,
    originalPrice: 2499,
    attempts: 156000,
    category: "police",
    difficulty: "Hard",
    questions: 120
  },
  {
    id: 3,
    title: "SSC MTS Practice Tests",
    tests: 40,
    duration: "2 hours each",
    price: 799,
    originalPrice: 1499,
    attempts: 89000,
    category: "ssc",
    difficulty: "Easy",
    questions: 80
  }
];

export const liveClasses = [
  {
    id: 1,
    title: "SSC GD Mathematics - Algebra Concepts",
    instructor: "Rakesh Yadav",
    date: "2025-01-06",
    time: "10:00 AM",
    duration: "2 hours",
    enrolled: 5600,
    isFree: true,
    category: "ssc"
  },
  {
    id: 2,
    title: "Delhi Police Current Affairs",
    instructor: "Ankit Avasthi",
    date: "2025-01-06",
    time: "4:00 PM",
    duration: "1.5 hours",
    enrolled: 3400,
    isFree: false,
    category: "police"
  },
  {
    id: 3,
    title: "English Grammar for SSC",
    instructor: "Neetu Singh",
    date: "2025-01-07",
    time: "6:00 PM",
    duration: "2 hours",
    enrolled: 7800,
    isFree: true,
    category: "ssc"
  }
];

export const mockQuestions = [
  {
    id: 1,
    question: "What is the capital of India?",
    options: ["Mumbai", "New Delhi", "Kolkata", "Chennai"],
    correctAnswer: 1,
    explanation: "New Delhi is the capital of India.",
    subject: "General Knowledge",
    difficulty: "Easy"
  },
  {
    id: 2,
    question: "If 25% of a number is 50, what is the number?",
    options: ["200", "150", "250", "300"],
    correctAnswer: 0,
    explanation: "25% of 200 = (25/100) × 200 = 50",
    subject: "Mathematics",
    difficulty: "Medium"
  },
  {
    id: 3,
    question: "Who wrote 'Gitanjali'?",
    options: ["Rabindranath Tagore", "Sarojini Naidu", "Bankim Chandra", "Kavi Pradeep"],
    correctAnswer: 0,
    explanation: "Rabindranath Tagore wrote Gitanjali and won the Nobel Prize for Literature.",
    subject: "Literature",
    difficulty: "Medium"
  }
];

export const userStats = {
  registeredStudents: "7.6+ Crore",
  studentSelections: "4+ Lacs",
  testsAttempted: "242+ Crore",
  classesAttended: "5.5+ Crore"
};

export const navigationItems = [
  {
    name: "Exams",
    href: "/exams",
    hasDropdown: true,
    dropdownItems: [
      { name: "SSC", href: "/exams/ssc" },
      { name: "Banking", href: "/exams/banking" },
      { name: "Railways", href: "/exams/railways" },
      { name: "Defence", href: "/exams/defence" },
      { name: "Police", href: "/exams/police" },
      { name: "UPSC", href: "/exams/upsc" }
    ]
  },
  {
    name: "SuperCoaching",
    href: "/super-coaching"
  },
  {
    name: "Test Series",
    href: "/test-series"
  },
  {
    name: "Skill Academy",
    href: "/skill-academy"
  },
  {
    name: "Pass",
    href: "/pass",
    hasDropdown: true,
    dropdownItems: [
      { name: "Pass Basic", href: "/pass/basic" },
      { name: "Pass Pro", href: "/pass/pro" },
      { name: "Pass Premium", href: "/pass/premium" }
    ]
  },
  {
    name: "More",
    href: "#",
    hasDropdown: true,
    dropdownItems: [
      { name: "Current Affairs", href: "/current-affairs" },
      { name: "Previous Year Papers", href: "/previous-papers" },
      { name: "Free Live Classes", href: "/free-classes" },
      { name: "Study Notes", href: "/study-notes" }
    ]
  }
];