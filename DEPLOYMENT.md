# Deploying to Vercel

This guide will help you deploy the Design & Go-to-Market Job Board to Vercel.

## Prerequisites

- A [Vercel account](https://vercel.com/signup) (free tier works)
- Git repository with your code (already set up)
- Vercel CLI (optional, but recommended)

## Deployment Options

### Option 1: Deploy via Vercel Dashboard (Easiest)

1. **Push your code to GitHub**
   - Your code is already pushed to the branch `claude/design-jobs-board-app-01MVRPJ79Nz1ks8fBnvSu9Eu`

2. **Import to Vercel**
   - Go to [Vercel Dashboard](https://vercel.com/dashboard)
   - Click "Add New..." → "Project"
   - Import your GitHub repository `newlegna/job-board`
   - Select the branch: `claude/design-jobs-board-app-01MVRPJ79Nz1ks8fBnvSu9Eu`

3. **Configure Project**
   - **Framework Preset**: Other
   - **Root Directory**: `./` (leave as default)
   - **Build Command**: Leave empty (static site)
   - **Output Directory**: Leave empty
   - **Install Command**: Leave empty

4. **Deploy**
   - Click "Deploy"
   - Vercel will automatically detect the `vercel.json` configuration
   - Your site will be live in ~1-2 minutes

5. **Your site will be available at:**
   ```
   https://job-board-<your-vercel-id>.vercel.app
   ```

### Option 2: Deploy via Vercel CLI

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Deploy from project directory**
   ```bash
   cd /home/user/job-board
   vercel
   ```

4. **Follow the prompts:**
   - Set up and deploy? **Y**
   - Which scope? (select your account)
   - Link to existing project? **N**
   - What's your project's name? **job-board**
   - In which directory is your code located? **./`**

5. **Deploy to production**
   ```bash
   vercel --prod
   ```

## Architecture on Vercel

### Frontend (Static)
- All HTML, CSS, JavaScript files are served as static assets
- Automatically deployed to Vercel's global CDN
- Instant loading worldwide

### Backend (Serverless Functions)
- Each file in `/api/` becomes a serverless endpoint:
  - `/api/jobs.py` → `https://your-site.vercel.app/api/jobs`
  - `/api/stats.py` → `https://your-site.vercel.app/api/stats`
  - `/api/health.py` → `https://your-site.vercel.app/api/health`

### Data Storage
- Job data is embedded in `/api/data.py`
- No database needed for deployment
- All data is compiled into the serverless functions

## How It Works

1. **Frontend Detection**: The `script.js` automatically detects the environment:
   - **Local**: Uses `http://localhost:5000/api`
   - **Production**: Uses `/api` (relative path to Vercel functions)

2. **Serverless Functions**: Python functions in `/api/` handle:
   - Job listing with filtering
   - Statistics calculation
   - Health checks

3. **CORS**: All API endpoints include proper CORS headers for cross-origin access

## Environment Variables (Optional)

If you want to add analytics or other services:

1. Go to your project in Vercel Dashboard
2. Settings → Environment Variables
3. Add variables like:
   - `ANALYTICS_ID`
   - `API_KEY`
   - etc.

## Updating the Deployment

### Method 1: Automatic (via Git)
- Push changes to your GitHub repository
- Vercel automatically redeploys

### Method 2: Manual (via CLI)
```bash
vercel --prod
```

## Custom Domain (Optional)

1. Go to Project Settings → Domains
2. Add your custom domain
3. Follow DNS configuration instructions
4. SSL is automatically configured

## Testing Your Deployment

After deployment, test the following URLs:

1. **Homepage**
   ```
   https://your-site.vercel.app/
   ```

2. **API Health Check**
   ```
   https://your-site.vercel.app/api/health
   ```

3. **API Jobs Endpoint**
   ```
   https://your-site.vercel.app/api/jobs
   ```

4. **API with Filters**
   ```
   https://your-site.vercel.app/api/jobs?category=design
   https://your-site.vercel.app/api/jobs?region=europe
   ```

5. **API Statistics**
   ```
   https://your-site.vercel.app/api/stats
   ```

## Troubleshooting

### Functions Not Working
- Check the Functions tab in Vercel Dashboard for error logs
- Ensure Python version compatibility (Vercel supports Python 3.9+)
- Check that CORS headers are properly set

### Static Files Not Loading
- Verify `vercel.json` is in the root directory
- Check that routes are configured correctly
- Look at the deployment logs in Vercel Dashboard

### API Returns 404
- Ensure files in `/api/` have the `.py` extension
- Check that each function has a `handler` class
- Verify the `vercel.json` routes configuration

## Project Structure for Vercel

```
job-board/
├── index.html              # Frontend entry point
├── styles.css              # Styling
├── script.js               # Frontend logic (auto-detects environment)
├── vercel.json            # Vercel configuration
├── api/                   # Serverless functions directory
│   ├── __init__.py       # Python package marker
│   ├── data.py           # Job data (embedded)
│   ├── jobs.py           # GET /api/jobs endpoint
│   ├── stats.py          # GET /api/stats endpoint
│   └── health.py         # GET /api/health endpoint
├── api_server.py         # Local Flask server (not deployed)
├── init_database.py      # Local DB setup (not deployed)
├── jobs.db               # SQLite DB (not deployed, gitignored)
└── README.md             # Project documentation
```

## Local Development vs Production

### Local Development
```bash
# Terminal 1: Start Flask API server
python3 api_server.py

# Terminal 2: Serve frontend
python3 -m http.server 8000

# Access at: http://localhost:8000
```

### Production (Vercel)
- Everything is serverless
- No need to run any servers
- Automatic scaling and CDN distribution
- Access at: https://your-site.vercel.app

## Cost

- **Free Tier** includes:
  - 100 GB bandwidth per month
  - 100 GB-hours serverless function execution
  - Automatic HTTPS
  - Global CDN
  - Unlimited deployments

Your job board should easily fit within the free tier limits.

## Next Steps After Deployment

1. **Set up custom domain** (optional)
2. **Add analytics** (Google Analytics, Vercel Analytics, etc.)
3. **Configure SEO metadata** in `index.html`
4. **Set up monitoring** via Vercel Dashboard
5. **Enable Web Vitals tracking** in Vercel

## Support

- [Vercel Documentation](https://vercel.com/docs)
- [Vercel Python Runtime](https://vercel.com/docs/functions/serverless-functions/runtimes/python)
- [Vercel Community](https://github.com/vercel/vercel/discussions)

---

**Your job board is now ready to deploy to Vercel!** 🚀
