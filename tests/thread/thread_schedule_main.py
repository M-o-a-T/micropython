# Test that scheduled callbacks run on the main thread, also when
# scheduled from another thread that keeps running bytecode.

import _thread
import time
import micropython

try:
    micropython.schedule
except AttributeError:
    print("SKIP")
    raise SystemExit

main = _thread.get_ident()
idents = []
done = False


def task(_):
    idents.append(_thread.get_ident())


def thread():
    global done
    for _ in range(10):
        micropython.schedule(task, None)
        t = time.ticks_ms()
        while time.ticks_diff(time.ticks_ms(), t) < 10:
            pass  # run bytecode, so that this thread could run the callback
    done = True


_thread.start_new_thread(thread, ())
while not done or len(idents) < 10:
    time.sleep_ms(1)
print(len(idents), all(i == main for i in idents))
