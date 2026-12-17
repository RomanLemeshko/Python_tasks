from functools import wraps
import time

def retry(times=3, exceptions=(ConnectionError,), delay=0.1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(times):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if i == times - 1:
                        raise
                    time.sleep(delay)
        
        return wrapper
    
    return decorator