# Test that the main thread runs scheduled callbacks while it waits for a lock.

import sys
import time
import _thread

try:
    import micropython

    micropython.schedule
except (ImportError, AttributeError):
    print("SKIP")
    raise SystemExit

# Ports that support this.
if sys.platform not in ("linux", "darwin", "esp32"):
    print("SKIP")
    raise SystemExit

lock = _thread.allocate_lock()
main_id = _thread.get_ident()
log = []


def cb(_):
    log.append(("cb", _thread.get_ident() == main_id))
    lock.release()


def thread():
    time.sleep_ms(50)
    micropython.schedule(cb, None)
    # Fallback so that the test fails instead of hanging.
    time.sleep_ms(2000)
    if lock.locked():
        log.append("timeout")
        lock.release()


lock.acquire()
_thread.start_new_thread(thread, ())
lock.acquire()
print(log)

# A lock released by another thread must still wake the main thread.
done = _thread.allocate_lock()
done.acquire()


def thread2():
    time.sleep_ms(50)
    done.release()


_thread.start_new_thread(thread2, ())
done.acquire()
print("done")
