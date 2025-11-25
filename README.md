# Design & Go-to-Market Job Board

A clean, modern web application showcasing design and go-to-market roles from the Hacker News "Who's Hiring" thread, filtered to exclude software engineering positions.

## Features

- **Curated Job Listings**: Focus on design, product management, and data analytics roles
- **Location Information**: Each job displays its location (Remote, US, Europe, etc.)
- **Interactive Filters**: Filter by role type and location
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Modern UI**: Clean, professional interface with smooth animations

## Job Categories

The board includes the following types of roles:

- **Design**: Product Designers, UX Designers, Senior Design roles
- **Product Management**: Product Managers, Head of Product, PM roles across various domains
- **Data & Analytics**: Data Analysts and Analytics roles

## How to Use

1. Open `index.html` in a web browser
2. Browse all available positions
3. Use the filters to narrow down by:
   - **Role Type**: Design, Product Management, or Data & Analytics
   - **Location**: Remote, United States, or Europe

## Project Structure

```
job-board/
├── index.html      # Main HTML structure
├── styles.css      # Styling and layout
├── script.js       # JavaScript for filtering and rendering
├── jobs.json       # Job data sourced from HN thread
└── README.md       # This file
```

## Data Source

Jobs are sourced from: [Hacker News "Who's Hiring" Thread](https://news.ycombinator.com/item?id=45800465)

The data has been curated to include only:
- Design roles
- Product management roles
- Data and analytics roles
- Go-to-market positions

Software engineering roles have been filtered out as requested.

## Technologies Used

- HTML5
- CSS3 (with CSS Variables and Grid)
- Vanilla JavaScript
- JSON for data storage

## Locations Included

The job board features positions from various locations:
- **Remote** (Global, US-based, Europe-based)
- **United States** (Buffalo, NY and other US locations)
- **Europe** (London, UK and pan-European remote positions)

## Running Locally

Simply open `index.html` in any modern web browser. No build process or server required.

For development with live reload, you can use:
```bash
# Using Python 3
python -m http.server 8000

# Using Node.js http-server
npx http-server
```

Then visit `http://localhost:8000` in your browser.
