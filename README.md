# Design & Go-to-Market Job Board

A modern web application showcasing design and go-to-market roles from the Hacker News "Who's Hiring" thread, connected to a SQLite database with a REST API backend.

**🚀 Ready to deploy on Vercel!** See [DEPLOYMENT.md](DEPLOYMENT.md) for deployment instructions.

## Features

- **Database-Powered**: SQLite database with 20+ curated job listings
- **REST API**: Flask backend serving jobs via RESTful endpoints
- **Interactive Filters**: Filter by role type and location
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Modern UI**: Clean, professional interface with smooth animations
- **Real-time Data**: Jobs served directly from database

## Job Categories

The board includes the following types of roles (engineering roles excluded):

- **Design**: Product Designers, UX/UI Designers, Game UI/UX Designers
- **Product Management**: Product Managers, Head of Product, Senior PM roles
- **Data & Analytics**: Data Analysts and Analytics roles
- **Marketing**: Developer Advocates, Programmatic Managers
- **Sales**: Account Executives, Sales Engineers, Technical CSMs
- **Operations**: COO and operational roles

## Technology Stack

### Frontend
- HTML5
- CSS3 (with CSS Variables and Grid)
- Vanilla JavaScript (Fetch API)

### Backend
- Python 3.11+
- Flask (REST API)
- Flask-CORS (Cross-Origin Resource Sharing)
- SQLite3 (Database)

## Project Structure

```
job-board/
├── index.html          # Frontend HTML structure
├── styles.css          # CSS styling and layout
├── script.js           # Frontend JavaScript (auto-detects API URL)
├── vercel.json         # Vercel deployment configuration
├── api/                # Serverless API functions (for Vercel)
│   ├── __init__.py     # Python package marker
│   ├── data.py         # Job data (embedded for serverless)
│   ├── jobs.py         # GET /api/jobs endpoint
│   ├── stats.py        # GET /api/stats endpoint
│   └── health.py       # GET /api/health endpoint
├── api_server.py       # Flask REST API server (local development)
├── init_database.py    # Database initialization script (local)
├── jobs.db             # SQLite database (local only, gitignored)
├── requirements.txt    # Python dependencies (for local dev)
├── README.md           # This file
└── DEPLOYMENT.md       # Vercel deployment guide
```

## Setup and Installation

### 1. Install Dependencies

```bash
pip3 install -r requirements.txt
```

### 2. Initialize Database

```bash
python3 init_database.py
```

This creates `jobs.db` and populates it with 20 curated job listings.

### 3. Start the API Server

```bash
python3 api_server.py
```

The API server will start on `http://localhost:5000`

### 4. Open the Web Application

Open `index.html` in your web browser, or serve it using a local web server:

```bash
# Option 1: Python HTTP server
python3 -m http.server 8000

# Option 2: Using any other web server
# Then visit http://localhost:8000
```

## Deployment

### Deploy to Vercel (Recommended)

This project is ready to deploy to Vercel with zero configuration:

1. Push your code to GitHub
2. Import the repository in [Vercel Dashboard](https://vercel.com/dashboard)
3. Deploy with one click

The project includes:
- Serverless API functions in `/api/`
- Automatic environment detection in frontend
- CORS-enabled endpoints
- Static asset optimization

**📖 Full deployment guide: [DEPLOYMENT.md](DEPLOYMENT.md)**

### Deploy to Other Platforms

The application can also be deployed to:
- **Netlify**: Use Netlify Functions for the API
- **Railway**: Deploy the Flask backend
- **Heroku**: Use the Flask app with Gunicorn
- **AWS**: S3 + Lambda + API Gateway

## API Endpoints

The Flask backend provides the following REST API endpoints:

### GET `/api/jobs`
Get all jobs with optional filtering

**Query Parameters:**
- `category` - Filter by job category (design, product, data, marketing, sales, operations)
- `region` - Filter by region (global, us, europe, africa)
- `location_type` - Filter by location type (remote, hybrid, onsite)

**Example:**
```bash
curl http://localhost:5000/api/jobs?category=design&region=us
```

### GET `/api/jobs/<id>`
Get a specific job by ID

**Example:**
```bash
curl http://localhost:5000/api/jobs/1
```

### GET `/api/stats`
Get statistics about jobs in the database

**Returns:**
- Total job count
- Jobs by category
- Jobs by region
- Jobs by location type

**Example:**
```bash
curl http://localhost:5000/api/stats
```

### GET `/api/health`
Health check endpoint

### GET `/`
API information and available endpoints

## Database Schema

```sql
CREATE TABLE jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company TEXT NOT NULL,
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    location TEXT NOT NULL,
    location_type TEXT NOT NULL,
    region TEXT NOT NULL,
    description TEXT,
    salary TEXT,
    url TEXT,
    tech_stack TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Data Source

Jobs are sourced from: [Hacker News "Who's Hiring" Thread (November 2025)](https://news.ycombinator.com/item?id=45800465)

The data has been curated to include only non-engineering roles:
- Design roles
- Product management roles
- Data and analytics roles
- Marketing roles
- Sales roles
- Operations roles

**All software engineering roles have been filtered out.**

## Geographic Coverage

The job board features positions from:
- **Remote** - Global, US-based, Europe-based positions
- **United States** - Buffalo, Toronto, Santa Clara, and more
- **Europe** - London, Zurich, Amsterdam, and remote EU positions
- **Africa** - Nigeria, Ghana, Kenya, Egypt, Morocco, South Africa

## Job Count Breakdown

- **Design**: 4 positions
- **Product**: 8 positions
- **Data & Analytics**: 1 position
- **Marketing**: 2 positions
- **Sales**: 4 positions
- **Operations**: 1 position

**Total: 20 curated positions**

## Development

### Adding New Jobs

Edit `init_database.py` and add new job entries to the `JOBS_DATA` list, then run:

```bash
python3 init_database.py
```

This will recreate the database with updated data.

### Testing the API

```bash
# Get all jobs
curl http://localhost:5000/api/jobs

# Get design jobs only
curl http://localhost:5000/api/jobs?category=design

# Get remote jobs in Europe
curl http://localhost:5000/api/jobs?region=europe&location_type=remote

# Get statistics
curl http://localhost:5000/api/stats
```

## Troubleshooting

**Frontend shows "Error loading jobs from database":**
- Make sure the API server is running: `python3 api_server.py`
- Check that the database exists: `ls -lh jobs.db`
- Verify the API is accessible: `curl http://localhost:5000/api/health`

**Database not found:**
- Run the initialization script: `python3 init_database.py`

**CORS errors:**
- The API server includes Flask-CORS to handle cross-origin requests
- Make sure you're accessing the frontend through a web server (not file://)

## License

Data sourced from Hacker News community postings.
