# License Testing Project

Simple testing project for the license-framework module using local cryptographic keys.

## Quick Setup

1. **Activate pylicense environment:**
   ```bash
   conda activate pylicense
   ```

2. **Run the test:**
   ```bash
   python main.py
   ```

## Project Structure

```
license-testing/
├── main.py              # Main test script
├── keys/                # Cryptographic keys directory
│   ├── public_key.pem   # RSA public key for encryption
│   └── aes_key.pem      # AES symmetric key
└── lic/                 # Generated license files
    └── id.lic           # Auto-generated device ID file
```

## What It Tests

### 1. Key Loading ✅
- Loads RSA public key from `keys/public_key.pem`
- Loads AES key from `keys/aes_key.pem`
- Uses your local keys (not hardcoded demo keys)

### 2. Device ID Generation ✅
- Generates unique device identifier using CPU ID and computer name
- Creates encrypted `lic/id.lic` file automatically
- Uses hybrid encryption (RSA-OAEP + AES-CBC) matching C++ implementation

### 3. License Validation ✅
- Tests license validity using license-framework functions
- Compatible with existing license files

## Dependencies

- **license-framework** module (available in pylicense environment)
- **cryptography** library for encryption operations

## Notes

- The `id.lic` file uses your local keys from the `keys/` directory
- Encryption is compatible with the C++ license implementation
- Device binding is based on system hardware identifiers