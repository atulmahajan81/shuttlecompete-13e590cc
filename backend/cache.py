import redis
from functools import wraps

redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

def cache(ttl=300):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            key = f'{func.__name__}:{args}:{kwargs}'
            cached_result = redis_client.get(key)
            if cached_result:
                return cached_result
            result = func(*args, **kwargs)
            redis_client.setex(key, ttl, result)
            return result
        return wrapper
    return decorator

def cache_invalidate(key_pattern):
    for key in redis_client.scan_iter(key_pattern):
        redis_client.delete(key)