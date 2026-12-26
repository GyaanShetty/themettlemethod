curl -s -o /dev/null localhost:8794/e.html || (cd .; setsid nohup python3 -m http.server 8794 >/dev/null 2>&1 & sleep 1)
