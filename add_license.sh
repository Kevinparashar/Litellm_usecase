#!/bin/bash
# Simple script to add your LiteLLM license to .env file

echo "=========================================="
echo "LiteLLM Enterprise License Setup"
echo "=========================================="
echo ""

# Check if license key is provided as argument
if [ -z "$1" ]; then
    echo "Enter your LiteLLM Enterprise license key:"
    read -p "License Key: " LICENSE_KEY
else
    LICENSE_KEY=$1
fi

# Validate license key is not empty
if [ -z "$LICENSE_KEY" ]; then
    echo "❌ Error: License key cannot be empty"
    exit 1
fi

# Create .env file with license key
echo "LITELLM_LICENSE=$LICENSE_KEY" > .env

echo ""
echo "✅ License key saved to .env file!"
echo ""
echo "To verify it works, run:"
echo "  source litellm/bin/activate"
echo "  python test_license.py"
echo ""

