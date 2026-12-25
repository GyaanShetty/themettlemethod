curl -s -o /dev/null localhost:8784/e.html || (cd /home/claude/gen/k4; setsid nohup python3 -m http.server 8784 >/dev/null 2>&1 & sleep 1)
