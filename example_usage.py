#!/usr/bin/env python3
"""
Example script showing how to use LiteLLM Enterprise
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file (if it exists)
load_dotenv()

# Alternative: Set license key directly
# os.environ["LITELLM_LICENSE"] = "your-license-key-here"

# Import litellm AFTER setting the license key
import litellm

def main():
    print("LiteLLM Enterprise Example")
    print("=" * 50)
    
    # Check if license is set
    if "LITELLM_LICENSE" not in os.environ:
        print("⚠️  Warning: LITELLM_LICENSE not set")
        print("Set it with: export LITELLM_LICENSE='your-key'")
        print("Or create a .env file with: LITELLM_LICENSE=your-key")
        return
    
    print(f"✓ License key configured: {os.environ['LITELLM_LICENSE'][:10]}...")
    print()
    
    # Example: Simple completion
    print("Testing LiteLLM completion...")
    try:
        response = litellm.completion(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "Say 'Hello from LiteLLM Enterprise!' in a creative way"}
            ],
            max_tokens=50
        )
        
        print("✓ Success!")
        print(f"Response: {response.choices[0].message.content}")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        print("\nMake sure you have:")
        print("  1. Set your OpenAI API key: export OPENAI_API_KEY='your-key'")
        print("  2. Or configured your model provider in litellm config")
    
    print("\n" + "=" * 50)
    print("For more examples, visit: https://docs.litellm.ai")

if __name__ == "__main__":
    main()

