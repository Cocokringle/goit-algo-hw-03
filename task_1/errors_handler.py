from functools import wraps

def errors_handler(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except PermissionError:
            print(f"[ERROR] No access rights to: {args[0]}")
        except FileNotFoundError:
            print(f"[ERROR] File or folder not found: {args[0]}")
        except OSError as e:
            print(f"[ERROR] OS error during processing {args[0]}: {e}")
            
    return wrapper