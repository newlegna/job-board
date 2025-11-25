// Job board application
let allJobs = [];
let filteredJobs = [];

// API configuration - automatically detect environment
const API_BASE_URL = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1'
    ? 'http://localhost:5000/api'
    : '/api';

// DOM elements
const jobListingsContainer = document.getElementById('jobListings');
const jobCountElement = document.getElementById('jobCount');
const roleFilter = document.getElementById('roleFilter');
const locationFilter = document.getElementById('locationFilter');

// Load jobs on page load
async function loadJobs() {
    try {
        const response = await fetch(`${API_BASE_URL}/jobs`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        allJobs = await response.json();
        filteredJobs = allJobs;
        renderJobs();
        updateJobCount();
    } catch (error) {
        console.error('Error loading jobs:', error);
        jobListingsContainer.innerHTML = `
            <div class="no-results">
                <p>Error loading jobs from database.</p>
                <p>Make sure the API server is running: <code>python3 api_server.py</code></p>
            </div>
        `;
    }
}

// Render jobs to the page
function renderJobs() {
    if (filteredJobs.length === 0) {
        jobListingsContainer.innerHTML = '<div class="no-results">No jobs found matching your filters.</div>';
        return;
    }

    jobListingsContainer.innerHTML = filteredJobs.map(job => createJobCard(job)).join('');
}

// Create HTML for a job card
function createJobCard(job) {
    const categoryClass = `role-${job.category}`;
    const categoryLabel = job.category.charAt(0).toUpperCase() + job.category.slice(1);
    const salaryHTML = job.salary ? `<div class="salary">${job.salary}</div>` : '';

    return `
        <div class="job-card">
            <div class="job-header">
                <div>
                    <h2 class="company-name">${job.company}</h2>
                    <h3 class="job-title">${job.title}</h3>
                </div>
            </div>
            <div class="tags">
                <span class="tag ${categoryClass}">${categoryLabel}</span>
                <span class="tag ${job.locationType}">${job.location}</span>
            </div>
            <div class="job-details">
                <p>${job.description}</p>
                ${salaryHTML}
            </div>
        </div>
    `;
}

// Update job count display
function updateJobCount() {
    jobCountElement.textContent = filteredJobs.length;
}

// Filter jobs based on selected filters
function filterJobs() {
    const selectedRole = roleFilter.value;
    const selectedLocation = locationFilter.value;

    filteredJobs = allJobs.filter(job => {
        const roleMatch = selectedRole === 'all' || job.category === selectedRole;

        let locationMatch = true;
        if (selectedLocation !== 'all') {
            if (selectedLocation === 'remote') {
                locationMatch = job.locationType === 'remote' || job.locationType === 'hybrid';
            } else {
                locationMatch = job.region === selectedLocation;
            }
        }

        return roleMatch && locationMatch;
    });

    renderJobs();
    updateJobCount();
}

// Event listeners
roleFilter.addEventListener('change', filterJobs);
locationFilter.addEventListener('change', filterJobs);

// Initialize app
loadJobs();
