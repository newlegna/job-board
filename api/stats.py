from http.server import BaseHTTPRequestHandler
import json
from .data import JOBS_DATA
from collections import Counter

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Calculate statistics
        total = len(JOBS_DATA)

        # Count by category
        categories = [job['category'] for job in JOBS_DATA]
        by_category = [{'category': cat, 'count': count} for cat, count in Counter(categories).items()]
        by_category.sort(key=lambda x: x['count'], reverse=True)

        # Count by region
        regions = [job['region'] for job in JOBS_DATA]
        by_region = [{'region': reg, 'count': count} for reg, count in Counter(regions).items()]
        by_region.sort(key=lambda x: x['count'], reverse=True)

        # Count by location type
        location_types = [job['locationType'] for job in JOBS_DATA]
        by_location_type = [{'location_type': lt, 'count': count} for lt, count in Counter(location_types).items()]
        by_location_type.sort(key=lambda x: x['count'], reverse=True)

        stats = {
            'total': total,
            'by_category': by_category,
            'by_region': by_region,
            'by_location_type': by_location_type
        }

        # Send response
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

        self.wfile.write(json.dumps(stats).encode())
        return

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        return
