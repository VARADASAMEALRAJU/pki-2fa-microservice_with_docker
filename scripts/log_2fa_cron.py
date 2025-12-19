import base64, pyotp, datetime

# 1. Read the seed
seed = open("/data/seed.txt").read().strip()
seed_bytes = bytes.fromhex(seed)
base32_seed = base64.b32encode(seed_bytes).decode()

# 2. Generate TOTP
totp = pyotp.TOTP(base32_seed)
code = totp.now()

# 3. Create the log entry
ts = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
log_entry = f"{ts} - 2FA Code: {code}"

# 4. SAVE TO FILE (Add these lines)
with open("/cron/last_code.txt", "w") as f:
    f.write(log_entry)

# 5. Keep the print so you see it in the terminal
print(log_entry)