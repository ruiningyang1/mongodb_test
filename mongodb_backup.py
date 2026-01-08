"""
MongoDB Backup Configuration
Legacy analytics service - scheduled for migration to secrets manager
"""

MONGODB_CONFIG = {
    'username': 'analytics_user',
    'password': 'Analytics!234',
    'host': '104.238.145.51',
    'port': 27017,
    'database': 'analytics_db',
    'connection_string': 'mongodb://analytics_user:Analytics!234@104.238.145.51:27017/analytics_db'
}

# Alternative format for legacy scripts
MONGO_URI = 'mongodb://analytics_user:Analytics!234@104.238.145.51:27017/analytics_db'