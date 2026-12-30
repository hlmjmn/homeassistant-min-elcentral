from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json, os, tempfile
DATA=Path('/data/state.json')
class Handler(SimpleHTTPRequestHandler):
 def do_GET(self):
  if self.path.rstrip('/').endswith('/api/state'):
   try: payload=DATA.read_bytes()
   except FileNotFoundError: payload=b'{}'
   self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(payload)));self.end_headers();self.wfile.write(payload);return
  if self.path in ('/','') or self.path.endswith('/'):
   self.path='/index.html'
  return super().do_GET()
 def do_POST(self):
  if not self.path.rstrip('/').endswith('/api/state'): self.send_error(404);return
  try:
   length=int(self.headers.get('Content-Length','0'))
   if length>10000000: self.send_error(413);return
   data=json.loads(self.rfile.read(length)); assert isinstance(data.get('value'),str)
   DATA.parent.mkdir(parents=True,exist_ok=True)
   fd,tmp=tempfile.mkstemp(dir=str(DATA.parent));os.close(fd)
   Path(tmp).write_text(json.dumps({'value':data['value']},ensure_ascii=False),encoding='utf-8');os.replace(tmp,DATA)
   self.send_response(204);self.end_headers()
  except Exception: self.send_error(400)
if __name__=='__main__':
 os.chdir('/app');ThreadingHTTPServer(('0.0.0.0',8099),Handler).serve_forever()
