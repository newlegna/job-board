import sqlite3
import json

# Database schema
CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS jobs (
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
"""

# Filtered job data from HN thread - Design, Product, Data, Marketing, Sales roles
JOBS_DATA = [
    {
        "company": "Zed Industries",
        "title": "Product Manager",
        "category": "product",
        "location": "Remote (North America, South America, Europe)",
        "location_type": "remote",
        "region": "global",
        "description": "Product Manager for code editor company with $42M funding. Help shape the future of collaborative code editing with operation-based version control.",
        "salary": None,
        "url": "https://zed.dev/jobs/pm",
        "tech_stack": None
    },
    {
        "company": "Zed Industries",
        "title": "Product Designer",
        "category": "design",
        "location": "Remote (North America, South America, Europe)",
        "location_type": "remote",
        "region": "global",
        "description": "Design role for high-quality code editor platform. Create exceptional user experiences for developers building the next generation of software.",
        "salary": None,
        "url": "https://zed.dev/jobs/product-designer",
        "tech_stack": None
    },
    {
        "company": "FetLife",
        "title": "Senior Product Designer",
        "category": "design",
        "location": "Remote",
        "location_type": "remote",
        "region": "global",
        "description": "Senior design role with focus on product design. Experience with HTML/CSS (Tailwind) is valuable. Help shape the user experience for a large community platform.",
        "salary": "$105,000 - $180,000 USD",
        "url": "https://fetlife.com/jobs/devops-engineer",
        "tech_stack": "HTML, CSS, Tailwind"
    },
    {
        "company": "FetLife",
        "title": "Product Manager - Events",
        "category": "product",
        "location": "Remote",
        "location_type": "remote",
        "region": "global",
        "description": "Product Manager focused on Events feature development. Drive product strategy and work with cross-functional teams to deliver impactful features.",
        "salary": "$65,000 - $145,000 USD",
        "url": "https://fetlife.com/jobs/devops-engineer",
        "tech_stack": None
    },
    {
        "company": "MaFi Games",
        "title": "2D Game UI/UX Designer",
        "category": "design",
        "location": "Remote",
        "location_type": "remote",
        "region": "global",
        "description": "UI/UX designer for 'Captain of Industry' factory simulation game. Indie studio with team from Google and Nvidia.",
        "salary": None,
        "url": "https://www.captain-of-industry.com/jobs",
        "tech_stack": "2D Design, Game UI"
    },
    {
        "company": "CrazyGames",
        "title": "Product Manager - Game Experience",
        "category": "product",
        "location": "Remote (Europe)",
        "location_type": "remote",
        "region": "europe",
        "description": "Product Manager role focused on game experience for a platform serving 50 million people per month. Shape the future of browser gaming.",
        "salary": None,
        "url": "https://crazygames.com/jobs",
        "tech_stack": None
    },
    {
        "company": "CrazyGames",
        "title": "Product Manager - Monetization",
        "category": "product",
        "location": "Remote (Europe)",
        "location_type": "remote",
        "region": "europe",
        "description": "Product Manager focused on monetization strategy for gaming platform. Drive revenue growth while maintaining user experience.",
        "salary": None,
        "url": "https://crazygames.com/jobs",
        "tech_stack": None
    },
    {
        "company": "CrazyGames",
        "title": "Data Analyst",
        "category": "data",
        "location": "Remote (Europe)",
        "location_type": "remote",
        "region": "europe",
        "description": "Data Analyst role for gaming analytics. Work with massive scale data from 50 million monthly users. Drive insights that shape product decisions.",
        "salary": None,
        "url": "https://crazygames.com/jobs",
        "tech_stack": "Analytics"
    },
    {
        "company": "CrazyGames",
        "title": "Programmatic Manager",
        "category": "marketing",
        "location": "Remote (Europe)",
        "location_type": "remote",
        "region": "europe",
        "description": "Programmatic Manager for browser gaming platform. Manage programmatic advertising for 50M+ monthly users.",
        "salary": None,
        "url": "https://crazygames.com/jobs",
        "tech_stack": None
    },
    {
        "company": "RepSpark",
        "title": "Product Manager - Integrations",
        "category": "product",
        "location": "Remote (US)",
        "location_type": "remote",
        "region": "us",
        "description": "Product Manager to own ERP connector roadmap for wholesale e-commerce platform. Drive integration strategy and partnerships.",
        "salary": "Estimated $80,000 - $130,000",
        "url": "https://repspark.com/jobs",
        "tech_stack": None
    },
    {
        "company": "PlantingSpace",
        "title": "Senior Product Manager",
        "category": "product",
        "location": "Remote (EU timezone)",
        "location_type": "remote",
        "region": "europe",
        "description": "Senior PM for AI system for analysts and scientists with symbolic reasoning. Work on probabilistic computing and program synthesis.",
        "salary": None,
        "url": "https://planting.space/joinus/",
        "tech_stack": None
    },
    {
        "company": "OpenRent",
        "title": "Senior UX/UI Developer",
        "category": "design",
        "location": "London, UK (Hybrid + Remote)",
        "location_type": "hybrid",
        "region": "europe",
        "description": "Senior UX role for property rental platform handling £50 billion worth of transactions. Hybrid work model with remote flexibility.",
        "salary": "£100,000+",
        "url": "https://www.openrent.co.uk/jobs",
        "tech_stack": "UX, UI Design"
    },
    {
        "company": "PhysicianX",
        "title": "Head of Product",
        "category": "product",
        "location": "Remote / Buffalo, NY",
        "location_type": "remote",
        "region": "us",
        "description": "Head of Product for physician career platform. Lead product strategy and team. Work with React, Next.js, and LLM technologies to transform healthcare careers.",
        "salary": "$160,000 - $250,000 + equity",
        "url": "https://physicianx.com/jobs",
        "tech_stack": "React, Next.js, LLM"
    },
    {
        "company": "Modash",
        "title": "Technical Customer Success Manager",
        "category": "sales",
        "location": "Toronto, ON Canada",
        "location_type": "onsite",
        "region": "us",
        "description": "Technical Customer Success Manager for influencer marketing platform. €11M Series A funded company, 65-person team.",
        "salary": None,
        "url": "https://www.modash.io/careers",
        "tech_stack": None
    },
    {
        "company": "Modash",
        "title": "Account Executive",
        "category": "sales",
        "location": "Toronto, ON Canada",
        "location_type": "onsite",
        "region": "us",
        "description": "Account Executive for influencer marketing platform serving Shopify ecosystem. Series A funded with €11M raised.",
        "salary": None,
        "url": "https://www.modash.io/careers",
        "tech_stack": None
    },
    {
        "company": "Curacel",
        "title": "Senior Full-Stack Product Manager",
        "category": "product",
        "location": "Hybrid (Nigeria, Ghana, Kenya, Egypt, Morocco, South Africa)",
        "location_type": "hybrid",
        "region": "africa",
        "description": "Senior Product Manager for financial services AI infrastructure in emerging markets. YC W21 company.",
        "salary": "$7,000 - $9,000 monthly",
        "url": "https://www.ycombinator.com/companies/curacel/jobs",
        "tech_stack": None
    },
    {
        "company": "Quobyte",
        "title": "Sales Engineer",
        "category": "sales",
        "location": "Santa Clara, CA / Berlin, Germany (Onsite)",
        "location_type": "onsite",
        "region": "us",
        "description": "Sales Engineer for highly scalable fault-tolerant software storage. Parallel file system delivering 100s of GB/s performance.",
        "salary": None,
        "url": "https://quobyte.com/careers",
        "tech_stack": None
    },
    {
        "company": "FusionAuth",
        "title": "Senior Developer Advocate",
        "category": "marketing",
        "location": "Remote or Denver, CO",
        "location_type": "remote",
        "region": "us",
        "description": "Developer Advocate for authentication and authorization platform. Self-hosted or cloud deployment focus.",
        "salary": None,
        "url": "https://fusionauth.io/careers/",
        "tech_stack": "OAuth, SAML, OIDC"
    },
    {
        "company": "Oneleet",
        "title": "Security Program Manager",
        "category": "product",
        "location": "Remote (US & NATO Countries)",
        "location_type": "remote",
        "region": "us",
        "description": "Security Program Manager for all-in-one cybersecurity startup. YC S22, Series A funded. Work on ASM, Code Scanner, Device Monitoring.",
        "salary": None,
        "url": "https://oneleet.com/careers",
        "tech_stack": None
    },
    {
        "company": "Tufalabs",
        "title": "Chief Operating Officer",
        "category": "operations",
        "location": "Zurich, Switzerland (Onsite)",
        "location_type": "onsite",
        "region": "europe",
        "description": "COO for independent AI research lab focused on LLM development and AI safety. Help scale operations.",
        "salary": "100,000 - 130,000 CHF",
        "url": "https://tufalabs.ai",
        "tech_stack": None
    }
]

def init_database():
    """Initialize the SQLite database and populate with job data"""
    conn = sqlite3.connect('jobs.db')
    cursor = conn.cursor()

    # Create table
    cursor.execute(CREATE_TABLE_SQL)

    # Clear existing data
    cursor.execute("DELETE FROM jobs")

    # Insert job data
    for job in JOBS_DATA:
        cursor.execute("""
            INSERT INTO jobs (company, title, category, location, location_type, region, description, salary, url, tech_stack)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            job["company"],
            job["title"],
            job["category"],
            job["location"],
            job["location_type"],
            job["region"],
            job["description"],
            job["salary"],
            job["url"],
            job["tech_stack"]
        ))

    conn.commit()
    count = cursor.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
    conn.close()

    print(f"Database initialized successfully with {count} jobs!")
    return count

if __name__ == "__main__":
    init_database()
