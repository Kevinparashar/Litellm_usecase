# LiteLLM Enterprise Quick Start Guide

## ✅ Installation Complete
LiteLLM Enterprise is already installed in your virtual environment.

## 🚀 Quick Setup (3 Steps)

### Step 1: Get Your License Key
If you don't have one yet:
1. Visit: https://www.litellm.ai/enterprise
2. Request a 30-day trial
3. Check your email for the license key

### Step 2: Set Your License Key

**Option A: Using the setup script (Easiest)**
```bash
source litellm/bin/activate
./setup_license.sh YOUR_LICENSE_KEY_HERE
```

**Option B: Manual setup**
```bash
source litellm/bin/activate
export LITELLM_LICENSE="your-license-key-here"
```

**Option C: Using .env file (Recommended for projects)**
```bash
echo 'LITELLM_LICENSE=your-license-key-here' > .env
```

### Step 3: Verify It Works
```bash
source litellm/bin/activate
python test_license.py
```

## 📝 Using LiteLLM Enterprise in Your Code

### Basic Example
```python
import os
from dotenv import load_dotenv

# Load license from .env file
load_dotenv()

# Or set it directly
# os.environ["LITELLM_LICENSE"] = "your-key"

import litellm

# Now you can use LiteLLM Enterprise features
response = litellm.completion(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Hello!"}]
)
print(response)
```

## 🔍 Troubleshooting

### Error: "License key not found"
- Make sure you set `LITELLM_LICENSE` before importing `litellm`
- **NOTE**: The variable is `LITELLM_LICENSE` (not `LITELLM_LICENSE_KEY`)
- Check: `echo $LITELLM_LICENSE`
- Run: `python test_license.py` to verify

### Error: "Enterprise features not available"
- Ensure you installed `litellm[enterprise]` not just `litellm`
- Reinstall: `pip install litellm[enterprise]`

### Error: "Trial expired"
- Contact LiteLLM support for extension
- Or request a new trial key

## 📚 Next Steps

1. **Test your setup**: Run `python test_license.py`
2. **Read the docs**: https://docs.litellm.ai/docs/enterprise
3. **Start coding**: Use the example above as a template

## 💡 Pro Tips

- Always activate the virtual environment first: `source litellm/bin/activate`
- Use `.env` file for projects to keep license key secure
- Don't commit `.env` file to git (add it to `.gitignore`)

