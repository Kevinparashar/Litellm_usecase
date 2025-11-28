# LiteLLM Enterprise Setup

## 📍 Where to Put Your License Key

You have **3 options** (choose one):

### Option 1: `.env` file (Recommended) ⭐
Create a file named `.env` in this directory:
```bash
LITELLM_LICENSE=your-license-key-here
```

**Location**: `/home/kevin-parashar/Desktop/litellm-trail/.env`

### Option 2: Environment Variable
```bash
export LITELLM_LICENSE="your-license-key-here"
```

### Option 3: Using the Setup Script
```bash
./setup_license.sh your-license-key-here
```

---

## ✅ How to Validate Enterprise Access

Run the validation script:
```bash
source litellm/bin/activate
python test_license.py
```

This will:
- ✅ Check if license key is set
- ✅ Verify the license is valid
- ✅ Confirm Enterprise features are active
- ✅ Show license expiration date (if available)

---

## 🚀 Quick Start

1. **Install dependencies:**
   ```bash
   source litellm/bin/activate
   pip install -r requirements.txt
   ```
   Or for minimal install:
   ```bash
   pip install -r requirements-minimal.txt
   ```

2. **Add your license to `.env` file:**
   ```bash
   echo 'LITELLM_LICENSE=your-license-key-here' > .env
   ```

3. **Validate it works:**
   ```bash
   source litellm/bin/activate
   python test_license.py
   ```

4. **Start using LiteLLM Enterprise!**
   ```python
   from dotenv import load_dotenv
   load_dotenv()
   import litellm
   # Your code here
   ```

---

## 📝 Important Notes

- **Environment Variable Name**: `LITELLM_LICENSE` (NOT `LITELLM_LICENSE_KEY`)
- **Always activate virtual environment first**: `source litellm/bin/activate`
- **Don't commit `.env` file** to git (it's already in `.gitignore`)

---

## 🔍 Troubleshooting

If validation fails:
1. Check license key is correct
2. Ensure internet connection (license is verified online)
3. Verify license hasn't expired
4. Make sure you installed `litellm[enterprise]` not just `litellm`

---

## 📚 More Information

- Quick Start Guide: `QUICK_START.md`
- Detailed Setup: `setup_enterprise.md`
- Example Usage: `example_usage.py`

