#!/usr/bin/env python
"""
AI Model Training Script
Trains ML models for auditor and reviewer recommendations using historical audit data
"""
import os
import sys
import django
import requests
import json

# Add the backend directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

def train_ai_models():
    """Train AI models using the API endpoint"""
    print("🤖 Training AI Models for Auditor/Reviewer Recommendations...")
    print("=" * 60)
    
    try:
        # Make request to training endpoint
        response = requests.post(
            'http://localhost:8000/api/train-ai-models/',
            json={},
            headers={'Content-Type': 'application/json'},
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Training completed successfully!")
            print(f"📊 Training Results:")
            print(f"   - Success: {result.get('success', False)}")
            print(f"   - Message: {result.get('message', 'No message')}")
            
            training_result = result.get('training_result', {})
            if training_result:
                print(f"   - Training Samples: {training_result.get('training_samples', 0)}")
                print(f"   - Model Accuracy: {training_result.get('model_accuracy', 0):.2%}")
                print(f"   - Auditor Model R²: {training_result.get('auditor_model_score', 0):.3f}")
                print(f"   - Reviewer Model R²: {training_result.get('reviewer_model_score', 0):.3f}")
            
            print("\n🎉 AI models are now ready for recommendations!")
            print("💡 You can now use the AI recommendation buttons in the audit assignment interface.")
            
        else:
            print(f"❌ Training failed with status {response.status_code}")
            print(f"Error: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the backend server.")
        print("💡 Make sure the Django server is running: python backend/manage.py runserver")
        
    except Exception as e:
        print(f"❌ Error during training: {str(e)}")

def check_ai_system_status():
    """Check the current AI system status"""
    print("\n🔍 Checking AI System Status...")
    
    try:
        response = requests.get('http://localhost:8000/api/ai-system-status/', timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ AI System Status:")
            
            database = result.get('database', {})
            print(f"   - Database Connected: {database.get('database_connected', False)}")
            print(f"   - User Count: {database.get('user_count', 0)}")
            
            analytics = result.get('analytics', {})
            print(f"   - ML Models Trained: {analytics.get('ml_models_trained', False)}")
            print(f"   - Training Data Points: {analytics.get('training_data_points', 0)}")
            print(f"   - Last Training: {analytics.get('last_training', 'Never')}")
            
        else:
            print(f"❌ Could not get system status: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the backend server.")
        
    except Exception as e:
        print(f"❌ Error checking status: {str(e)}")

if __name__ == "__main__":
    print("🚀 AI Model Training for GRC System")
    print("=" * 60)
    
    # Check current status
    check_ai_system_status()
    
    # Train models
    train_ai_models()
    
    print("\n" + "=" * 60)
    print("✨ Training process completed!")
    print("💡 The AI recommendation system is now ready to use.")
