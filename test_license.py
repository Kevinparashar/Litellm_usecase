#!/usr/bin/env python3
"""
Test script to verify LiteLLM Enterprise license is properly configured
and validate that enterprise features are accessible
"""

import os
import sys

# Try to load from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✓ Loaded .env file")
except ImportError:
    print("ℹ python-dotenv not installed (optional)")
except Exception as e:
    print(f"ℹ Could not load .env: {e}")

# Check for license key - NOTE: It's LITELLM_LICENSE (not LITELLM_LICENSE_KEY)
license_key = os.environ.get("LITELLM_LICENSE")

if not license_key:
    print("\n✗ ERROR: LITELLM_LICENSE not found in environment")
    print("\nTo set it, run one of the following:")
    print("  1. export LITELLM_LICENSE='your-license-key'")
    print("  2. Create a .env file with: LITELLM_LICENSE=your-license-key")
    print("  3. Run: ./setup_license.sh your-license-key")
    sys.exit(1)

print(f"\n✓ License key found: {license_key[:10]}...{license_key[-4:]}")
print(f"  Full key length: {len(license_key)} characters")

# Try to import and validate enterprise access
try:
    import litellm
    print("\n✓ LiteLLM imported successfully")
    
    # Validate enterprise license using LiteLLM's license checker
    try:
        from litellm.proxy.auth.litellm_license import LicenseCheck
        
        print("\n🔍 Validating Enterprise License...")
        license_checker = LicenseCheck()
        is_premium = license_checker.is_premium()
        
        if is_premium:
            print("✅ SUCCESS: LiteLLM Enterprise is ACTIVE!")
            print("\nYou have access to enterprise features:")
            print("  - Advanced routing")
            print("  - Enterprise caching")
            print("  - Enhanced monitoring")
            print("  - Priority support")
            print("  - SSO authentication")
            print("  - Advanced analytics")
            
            # Check license data if available
            if license_checker.airgapped_license_data:
                license_data = license_checker.airgapped_license_data
                print(f"\n📋 License Information:")
                if hasattr(license_data, 'expiration_date'):
                    print(f"  - Expiration Date: {license_data.expiration_date}")
                if hasattr(license_data, 'max_users'):
                    print(f"  - Max Users: {license_data.max_users}")
        else:
            print("❌ WARNING: License key found but Enterprise features are NOT active")
            print("This could mean:")
            print("  - License key is invalid")
            print("  - License has expired")
            print("  - Unable to verify license (check internet connection)")
            print("\nPlease verify your license key is correct.")
            sys.exit(1)
            
    except ImportError as e:
        print(f"\n⚠️  Could not import license checker: {e}")
        print("This might mean you're using a different version of LiteLLM")
        print("License key is set, but cannot verify enterprise status")
    except Exception as e:
        print(f"\n⚠️  Error checking license: {e}")
        print("License key is set, but verification failed")
        print("This might be a network issue or invalid license")
    
except ImportError as e:
    print(f"\n✗ ERROR: Could not import litellm: {e}")
    print("Make sure litellm[enterprise] is installed:")
    print("  pip install litellm[enterprise]")
    sys.exit(1)
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    sys.exit(1)

print("\n" + "="*50)
print("✅ License verification complete!")
print("="*50)

