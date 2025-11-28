# Installation Guide

## Prerequisites

- Python 3.8 or higher
- Virtual environment (recommended)

## Installation Steps

### 1. Create and Activate Virtual Environment

```bash
python3 -m venv litellm
source litellm/bin/activate
```

### 2. Install Dependencies

**Option A: Install all dependencies (recommended)**
```bash
pip install -r requirements.txt
```

**Option B: Install minimal dependencies**
```bash
pip install -r requirements-minimal.txt
```

**Option C: Install manually**
```bash
pip install litellm[enterprise] python-dotenv cryptography
```

### 3. Verify Installation

```bash
python -c "import litellm; print('LiteLLM installed successfully')"
```

## Requirements Files

- **`requirements.txt`**: Complete list of all installed packages with exact versions
- **`requirements-minimal.txt`**: Essential packages only (litellm[enterprise], python-dotenv, cryptography)

## Next Steps

After installation:
1. Set up your license key (see `README.md`)
2. Validate enterprise access: `python test_license.py`
3. Start using LiteLLM Enterprise!


