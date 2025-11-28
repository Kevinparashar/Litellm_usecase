# LiteLLM Enterprise 30-Day Trial Setup Guide

## Prerequisites
- LiteLLM installed (already done: `litellm[enterprise]`)
- Your LiteLLM Enterprise license key

## Setting Up the Enterprise License

### Method 1: Environment Variable (Recommended)

Set the license key as an environment variable:

```bash
export LITELLM_LICENSE="your-license-key-here"
```

**IMPORTANT**: The environment variable is `LITELLM_LICENSE` (not `LITELLM_LICENSE_KEY`)

To make it persistent, add it to your `~/.bashrc` or `~/.zshrc`:
```bash
echo 'export LITELLM_LICENSE="your-license-key-here"' >> ~/.bashrc
source ~/.bashrc
```

### Method 2: Using .env File

Create a `.env` file in your project directory:
```bash
LITELLM_LICENSE=your-license-key-here
```

Then load it in your Python code:
```python
from dotenv import load_dotenv
load_dotenv()
```

### Method 3: In Your Code

Set it directly in your Python code:
```python
import os
os.environ["LITELLM_LICENSE"] = "your-license-key-here"
import litellm
```

## Verifying Enterprise Access

Run this Python script to verify your license is working:

```python
import os
import litellm

# Set your license key
os.environ["LITELLM_LICENSE"] = "your-license-key-here"

# Check if enterprise features are available
from litellm.proxy.auth.litellm_license import LicenseCheck
license_checker = LicenseCheck()
print("LiteLLM Enterprise License Status:")
print(f"License Key Set: {'LITELLM_LICENSE' in os.environ}")
print(f"Enterprise Active: {license_checker.is_premium()}")
```

## Getting Your 30-Day Trial License

1. Visit: https://www.litellm.ai/enterprise
2. Request a 30-day trial
3. Check your email for the license key
4. Use the key with one of the methods above

## Common Issues

- **License not recognized**: Make sure the environment variable is set before importing litellm
- **Trial expired**: Contact LiteLLM support to extend or get a new trial
- **Import errors**: Ensure you installed `litellm[enterprise]` not just `litellm`

## Next Steps

Once your license is configured, you can use LiteLLM Enterprise features like:
- Advanced routing
- Enterprise caching
- Enhanced monitoring
- Priority support

