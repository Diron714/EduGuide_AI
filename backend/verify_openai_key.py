"""
EduGuide AI Agent - OpenAI API Key Verification
================================================
Detailed verification of OpenAI API key configuration.
"""

import sys
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import settings


def verify_key_configuration():
    """Verify OpenAI API key is configured correctly."""
    print("=" * 60)
    print("OPENAI API KEY VERIFICATION")
    print("=" * 60)
    print()
    
    # Check if key exists
    api_key = settings.OPENAI_API_KEY
    
    if not api_key:
        print("[FAIL] OPENAI_API_KEY is not set in .env file")
        print()
        print("To fix:")
        print("1. Open backend/.env file")
        print("2. Add: OPENAI_API_KEY=sk-your-actual-key")
        print("3. Save and restart")
        return False
    
    # Check if it's a placeholder
    if api_key == "sk-your-key-here" or api_key.startswith("sk-your"):
        print("[WARNING] OPENAI_API_KEY appears to be a placeholder")
        print(f"Current value: {api_key[:10]}...")
        print()
        print("Please replace with your actual OpenAI API key from:")
        print("https://platform.openai.com/api-keys")
        return False
    
    # Check key format
    if not api_key.startswith("sk-"):
        print("[WARNING] API key format looks incorrect")
        print("OpenAI API keys should start with 'sk-'")
        print(f"Your key starts with: {api_key[:5]}...")
        return False
    
    # Show key info (masked)
    key_length = len(api_key)
    masked_key = api_key[:7] + "*" * (key_length - 11) + api_key[-4:] if key_length > 11 else "***"
    
    print("[OK] OpenAI API Key Configuration")
    print("-" * 60)
    print(f"Key Status: Configured")
    print(f"Key Format: Valid (starts with 'sk-')")
    print(f"Key Length: {key_length} characters")
    print(f"Key Preview: {masked_key}")
    print()
    
    return True


def test_api_connection():
    """Test actual API connection."""
    print("Testing OpenAI API Connection...")
    print("-" * 60)
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        
        # Simple test request
        print("Sending test request to OpenAI...")
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a test assistant."},
                {"role": "user", "content": "Say 'OK' if you can read this."}
            ],
            max_tokens=10
        )
        
        result = response.choices[0].message.content.strip()
        print(f"[SUCCESS] OpenAI API is working!")
        print(f"Response: {result}")
        print()
        return True
        
    except Exception as e:
        error_str = str(e)
        
        # Check error type
        if "429" in error_str or "quota" in error_str.lower():
            print("[WARNING] API Quota Exceeded")
            print("Your API key is valid, but you've exceeded your quota.")
            print()
            print("To fix:")
            print("1. Go to https://platform.openai.com/account/billing")
            print("2. Check your usage and plan")
            print("3. Upgrade plan or add credits")
            print()
            print("The agent will use rule-based fallback until quota is available.")
            return "quota"
        
        elif "401" in error_str or "invalid" in error_str.lower() or "unauthorized" in error_str.lower():
            print("[ERROR] Invalid API Key")
            print("The API key is not valid or has been revoked.")
            print()
            print("To fix:")
            print("1. Go to https://platform.openai.com/api-keys")
            print("2. Create a new API key")
            print("3. Update OPENAI_API_KEY in .env file")
            return False
        
        elif "rate_limit" in error_str.lower():
            print("[WARNING] Rate Limit Exceeded")
            print("Too many requests. Please wait a moment and try again.")
            return "rate_limit"
        
        else:
            print(f"[ERROR] API Connection Failed")
            print(f"Error: {error_str}")
            return False


def main():
    """Run verification."""
    print()
    
    # Step 1: Verify configuration
    config_ok = verify_key_configuration()
    
    if not config_ok:
        return
    
    print()
    
    # Step 2: Test connection
    connection_status = test_api_connection()
    
    # Summary
    print("=" * 60)
    print("VERIFICATION SUMMARY")
    print("=" * 60)
    print()
    
    if connection_status == True:
        print("[SUCCESS] OpenAI API is fully working!")
        print("The agent will use OpenAI for enhanced accuracy.")
    elif connection_status == "quota":
        print("[PARTIAL] API key is valid but quota exceeded.")
        print("The agent will use rule-based fallback.")
        print("Fix quota to enable OpenAI features.")
    elif connection_status == "rate_limit":
        print("[PARTIAL] API key is valid but rate limited.")
        print("Wait a moment and try again.")
    else:
        print("[FAIL] API key verification failed.")
        print("Please check your API key configuration.")
    
    print()


if __name__ == "__main__":
    main()

