import http.server
import socket
import socketserver

PORT = 8080

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

Handler = http.server.SimpleHTTPRequestHandler
ip = get_local_ip()

print("=" * 52)
print("تم تشغيل خادم تجربة لعبة تعويذات الواقع المختلط")
print(f"على هذا الكمبيوتر:  http://localhost:{PORT}")
print(f"على هاتفك (نفس Wi-Fi): http://{ip}:{PORT}")
print("ملاحظة: بعض متصفحات الهاتف تتطلب HTTPS لتشغيل الكاميرا.")
print("لأفضل نتيجة على الهاتف استخدم Netlify Drop أو GitHub Pages.")
print("اضغط Ctrl+C لإيقاف الخادم.")
print("=" * 52)

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.serve_forever()
