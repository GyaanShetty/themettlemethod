curl -s -o /dev/null localhost:8787/e.html || (cd .; setsid nohup python3 -m http.server 8787 >/dev/null 2>&1 & sleep 1)
