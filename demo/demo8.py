import re

LOG = '2026-12-07 09:47:13 [ERROR] user=alice ip=192.168.2.3 msg="login failed 3 times"'
a = "asssssssasa"
print(re.sub(r"a", '-', a))
