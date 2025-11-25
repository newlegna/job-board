from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
from .data import JOBS_DATA

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Parse URL and query parameters
        parsed_url = urlparse(self.path)
        query_params = parse_qs(parsed_url.query)

        # Get filter parameters
        category = query_params.get('category', [None])[0]
        region = query_params.get('region', [None])[0]
        location_type = query_params.get('location_type', [None])[0]

        # Filter jobs
        filtered_jobs = JOBS_DATA.copy()

        if category:
            filtered_jobs = [job for job in filtered_jobs if job['category'] == category]

        if region:
            filtered_jobs = [job for job in filtered_jobs if job['region'] == region]

        if location_type:
            filtered_jobs = [job for job in filtered_jobs if job['locationType'] == location_type]

        # Send response
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

        self.wfile.write(json.dumps(filtered_jobs).encode())
        return

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        return
