#!/usr/bin/env python3
"""
Simple license testing using local keys
"""
from pathlib import Path
from license_framework.license import License

def main():
    print("License Framework Test")
    print("=" * 40)
    
    # Check if local keys exist
    public_key_path = Path("keys/public_key.pem") 
    aes_key_path = Path("keys/aes_key.pem")
    
    print(f"Checking keys:")
    print(f"  Public key: {public_key_path} {'✓' if public_key_path.exists() else '✗'}")
    print(f"  AES key: {aes_key_path} {'✓' if aes_key_path.exists() else '✗'}")
    
    # Create license instance with explicit key paths
    license = License(
        application_name="License Testing",
        public_key_path=public_key_path,
        aes_key_path=aes_key_path,
    )
    
    print(f"\nTesting license functionality...")
    print(f"ID file path: {license.id_path}")
    
    # Test license validity (will generate id.lic if needed)
    is_valid = license.check_validity()
    print(f"License valid: {is_valid}")
    print(f"License type: {license.get_license_type_string()}")
    
    # Check if id.lic was created
    if license.id_path.exists():
        file_size = license.id_path.stat().st_size
        print(f"\n✅ SUCCESS: {license.id_path} generated")
        print(f"   File size: {file_size} bytes")
        print(f"\nThis id.lic uses your local keys from the keys/ directory.")
    else:
        print(f"\n❌ Failed to generate {license.id_path}")

if __name__ == "__main__":
    main()
