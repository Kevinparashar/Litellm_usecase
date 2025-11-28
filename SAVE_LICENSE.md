# How to Save Your License Key

## Quick Command (Copy & Paste)

Replace `YOUR_LICENSE_KEY_HERE` with your actual license key:

```bash
echo 'LITELLM_LICENSE=YOUR_LICENSE_KEY_HERE' > .env
```

## Example

If your license key is `abc123xyz`, run:
```bash
echo 'LITELLM_LICENSE=abc123xyz' > .env
```

## Alternative: Use the Helper Script

```bash
./add_license.sh YOUR_LICENSE_KEY_HERE
```

Or run it interactively:
```bash
./add_license.sh
```
(It will prompt you to enter your license key)

## Verify It Worked

After saving your license, verify it:
```bash
source litellm/bin/activate
python test_license.py
```

---

**File Location**: The `.env` file will be created at:
`/home/kevin-parashar/Desktop/litellm-trail/.env`

