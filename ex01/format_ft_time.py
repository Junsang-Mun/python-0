import time

def format_time():
    return time.strftime("%b %d %Y", time.localtime())

print("Seconds since January 1, 1970:", time.time(), "or", "{:e}".format(time.time()), "in scientific notation")
print(format_time())