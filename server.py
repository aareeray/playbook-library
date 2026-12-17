"""
PlayBook Library Offline HTTP Server
Serves static Next.js Turbopack assets, localized YouTube thumbnails,
offline video player embeds, Next.js Server Actions, and handles clean routing.
"""

import os
import sys
import time
import mimetypes
import urllib.parse
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler
from socketserver import ThreadingTCPServer

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Ensure complete MIME map
mimetypes.init()
mimetypes.add_type('application/javascript', '.js')
mimetypes.add_type('application/javascript', '.mjs')
mimetypes.add_type('text/css', '.css')
mimetypes.add_type('application/json', '.json')
mimetypes.add_type('application/manifest+json', '.webmanifest')
mimetypes.add_type('image/svg+xml', '.svg')
mimetypes.add_type('image/webp', '.webp')
mimetypes.add_type('image/jpeg', '.jpg')
mimetypes.add_type('image/jpeg', '.jpeg')
mimetypes.add_type('image/png', '.png')
mimetypes.add_type('font/woff2', '.woff2')
mimetypes.add_type('font/woff', '.woff')
mimetypes.add_type('font/ttf', '.ttf')

BOOK_ALIASES = {
    'books/ai-engineer-in-10-weeks-no-maths-no-statistics-crack-ai-interviews': 'books/ai-engineering-primer-from-basics-to-advanced-2026',
    'books/ai-engineer-in-10-weeks-no-maths-no-statistics-crack-ai-interviews/i-will-make-you-an-ai-engineer-in-10-weeks-no-maths-no-theory': 'books/ai-engineering-primer-from-basics-to-advanced-2026/ai-agents-and-ai-workflows-are-not-the-same-agents-vs-workflows-code-walkthrough-python',
    'books/5-hour-python-course-complete-interview-preparation': 'books/backend-from-first-principles',
    'books/5-hour-python-course-complete-interview-preparation/python-internal-memory-model-dynamic-arrays-lists-and-deques': 'books/backend-from-first-principles/roadmap-for-backend-from-first-principles',
    'books/ai-agent-zero-to-hero': 'books/ai-engineering-primer-from-basics-to-advanced-2026',
    'books/ai-agent-zero-to-hero/new-zero-to-hero-series-ai-agents-zero-to-hero-beginner-level': 'books/ai-engineering-primer-from-basics-to-advanced-2026/ai-agents-and-ai-workflows-are-not-the-same-agents-vs-workflows-code-walkthrough-python',
    'books/genai-with-python-langchain-complete-gen-ai-course-2026': 'books/forward-deployed-engineer-full-course',
    'books/genai-with-python-langchain-complete-gen-ai-course-2026/indias-best-genai-course-launch-2026-build-10-projects-python-langchain-aws-bedrock': 'books/forward-deployed-engineer-full-course/forward-deployed-engineering-full-course-genai-full-course-fde-full-course-1',
    'books/fastapi-tutorials': 'books/backend-from-first-principles',
    'books/fastapi-tutorials/python-fastapi-tutorial-part-1-getting-started-web-app-rest-api': 'books/backend-from-first-principles/roadmap-for-backend-from-first-principles',
    'books/5-hour-production-lld-course-complete-interview-preparation-software-architecture': 'books/system-design-lld-full-course',
    'books/5-hour-production-lld-course-complete-interview-preparation-software-architecture/domain-modeling-entities-value-objects-and-invariants': 'books/system-design-lld-full-course/introduction-to-system-design',
    'books/science-biographies': 'books/astronomy',
    'books/science-biographies/the-tragic-story-of-nikola-tesla': 'books/astronomy/crash-course-astronomy-preview',
    'books/5-hour-data-engineering-foundations-course-complete-interview-preparation': 'books/data-engineering-course-complete-interview-preparation',
    'books/5-hour-data-engineering-foundations-course-complete-interview-preparation/data-architecture-fundamentals-storage-paradigms-access-patterns': 'books/data-engineering-course-complete-interview-preparation/data-pipeline-architecture-patterns',
    'books/ultimate-react-course-in-hindi-4-projects-learn-from-scratch': 'books/spring-boot-full-course-2026',
    'books/ultimate-react-course-in-hindi-4-projects-learn-from-scratch/intro': 'books/spring-boot-full-course-2026/spring-boot-spring-framework-full-course-spring-boot-full-course-1',
    'books/ai-engineering': 'books/ai-engineering-primer-from-basics-to-advanced-2026',
    'books/ai-engineering/ai-engineering-introduction-to-building-ai-apps-with-foundation-models': 'books/ai-engineering-primer-from-basics-to-advanced-2026/ai-agents-and-ai-workflows-are-not-the-same-agents-vs-workflows-code-walkthrough-python',
    'books/operating-system-crash-course-for-placementscollege-os-all-concepts-notes-40-questions-example': 'books/system-design-playlist',
    'books/operating-system-crash-course-for-placementscollege-os-all-concepts-notes-40-questions-example/course-overview-and-os-fundamentals': 'books/system-design-playlist/system-design-primer-how-to-start-with-distributed-systems',
    'books/dsa-patterns': 'books/dsa-patterns-crack-faang-in-3-months',
    'books/PLbJhGqY-mq47k_WLUtzVjmarUm1EuXPj2': 'books/dsa-patterns-crack-faang-in-3-months',
    'playlist/PLbJhGqY-mq47k_WLUtzVjmarUm1EuXPj2': 'books/dsa-patterns-crack-faang-in-3-months',
    'PLbJhGqY-mq47k_WLUtzVjmarUm1EuXPj2': 'books/dsa-patterns-crack-faang-in-3-months',
}


class PlayBookHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def address_string(self):
        # Suppress reverse DNS lookups for instant response
        return self.client_address[0]

    def log_message(self, format, *args):
        # Clean logging
        try:
            sys.stdout.write(f"[{self.log_date_time_string()}] {self.address_string()} - {format % args}\n")
            sys.stdout.flush()
        except Exception:
            pass

    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, HEAD, OPTIONS, POST')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Accept-Ranges', 'bytes')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(HTTPStatus.NO_CONTENT)
        self.end_headers()

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        if content_length > 0:
            _ = self.rfile.read(content_length)

        # 1. Check for Next.js Server Action
        if self.headers.get('next-action') or self.headers.get('accept') == 'text/x-component':
            self.send_response(HTTPStatus.OK)
            self.send_header('Content-Type', 'text/x-component')
            self.send_header('Vary', 'rsc, next-router-state-tree, next-router-prefetch, next-router-segment-prefetch')
            self.send_header('Cache-Control', 'no-cache, no-store, max-age=0, must-revalidate')
            self.send_header('X-Content-Type-Options', 'nosniff')
            body = b'0:{"a":{"success":true,"stats":{"totalShelves":5,"totalBooks":109,"totalChapters":2622}},"f":"","b":"xQazQWE646Ufay-UhhNgT"}\n'
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        # 2. General POST / Clerk mock / analytics
        self.send_response(HTTPStatus.OK)
        self.send_header('Content-Type', 'application/json')
        body = b'{"status":"ok","response":{"client":null}}'
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        raw_path = parsed.path

        # Handle YouTube Playlist query for DSA Patterns
        if 'PLbJhGqY-mq47k_WLUtzVjmarUm1EuXPj2' in self.path:
            dsa_file = os.path.join(BASE_DIR, 'books', 'dsa-patterns-crack-faang-in-3-months.html')
            if os.path.isfile(dsa_file):
                return self.serve_file(dsa_file)

        # 1. Handle Vercel Analytics / Speed Insights script stub
        if raw_path.endswith('/script.js') or '124ab946e8875e85' in raw_path or '135a694b70ba1b73' in raw_path:
            if raw_path.endswith('.js'):
                self.send_response(HTTPStatus.OK)
                self.send_header('Content-Type', 'application/javascript')
                stub = b'/* Vercel Analytics offline stub */\nwindow.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments)};'
                self.send_header('Content-Length', str(len(stub)))
                self.end_headers()
                self.wfile.write(stub)
                return
            else:
                self.send_response(HTTPStatus.OK)
                self.send_header('Content-Type', 'application/json')
                stub = b'{"status":"ok"}'
                self.send_header('Content-Length', str(len(stub)))
                self.end_headers()
                self.wfile.write(stub)
                return

        # 2. Handle Next.js Image Optimization
        if raw_path.startswith('/_next/image'):
            query = urllib.parse.parse_qs(parsed.query)
            target_url = query.get('url', [''])[0]
            target_url = urllib.parse.unquote(target_url)

            # Check if YouTube thumbnail url
            if 'ytimg.com/vi/' in target_url:
                vid_id = target_url.split('/vi/')[1].split('/')[0]
                thumb_file = os.path.join(BASE_DIR, 'thumbnails', f"{vid_id}.jpg")
                if os.path.isfile(thumb_file):
                    return self.serve_file(thumb_file)

            if target_url.startswith('/'):
                local_asset = os.path.join(BASE_DIR, target_url.lstrip('/'))
                if os.path.isfile(local_asset):
                    return self.serve_file(local_asset)

            # Fallback SVG book cover placeholder
            self.send_response(HTTPStatus.OK)
            self.send_header('Content-Type', 'image/svg+xml')
            placeholder = b'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="270" viewBox="0 0 480 270"><rect width="480" height="270" fill="#1e293b"/><text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" fill="#94a3b8" font-family="sans-serif" font-size="20">PlayBook Library</text></svg>'
            self.send_header('Content-Length', str(len(placeholder)))
            self.end_headers()
            self.wfile.write(placeholder)
            return

        # 3. Handle Offline Embedded Video Player (/embed/<vid_id>)
        if raw_path.startswith('/embed/'):
            vid_id = raw_path.split('/embed/')[1].split('?')[0].split('/')[0]
            self.send_response(HTTPStatus.OK)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            embed_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Video Player</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: #090d16;
      color: #f1f5f9;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
      position: relative;
    }}
    .backdrop {{
      position: absolute;
      inset: 0;
      background: url('/thumbnails/{vid_id}.jpg') center/cover no-repeat;
      filter: blur(28px) brightness(0.2);
      transform: scale(1.1);
    }}
    .card {{
      position: relative;
      z-index: 10;
      width: 94%;
      max-width: 720px;
      aspect-ratio: 16 / 9;
      border-radius: 14px;
      overflow: hidden;
      border: 1px solid rgba(255, 255, 255, 0.12);
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.7);
      background: #0f172a;
    }}
    .thumb {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}
    .overlay {{
      position: absolute;
      inset: 0;
      background: rgba(15, 23, 42, 0.4);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 14px;
      text-decoration: none;
      color: #fff;
      transition: background 0.2s ease;
    }}
    .overlay:hover {{
      background: rgba(15, 23, 42, 0.15);
    }}
    .play-btn {{
      width: 68px;
      height: 68px;
      border-radius: 50%;
      background: #ef4444;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 10px 25px rgba(239, 68, 68, 0.5);
      transition: transform 0.2s ease;
    }}
    .play-btn svg {{
      width: 30px;
      height: 30px;
      fill: #fff;
      margin-left: 4px;
    }}
    .overlay:hover .play-btn {{
      transform: scale(1.1);
    }}
    .badge {{
      font-size: 12px;
      font-weight: 600;
      padding: 6px 14px;
      border-radius: 9999px;
      background: rgba(0, 0, 0, 0.75);
      backdrop-filter: blur(8px);
      border: 1px solid rgba(255, 255, 255, 0.15);
      color: #e2e8f0;
    }}
  </style>
