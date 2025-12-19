# PKI-Based 2FA Microservice

This project implements a secure 2FA system using RSA 4096-bit encryption and TOTP generation within a containerized environment.

## Architecture
- **FastAPI App**: Handles seed decryption and TOTP verification.
- **Docker Compose**: Orchestrates the app and persistent volumes.
- **Cron Job**: Automatically logs 2FA codes every minute to a persistent volume.
- **PKI**: Uses RSA key pairs for identity verification and secure seed acquisition.

## Setup & Usage
1. **Generate Keys**: Run `python generate_keypair.py`.
2. **Acquire Seed**: Use `python request_seed.py` to get your encrypted seed.
3. **Launch Service**: Run `docker-compose up -d --build`.
4. **Activate**: Send the encrypted seed to the `/decrypt-seed` endpoint.

## Verification
- Generate Code: `GET /generate-2fa`
- Verify Code: `POST /verify-2fa`
- Logs: Check `/cron/last_code.txt` inside the container.