import React from 'react';
import { Link } from 'react-router-dom';
import { Facebook, Twitter, Youtube, Instagram, Mail, Phone, MapPin } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="bg-gray-900 text-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          {/* Company Info */}
          <div>
            <div className="text-2xl font-bold text-teal-400 mb-4">testbook</div>
            <p className="text-gray-400 mb-4">
              India's #1 learning platform for government exam preparation with over 7.6 crore registered students.
            </p>
            <div className="flex space-x-4">
              <a href="#" className="text-gray-400 hover:text-teal-400 transition-colors">
                <Facebook className="h-5 w-5" />
              </a>
              <a href="#" className="text-gray-400 hover:text-teal-400 transition-colors">
                <Twitter className="h-5 w-5" />
              </a>
              <a href="#" className="text-gray-400 hover:text-teal-400 transition-colors">
                <Youtube className="h-5 w-5" />
              </a>
              <a href="#" className="text-gray-400 hover:text-teal-400 transition-colors">
                <Instagram className="h-5 w-5" />
              </a>
            </div>
          </div>

          {/* Exams */}
          <div>
            <h3 className="font-semibold text-lg mb-4">Popular Exams</h3>
            <ul className="space-y-2">
              <li>
                <Link to="/exams/ssc" className="text-gray-400 hover:text-teal-400 transition-colors">
                  SSC
                </Link>
              </li>
              <li>
                <Link to="/exams/banking" className="text-gray-400 hover:text-teal-400 transition-colors">
                  Banking
                </Link>
              </li>
              <li>
                <Link to="/exams/railways" className="text-gray-400 hover:text-teal-400 transition-colors">
                  Railways
                </Link>
              </li>
              <li>
                <Link to="/exams/defence" className="text-gray-400 hover:text-teal-400 transition-colors">
                  Defence
                </Link>
              </li>
              <li>
                <Link to="/exams/police" className="text-gray-400 hover:text-teal-400 transition-colors">
                  Police
                </Link>
              </li>
              <li>
                <Link to="/exams/upsc" className="text-gray-400 hover:text-teal-400 transition-colors">
                  UPSC
                </Link>
              </li>
            </ul>
          </div>

          {/* Quick Links */}
          <div>
            <h3 className="font-semibold text-lg mb-4">Quick Links</h3>
            <ul className="space-y-2">
              <li>
                <Link to="/super-coaching" className="text-gray-400 hover:text-teal-400 transition-colors">
                  SuperCoaching
                </Link>
              </li>
              <li>
                <Link to="/test-series" className="text-gray-400 hover:text-teal-400 transition-colors">
                  Test Series
                </Link>
              </li>
              <li>
                <Link to="/free-classes" className="text-gray-400 hover:text-teal-400 transition-colors">
                  Free Live Classes
                </Link>
              </li>
              <li>
                <Link to="/previous-papers" className="text-gray-400 hover:text-teal-400 transition-colors">
                  Previous Year Papers
                </Link>
              </li>
              <li>
                <Link to="/current-affairs" className="text-gray-400 hover:text-teal-400 transition-colors">
                  Current Affairs
                </Link>
              </li>
              <li>
                <Link to="/study-notes" className="text-gray-400 hover:text-teal-400 transition-colors">
                  Study Notes
                </Link>
              </li>
            </ul>
          </div>

          {/* Contact Info */}
          <div>
            <h3 className="font-semibold text-lg mb-4">Contact Us</h3>
            <div className="space-y-3">
              <div className="flex items-center">
                <Mail className="h-4 w-4 mr-2 text-teal-400" />
                <span className="text-gray-400">support@testbook.com</span>
              </div>
              <div className="flex items-center">
                <Phone className="h-4 w-4 mr-2 text-teal-400" />
                <span className="text-gray-400">+91 8448-888-888</span>
              </div>
              <div className="flex items-start">
                <MapPin className="h-4 w-4 mr-2 mt-1 text-teal-400 flex-shrink-0" />
                <span className="text-gray-400">
                  Testbook Edu Solutions Pvt. Ltd.<br />
                  New Delhi, India
                </span>
              </div>
            </div>
          </div>
        </div>

        {/* App Download */}
        <div className="border-t border-gray-800 mt-8 pt-8">
          <div className="flex flex-col md:flex-row items-center justify-between">
            <div className="mb-4 md:mb-0">
              <h4 className="font-semibold text-lg mb-2">Download the Testbook App</h4>
              <p className="text-gray-400">Get access to all courses and mock tests on your mobile</p>
            </div>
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

        {/* Bottom Bar */}
        <div className="border-t border-gray-800 mt-8 pt-6">
          <div className="flex flex-col md:flex-row items-center justify-between">
            <p className="text-gray-400 text-sm mb-4 md:mb-0">
              © 2025 Testbook Edu Solutions Pvt. Ltd. All rights reserved.
            </p>
            <div className="flex space-x-6 text-sm">
              <Link to="/privacy" className="text-gray-400 hover:text-teal-400 transition-colors">
                Privacy Policy
              </Link>
              <Link to="/terms" className="text-gray-400 hover:text-teal-400 transition-colors">
                Terms of Service
              </Link>
              <Link to="/refund" className="text-gray-400 hover:text-teal-400 transition-colors">
                Refund Policy
              </Link>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;