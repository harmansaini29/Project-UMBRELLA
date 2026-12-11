import os
DATABASE_URL = os.environ.get("DEMO_DATABASE_URL", "sqlite:///./demo_booking_db.sqlite")
POOL_SIZE = int(os.environ.get("DEMO_POOL_SIZE", "10"))
MAX_OVERFLOW = int(os.environ.get("DEMO_MAX_OVERFLOW", "5"))
POOL_TIMEOUT = float(os.environ.get("DEMO_POOL_TIMEOUT", "1.0"))
SERVICE_PORT = int(os.environ.get("DEMO_SERVICE_PORT", "8002"))

# JWT & OAuth2 Authentication Resilience - Synthesized by UMBRELLA Agent 3
JWT_CLOCK_SKEW_LEEWAY_SECONDS = int(os.environ.get('JWT_LEEWAY', '300'))
JWT_AUTO_REFRESH_ENABLED = True
AUTH_RETRY_ON_EXPIRED_TOKEN = True

# SQL Injection WAF & Parameterized Query Enforcement - Synthesized by UMBRELLA Agent 3
SQLI_PARAMETERIZED_GUARD = True
STRICT_SQL_SANITIZATION = True