</head>
<body>
  <div class="backdrop"></div>
  <div class="card">
    <img class="thumb" src="/thumbnails/{vid_id}.jpg" alt="Video Cover" onerror="this.style.display='none'" />
    <a class="overlay" href="https://www.youtube.com/watch?v={vid_id}" target="_blank" rel="noopener noreferrer">
      <div class="play-btn">
        <svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
      </div>
      <div class="badge">Offline Reader Mode &bull; Click to open on YouTube</div>
    </a>
  </div>
</body>
</html>""".encode('utf-8')
            self.send_header('Content-Length', str(len(embed_html)))
            self.end_headers()
            self.wfile.write(embed_html)
            return

        # 4. Mock Clerk auth endpoints
        if raw_path.startswith(('/v1/client', '/v1/environment', '/v1/dev_browser')):
            self.send_response(HTTPStatus.OK)
            self.send_header('Content-Type', 'application/json')
            resp = b'{"response":{"client":null}}'
            self.send_header('Content-Length', str(len(resp)))
            self.end_headers()
            self.wfile.write(resp)
            return

        # 5. Mock analytics endpoints
        if raw_path.startswith(('/_vercel', '/va/', '/v1/')):
            self.send_response(HTTPStatus.NO_CONTENT)
            self.send_header('Content-Length', '0')
            self.end_headers()
            return

        # 6. Mock API endpoints
        if raw_path.startswith('/api/'):
            self.send_response(HTTPStatus.OK)
            self.send_header('Content-Type', 'application/json')
            resp = b'{"status":"ok"}'
            self.send_header('Content-Length', str(len(resp)))
            self.end_headers()
            self.wfile.write(resp)
            return

        # 7. Handle RSC (React Server Component) Flight Requests
        is_rsc = ('_rsc' in parsed.query) or (self.headers.get('rsc') == '1')
        if is_rsc:
            rel_route = raw_path.strip('/')
            rel_route = BOOK_ALIASES.get(rel_route, rel_route)
            if not rel_route:
                rsc_candidates = [os.path.join(BASE_DIR, 'index.rsc')]
            else:
                rsc_candidates = [
                    os.path.join(BASE_DIR, rel_route + '.rsc'),
                    os.path.join(BASE_DIR, rel_route, 'index.rsc')
                ]
            for rc in rsc_candidates:
                if os.path.isfile(rc):
                    self.send_response(HTTPStatus.OK)
                    self.send_header('Content-Type', 'text/x-component')
                    self.send_header('Vary', 'rsc, next-router-state-tree, next-router-prefetch, next-router-segment-prefetch')
                    with open(rc, 'rb') as f:
                        data = f.read()
                    self.send_header('Content-Length', str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
                    return

            self.send_response(HTTPStatus.OK)
            self.send_header('Content-Type', 'text/x-component')
            default_rsc = b'1:"$Sreact.fragment"\n'
            self.send_header('Content-Length', str(len(default_rsc)))
            self.end_headers()
            self.wfile.write(default_rsc)
            return

        # 8. Clean paths & SPA routes
        rel_path = raw_path.lstrip('/')
        rel_path = BOOK_ALIASES.get(rel_path, rel_path)
        disk_path = os.path.join(BASE_DIR, rel_path)

        # Direct file check
        if os.path.isfile(disk_path):
            return self.serve_file(disk_path)

        # Clean .html route (e.g. /books -> /books.html)
        if os.path.isfile(disk_path + '.html'):
            return self.serve_file(disk_path + '.html')

        # Clean directory /index.html (e.g. /books/ -> /books/index.html)
        if os.path.isdir(disk_path):
            index_path = os.path.join(disk_path, 'index.html')
            if os.path.isfile(index_path):
                return self.serve_file(index_path)

        # Dynamic routes under /books/...
        if raw_path.startswith('/books/'):
            # Check if this was an exact catalog root request (/books or /books/)
            if raw_path.strip('/') == 'books':
                books_index = os.path.join(BASE_DIR, 'books', 'index.html')
                if os.path.isfile(books_index):
                    return self.serve_file(books_index)
            # If a specific book or chapter was requested but not found, serve a real book page rather than catalog
            default_book = os.path.join(BASE_DIR, 'books', 'spring-boot-full-course-2026.html')
            if os.path.isfile(default_book):
                return self.serve_file(default_book)

        # If asset request under _next/, thumbnails/, clerk/, return 404 if missing
        if raw_path.startswith(('/_next/', '/thumbnails/', '/clerk/')):
            self.send_error(HTTPStatus.NOT_FOUND, "Asset not found")
            return

        # Fallback to index.html for SPA client-side routing
        index_file = os.path.join(BASE_DIR, 'index.html')
        if os.path.isfile(index_file):
            return self.serve_file(index_file)

        self.send_error(HTTPStatus.NOT_FOUND, "File not found")

    def serve_file(self, full_path):
        ctype, _ = mimetypes.guess_type(full_path)
        if not ctype:
            ctype = 'application/octet-stream'

        try:
            file_size = os.path.getsize(full_path)

            # Range request handling (HTTP 206)
            range_header = self.headers.get('Range')
            if range_header:
                parts = range_header.replace('bytes=', '').split('-')
                start = int(parts[0]) if parts[0] else 0
                end = int(parts[1]) if len(parts) > 1 and parts[1] else file_size - 1
                if start >= file_size:
                    self.send_error(HTTPStatus.REQUESTED_RANGE_NOT_SATISFIABLE)
                    return
                length = end - start + 1

                self.send_response(HTTPStatus.PARTIAL_CONTENT)
                self.send_header('Content-Type', ctype)
                self.send_header('Content-Range', f"bytes {start}-{end}/{file_size}")
                self.send_header('Content-Length', str(length))
                self.end_headers()

                with open(full_path, 'rb') as f:
                    f.seek(start)
                    remaining = length
                    while remaining > 0:
                        chunk_size = min(65536, remaining)
                        chunk = f.read(chunk_size)
                        if not chunk:
                            break
                        self.wfile.write(chunk)
                        remaining -= len(chunk)
                return

            self.send_response(HTTPStatus.OK)
            self.send_header('Content-Type', ctype)
            self.send_header('Content-Length', str(file_size))
            self.end_headers()

            with open(full_path, 'rb') as f:
                while chunk := f.read(65536):
                    self.wfile.write(chunk)
        except (ConnectionResetError, BrokenPipeError, ConnectionAbortedError):
            pass
        except Exception as e:
            self.send_error(HTTPStatus.INTERNAL_SERVER_ERROR, str(e))


class ThreadedServer(ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def run_server():
    server = ThreadedServer(('127.0.0.1', PORT), PlayBookHandler)
    print(f"PlayBook Library offline server running at: http://localhost:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    run_server()
