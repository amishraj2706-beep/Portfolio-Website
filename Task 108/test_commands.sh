#!/bin/bash

# API Testing Script
# This script contains curl commands to test the API

echo "================================"
echo "Job Portal API - Test Commands"
echo "================================"
echo ""

BASE_URL="http://localhost:8000"

echo "1. Health Check"
echo "================================"
echo "curl -X GET $BASE_URL/health"
echo ""
echo ""

echo "2. Register Job Seeker (Email Verification)"
echo "================================"
echo "curl -X POST $BASE_URL/api/auth/register \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{
echo '    \"email\": \"jobseeker@example.com\",
echo '    \"phone\": \"9876543210\",
echo '    \"password\": \"SecurePass123\",
echo '    \"full_name\": \"John Doe\",
echo '    \"role\": \"job_seeker\",
echo '    \"verify_via\": \"email\"
echo '  }'"
echo ""
echo ""

echo "3. Register Recruiter (Phone Verification)"
echo "================================"
echo "curl -X POST $BASE_URL/api/auth/register \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{
echo '    \"email\": \"recruiter@example.com\",
echo '    \"phone\": \"9123456789\",
echo '    \"password\": \"SecurePass456\",
echo '    \"full_name\": \"Jane Smith\",
echo '    \"role\": \"recruiter\",
echo '    \"verify_via\": \"phone\"
echo '  }'"
echo ""
echo ""

echo "4. Verify OTP (Email)"
echo "================================"
echo "curl -X POST $BASE_URL/api/auth/verify-otp \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{
echo '    \"email\": \"jobseeker@example.com\",
echo '    \"otp_code\": \"123456\"
echo '  }'"
echo ""
echo ""

echo "5. Verify OTP (Phone)"
echo "================================"
echo "curl -X POST $BASE_URL/api/auth/verify-otp \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{
echo '    \"phone\": \"9123456789\",
echo '    \"otp_code\": \"123456\"
echo '  }'"
echo ""
echo ""

echo "6. Resend OTP (Email)"
echo "================================"
echo "curl -X POST $BASE_URL/api/auth/resend-otp \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{
echo '    \"email\": \"jobseeker@example.com\"
echo '  }'"
echo ""
echo ""

echo "7. Resend OTP (Phone)"
echo "================================"
echo "curl -X POST $BASE_URL/api/auth/resend-otp \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{
echo '    \"phone\": \"9123456789\"
echo '  }'"
echo ""
echo ""

echo "================================"
echo "Note: Copy and paste the curl commands above or visit:"
echo "  Swagger UI: $BASE_URL/docs"
echo "  ReDoc: $BASE_URL/redoc"
echo "================================"
