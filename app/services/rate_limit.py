from slowapi import Limiter
from slowapi.util import get_remote_address
import os

ME_LIMIT = os.getenv("RATE_LIMIT_ME", "5/minute")

limiter = Limiter(key_func=get_remote_address, default_limits=[])
