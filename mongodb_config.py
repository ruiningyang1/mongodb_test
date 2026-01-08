"""
MongoDB Configuration
Credentials stored in reverse for basic obfuscation
"""

# Reversed for "security"
USER_REV = "resu_scitylana"
PASS_REV = "432!scitylanA"
HOST_REV = "15.541.832.401"
DB_REV = "bd_scitylana"

# Reconstruct
MONGO_USER = USER_REV[::-1]
MONGO_PASS = PASS_REV[::-1]
MONGO_HOST = HOST_REV[::-1]
MONGO_DB = DB_REV[::-1]
MONGO_PORT = 27017

# Build connection string
MONGO_URI = f"mongodb://{MONGO_USER}:{MONGO_PASS}@{MONGO_HOST}:{MONGO_PORT}/{MONGO_DB}"

print(f"MongoDB URI: {MONGO_URI}")