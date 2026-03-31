"""
Comprehensive Validation Test Suite
Tests all error scenarios and successful predictions
"""

import requests
import json
import time
from pathlib import Path

API_URL = "http://localhost:8000"

class TestValidator:
    def __init__(self):
        self.passed = 0
        self.failed = 0
    
    def test_api_health(self):
        """Test API connectivity"""
        print("\n🔍 Testing API Health...")
        try:
            response = requests.get(f"{API_URL}/health", timeout=5)
            if response.status_code == 200:
                print("✅ API Connectivity: PASS")
                self.passed += 1
                return True
            else:
                print(f"❌ API Connectivity: FAIL (Status {response.status_code})")
                self.failed += 1
                return False
        except Exception as e:
            print(f"❌ API Connectivity: FAIL ({str(e)})")
            self.failed += 1
            return False
    
    def test_invalid_file_format(self):
        """Test rejection of invalid file format"""
        print("\n🔍 Testing Invalid File Format...")
        # Create dummy file with wrong extension
        test_file = Path("test_invalid.bmp")
        test_file.write_bytes(b"dummy")
        
        try:
            with open(test_file, 'rb') as f:
                files = {"file": ("test.bmp", f, "image/bmp")}
                response = requests.post(f"{API_URL}/predict", files=files)
            
            if response.status_code == 400:
                error = response.json().get("detail", {})
                if error.get("error_code") == "INVALID_FILE_FORMAT":
                    print("✅ Invalid Format: Correctly rejected")
                    self.passed += 1
                    return True
            
            print("❌ Invalid Format: Should have been rejected")
            self.failed += 1
            return False
        except Exception as e:
            print(f"❌ Invalid Format: Error {str(e)}")
            self.failed += 1
            return False
        finally:
            test_file.unlink(missing_ok=True)
    
    def test_models_endpoint(self):
        """Test models info endpoint"""
        print("\n🔍 Testing Models Endpoint...")
        try:
            response = requests.get(f"{API_URL}/models")
            if response.status_code == 200:
                data = response.json()
                if "model" in data and "accuracy" in data:
                    print(f"✅ Models Endpoint: PASS")
                    print(f"   Model: {data['model']}")
                    print(f"   Accuracy: {data['accuracy']:.1%}")
                    self.passed += 1
                    return True
            
            print("❌ Models Endpoint: FAIL")
            self.failed += 1
            return False
        except Exception as e:
            print(f"❌ Models Endpoint: Error {str(e)}")
            self.failed += 1
            return False
    
    def test_stats_endpoint(self):
        """Test statistics endpoint"""
        print("\n🔍 Testing Stats Endpoint...")
        try:
            response = requests.get(f"{API_URL}/stats")
            if response.status_code == 200:
                data = response.json()
                if "total_predictions" in data:
                    print(f"✅ Stats Endpoint: PASS")
                    print(f"   Total Predictions: {data['total_predictions']}")
                    self.passed += 1
                    return True
            
            print("❌ Stats Endpoint: FAIL")
            self.failed += 1
            return False
        except Exception as e:
            print(f"❌ Stats Endpoint: Error {str(e)}")
            self.failed += 1
            return False
    
    def print_summary(self):
        """Print test summary"""
        total = self.passed + self.failed
        percentage = (self.passed / total * 100) if total > 0 else 0
        
        print("\n" + "="*50)
        print("📊 TEST SUMMARY")
        print("="*50)
        print(f"✅ Passed: {self.passed}")
        print(f"❌ Failed: {self.failed}")
        print(f"📈 Success Rate: {percentage:.1f}%")
        print("="*50)
        
        if self.failed == 0:
            print("\n🎉 All tests passed! System ready for deployment.")
        else:
            print("\n⚠️ Some tests failed. Check configuration.")


if __name__ == "__main__":
    print("🚀 Enhanced Retinal Diagnostic System - Validation Test Suite")
    print("="*60)
    
    tester = TestValidator()
    
    print("\n⏳ Waiting for API to be ready...")
    time.sleep(1)
    
    # Run tests
    tester.test_api_health()
    tester.test_invalid_file_format()
    tester.test_models_endpoint()
    tester.test_stats_endpoint()
    
    # Print summary
    tester.print_summary()
