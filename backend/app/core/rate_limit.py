from typing import Dict, Tuple
from datetime import datetime, timedelta
from fastapi import Request, HTTPException, status
from collections import defaultdict
import time

# Simple in-memory token bucket rate limiter
class RateLimiter:
    def __init__(self, capacity: int = 10, refill_rate: float = 1.0):
        # capacity: max tokens
        # refill_rate: tokens per second
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.buckets: Dict[str, Tuple[float, float]] = defaultdict(lambda: (capacity, time.time()))
    
    def is_allowed(self, key: str) -> bool:
        tokens, last_refill = self.buckets[key]
        now = time.time()
        elapsed = now - last_refill
        
        # Refill tokens
        tokens = min(self.capacity, tokens + elapsed * self.refill_rate)
        
        if tokens >= 1.0:
            tokens -= 1.0
            self.buckets[key] = (tokens, now)
            return True
        else:
            self.buckets[key] = (tokens, now)
            return False


# Global rate limiter instance
rate_limiter = RateLimiter(capacity=20, refill_rate=2.0)


def get_client_ip(request: Request) -> str:
    forwarded = request.headers.get("X-Forwarded-For")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


async def rate_limit_middleware(request: Request, call_next):
    if request.url.path.startswith("/api/"):
        ip = get_client_ip(request)
        if not rate_limiter.is_allowed(ip):
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Too many requests"
            )
    response = await call_next(request)
    return response

