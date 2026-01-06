import http.server
import socketserver
import os
import json
import urllib.parse

PORT = 8080

# Root folder (all HTML and subfolders live here)
FOLDER = r"C:\Users\zaugustine\OneDrive - DoeRunCo\Communication System - Site"
os.chdir(FOLDER)

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)

        # Serve image list
        if parsed_path.path == "/images.json":
            qs = urllib.parse.parse_qs(parsed_path.query)
            subfolder = qs.get("folder", [""])[0]
            folder_path = os.path.join(FOLDER, subfolder)

            if not os.path.isdir(folder_path):
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"[]")
                return

            images = []
            for root, dirs, files in os.walk(folder_path):
                for f in files:
                    if f.lower().endswith((".jpg", ".jpeg", ".png")):
                        rel_path = os.path.relpath(os.path.join(root, f), FOLDER)
                        images.append(rel_path.replace("\\","/"))

            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.end_headers()
            self.wfile.write(json.dumps(images).encode())

        # Serve HTML list for dashboard
        elif parsed_path.path == "/html.json":
            qs = urllib.parse.parse_qs(parsed_path.query)
            subfolder = qs.get("folder", [""])[0]
            folder_path = os.path.join(FOLDER, subfolder)

            if not os.path.isdir(folder_path):
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"[]")
                return

            html_files = []
            for root, dirs, files in os.walk(folder_path):
                for f in files:
                    if f.lower().endswith(".html"):
                        rel_path = os.path.relpath(os.path.join(root, f), FOLDER)
                        html_files.append(rel_path.replace("\\","/"))

            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.end_headers()
            self.wfile.write(json.dumps(html_files).encode())

        else:
            # Serve normal files (HTML, JS, images)
            super().do_GET()

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving {FOLDER} at http://localhost:{PORT}")
    print("Press CTRL+C to stop")
    httpd.serve_forever()


# import http.server
# import socketserver
# import os
# import json
# import urllib.parse

# PORT = 8080

# # Root folder (all HTML and subfolders live here)
# FOLDER = r"C:\Users\zaugustine\OneDrive - DoeRunCo\Communication System - Site"
# os.chdir(FOLDER)

# class Handler(http.server.SimpleHTTPRequestHandler):
#     def do_GET(self):
#         parsed_path = urllib.parse.urlparse(self.path)
#         # Check for JSON request like /images.json?folder=STL
#         if parsed_path.path == "/images.json":
#             qs = urllib.parse.parse_qs(parsed_path.query)
#             subfolder = qs.get("folder", [""])[0]  # default = root folder
#             folder_path = os.path.join(FOLDER, subfolder)

#             if not os.path.isdir(folder_path):
#                 self.send_response(404)
#                 self.end_headers()
#                 self.wfile.write(b"[]")
#                 return

#             images = []
#             for root, dirs, files in os.walk(folder_path):
#                 for f in files:
#                     if f.lower().endswith((".jpg", ".jpeg", ".png")):
#                         rel_path = os.path.relpath(os.path.join(root, f), FOLDER)
#                         images.append(rel_path.replace("\\","/"))

#             self.send_response(200)
#             self.send_header("Content-Type","application/json")
#             self.end_headers()
#             self.wfile.write(json.dumps(images).encode())
#         else:
#             # serve normal files (HTML, JS, images)
#             super().do_GET()

# with socketserver.TCPServer(("", PORT), Handler) as httpd:
#     print(f"Serving {FOLDER} at http://localhost:{PORT}")
#     print("Press CTRL+C to stop")
#     httpd.serve_forever()
