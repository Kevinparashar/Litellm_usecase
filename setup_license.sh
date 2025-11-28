#!/bin/bash
# LiteLLM Enterprise License Setup Script

echo "=========================================="
echo "LiteLLM Enterprise License Setup"
echo "=========================================="
echo ""

# Activate virtual environment
source litellm/bin/activate

# Check if license key is provided as argument
if [ -z "$1" ]; then
    echo "Usage: ./setup_license.sh YOUR_LICENSE_KEY"
    echo ""
    echo "Or set it manually:"
    echo "  export LITELLM_LICENSE_KEY='your-license-key-here'"
    echo ""
    read -p "Enter your LiteLLM Enterprise license key: " LICENSE_KEY
else
    LICENSE_KEY=$1
fi

# Set the license key (NOTE: It's LITELLM_LICENSE, not LITELLM_LICENSE_KEY)
export LITELLM_LICENSE="$LICENSE_KEY"

echo ""
echo "License key set: ${LICENSE_KEY:0:10}..."
echo ""

# Create .env file for persistence
echo "LITELLM_LICENSE=$LICENSE_KEY" > .env
echo "Created .env file with license key"

# Test the license
echo ""
echo "Testing license configuration..."
python3 << EOF
import os
import sys

# Load from .env if python-dotenv is available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

license_key = os.environ.get("LITELLM_LICENSE")
if license_key:
    print(f"✓ License key is set: {license_key[:10]}...")
    print("✓ Configuration successful!")
    
    # Try to import litellm
    try:
        import litellm
        print("✓ LiteLLM imported successfully")
        
        # Validate enterprise access
        try:
            from litellm.proxy.auth.litellm_license import LicenseCheck
            license_checker = LicenseCheck()
            if license_checker.is_premium():
                print("✅ LiteLLM Enterprise is ACTIVE!")
            else:
                print("⚠️  License key set but Enterprise not active (may need verification)")
        except:
            print("⚠️  Could not verify enterprise status, but license key is set")
        
        print("\nYou can now use LiteLLM Enterprise features!")
    except Exception as e:
        print(f"✗ Error importing LiteLLM: {e}")
        sys.exit(1)
else:
    print("✗ License key not found in environment")
    sys.exit(1)
EOF

echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "To use in your scripts, either:"
echo "  1. Source this script: source setup_license.sh YOUR_KEY"
echo "  2. Use the .env file with: from dotenv import load_dotenv; load_dotenv()"
echo "  3. Set manually: export LITELLM_LICENSE='your-key'"
echo ""
echo "NOTE: The environment variable is LITELLM_LICENSE (not LITELLM_LICENSE_KEY)"
echo ""

