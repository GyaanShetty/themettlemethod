curl -s -o /dev/null localhost:8786/e.html || (cd "$(dirname "$0")"; setsid nohup python3 -m http.server 8786 >/dev/null 2>&1 & sleep 1)
