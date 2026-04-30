// ------------------------------
// Wait until page loads
// ------------------------------
window.addEventListener('DOMContentLoaded', () => {

    // 1. Display custom welcome message if user name exists
    const userName = document.body.dataset.username; // Flask can pass this as <body data-username="{{ name }}">
    if (userName) {
        const welcomeDiv = document.createElement('div');
        welcomeDiv.innerHTML = `<h3>Welcome, ${userName}!</h3>`;
        welcomeDiv.style.color = '#1976d2';
        welcomeDiv.style.marginBottom = '20px';
        welcomeDiv.style.fontFamily = 'Arial, sans-serif';
        document.body.prepend(welcomeDiv);
    }

    // 2. Add button loading effect
    const buttons = document.querySelectorAll('button');
    buttons.forEach(button => {
        button.addEventListener('click', () => {
            button.disabled = true;
            const originalText = button.innerText;
            button.innerText = 'Processing...';
            setTimeout(() => {
                button.innerText = originalText;
                button.disabled = false;
            }, 1000); // Simulate loading delay
        });
    });

    // 3. Form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', (e) => {
            const inputs = form.querySelectorAll('input, textarea, select');
            let valid = true;
            inputs.forEach(input => {
                if (!input.value) {
                    input.style.borderColor = 'red';
                    valid = false;
                } else {
                    input.style.borderColor = '#ccc';
                }
            });

            // Extra check for complaint/ reason textarea length
            const textarea = form.querySelector('textarea');
            if (textarea && textarea.value.length < 15) {
                alert('Please provide a more detailed description (at least 15 characters).');
                textarea.style.borderColor = 'red';
                valid = false;
            }

            if (!valid) {
                e.preventDefault();
                alert('Please fill all required fields correctly.');
            }
        });
    });

    // 4. Dynamic status coloring for admin panel
    const adminParagraphs = document.querySelectorAll('body p');
    adminParagraphs.forEach(p => {
        const text = p.innerText.toLowerCase();
        if (text.includes('pending')) {
            p.style.backgroundColor = '#ffebee'; // Light red
            p.style.borderLeft = '5px solid #f44336';
        } else if (text.includes('resolved') || text.includes('approved')) {
            p.style.backgroundColor = '#e8f5e9'; // Light green
            p.style.borderLeft = '5px solid #4caf50';
        } else {
            p.style.backgroundColor = '#fffde7'; // Light yellow for others
            p.style.borderLeft = '5px solid #ffeb3b';
        }
    });

    // 5. Auto-focus first input on forms
    forms.forEach(form => {
        const firstInput = form.querySelector('input, select, textarea');
        if (firstInput) firstInput.focus();
    });

});

// Main JavaScript for Smart Campus Homepage

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    initTooltips();
    
    // Initialize counters
    initCounters();
    
    // Smooth scrolling for anchor links
    initSmoothScroll();
    
    // Navbar scroll effect
    initNavbarScroll();
    
    // Form validation
    initFormValidation();
    
    // Parallax effect
    initParallax();
    
    // Floating cards interaction
    initFloatingCards();
    
    // Theme toggle (optional)
    initThemeToggle();
    
    // Typing effect for hero title
    initTypingEffect();
});

// Tooltips initialization
function initTooltips() {
    const tooltips = document.querySelectorAll('[data-tooltip]');
    tooltips.forEach(element => {
        element.addEventListener('mouseenter', showTooltip);
        element.addEventListener('mouseleave', hideTooltip);
    });
}

function showTooltip(e) {
    const tooltipText = this.getAttribute('data-tooltip');
    const tooltip = document.createElement('div');
    tooltip.className = 'tooltip';
    tooltip.textContent = tooltipText;
    document.body.appendChild(tooltip);
    
    const rect = this.getBoundingClientRect();
    tooltip.style.left = `${rect.left + rect.width / 2 - tooltip.offsetWidth / 2}px`;
    tooltip.style.top = `${rect.top - tooltip.offsetHeight - 10}px`;
}

function hideTooltip() {
    const tooltip = document.querySelector('.tooltip');
    if (tooltip) {
        tooltip.remove();
    }
}

// Animated counters
function initCounters() {
    const counters = document.querySelectorAll('.stat-number');
    const speed = 200; // Lower is faster
    
    counters.forEach(counter => {
        const updateCount = () => {
            const target = parseInt(counter.getAttribute('data-count'));
            const count = parseInt(counter.innerText);
            const increment = Math.ceil(target / speed);
            
            if (count < target) {
                counter.innerText = count + increment;
                setTimeout(updateCount, 1);
            } else {
                counter.innerText = target;
            }
        };
        
        // Start counter when in viewport
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    updateCount();
                    observer.unobserve(entry.target);
                }
            });
        });
        
        observer.observe(counter);
    });
}

// Smooth scrolling
function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                window.scrollTo({
                    top: targetElement.offsetTop - 80,
                    behavior: 'smooth'
                });
            }
        });
    });
}

// Navbar scroll effect
function initNavbarScroll() {
    const navbar = document.querySelector('.navbar');
    let lastScroll = 0;
    
    window.addEventListener('scroll', () => {
        const currentScroll = window.pageYOffset;
        
        if (currentScroll <= 0) {
            navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.1)';
            return;
        }
        
        if (currentScroll > lastScroll && currentScroll > 100) {
            // Scroll down
            navbar.style.transform = 'translateY(-100%)';
        } else {
            // Scroll up
            navbar.style.transform = 'translateY(0)';
            navbar.style.boxShadow = '0 5px 20px rgba(0, 0, 0, 0.1)';
        }
        
        lastScroll = currentScroll;
    });
}

// Form validation
function initFormValidation() {
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const inputs = this.querySelectorAll('input[required], textarea[required]');
            let isValid = true;
            
            inputs.forEach(input => {
                if (!input.value.trim()) {
                    isValid = false;
                    input.classList.add('error');
                    
                    // Add error message
                    if (!input.nextElementSibling?.classList.contains('error-message')) {
                        const errorMsg = document.createElement('span');
                        errorMsg.className = 'error-message';
                        errorMsg.textContent = 'This field is required';
                        input.parentNode.appendChild(errorMsg);
                    }
                } else {
                    input.classList.remove('error');
                    const errorMsg = input.nextElementSibling;
                    if (errorMsg?.classList.contains('error-message')) {
                        errorMsg.remove();
                    }
                }
            });
            
            if (isValid) {
                // Form submission logic here
                console.log('Form submitted successfully!');
                this.reset();
                
                // Show success message
                showNotification('Form submitted successfully!', 'success');
            }
        });
    });
}

// Parallax effect
function initParallax() {
    window.addEventListener('scroll', () => {
        const scrolled = window.pageYOffset;
        const parallaxElements = document.querySelectorAll('.parallax');
        
        parallaxElements.forEach(element => {
            const speed = element.dataset.speed || 0.5;
            element.style.transform = `translateY(${scrolled * speed}px)`;
        });
    });
}

// Floating cards interaction
function initFloatingCards() {
    const cards = document.querySelectorAll('.floating-card');
    const container = document.querySelector('.hero-image');
    
    if (!container) return;
    
    cards.forEach(card => {
        card.addEventListener('mouseenter', () => {
            cards.forEach(c => {
                if (c !== card) {
                    c.style.transform = 'scale(0.95)';
                    c.style.opacity = '0.8';
                }
            });
            card.style.transform = 'scale(1.1) translateY(-10px)';
            card.style.zIndex = '10';
        });
        
        card.addEventListener('mouseleave', () => {
            cards.forEach(c => {
                c.style.transform = '';
                c.style.opacity = '';
                c.style.zIndex = '';
            });
        });
    });
}

// Theme toggle (optional)
function initThemeToggle() {
    const themeToggle = document.getElementById('theme-toggle');
    if (!themeToggle) return;
    
    themeToggle.addEventListener('click', () => {
        document.body.classList.toggle('dark-theme');
        
        // Save preference
        const isDark = document.body.classList.contains('dark-theme');
        localStorage.setItem('theme', isDark ? 'dark' : 'light');
        
        // Update toggle icon
        const icon = themeToggle.querySelector('i');
        if (isDark) {
            icon.classList.remove('fa-moon');
            icon.classList.add('fa-sun');
        } else {
            icon.classList.remove('fa-sun');
            icon.classList.add('fa-moon');
        }
    });
    
    // Load saved theme
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark') {
        document.body.classList.add('dark-theme');
        const icon = themeToggle.querySelector('i');
        icon.classList.remove('fa-moon');
        icon.classList.add('fa-sun');
    }
}

// Typing effect for hero title
function initTypingEffect() {
    const heroTitle = document.querySelector('.hero-title');
    if (!heroTitle) return;
    
    const text = heroTitle.textContent;
    heroTitle.textContent = '';
    
    let i = 0;
    const speed = 50;
    
    function typeWriter() {
        if (i < text.length) {
            heroTitle.textContent += text.charAt(i);
            i++;
            setTimeout(typeWriter, speed);
        }
    }
    
    // Start typing when hero section is in view
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                typeWriter();
                observer.unobserve(entry.target);
            }
        });
    });
    
    observer.observe(heroTitle);
}

// Notification system
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <div class="notification-content">
            <i class="fas fa-${type === 'success' ? 'check-circle' : 'info-circle'}"></i>
            <span>${message}</span>
        </div>
        <button class="notification-close">
            <i class="fas fa-times"></i>
        </button>
    `;
    
    document.body.appendChild(notification);
    
    // Add styles
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'success' ? '#28a745' : '#17a2b8'};
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        z-index: 9999;
        animation: slideIn 0.3s ease;
    `;
    
    const closeBtn = notification.querySelector('.notification-close');
    closeBtn.addEventListener('click', () => {
        notification.style.animation = 'slideOut 0.3s ease forwards';
        setTimeout(() => notification.remove(), 300);
    });
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        if (notification.parentNode) {
            notification.style.animation = 'slideOut 0.3s ease forwards';
            setTimeout(() => notification.remove(), 300);
        }
    }, 5000);
}

// Add CSS for animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
    
    .error {
        border-color: #dc3545 !important;
    }
    
    .error-message {
        color: #dc3545;
        font-size: 0.875rem;
        margin-top: 0.25rem;
        display: block;
    }
    
    .dark-theme {
        background-color: #121212;
        color: #e0e0e0;
    }
    
    .dark-theme .navbar {
        background: rgba(18, 18, 18, 0.95);
    }
    
    .dark-theme .feature-card,
    .dark-theme .floating-card {
        background: #1e1e1e;
        color: #e0e0e0;
    }
`;
document.head.appendChild(style);


// Dashboard JavaScript

let activityChart = null;
let statusChart = null;

// Initialize dashboard
function initDashboard() {
    // Sidebar toggle
    const sidebarToggle = document.getElementById('sidebarToggle');
    const sidebar = document.querySelector('.sidebar');
    const overlay = document.createElement('div');
    overlay.className = 'overlay';
    document.body.appendChild(overlay);

    if (sidebarToggle) {
        sidebarToggle.addEventListener('click', () => {
            sidebar.classList.toggle('active');
            overlay.classList.toggle('active');
        });

        overlay.addEventListener('click', () => {
            sidebar.classList.remove('active');
            overlay.classList.remove('active');
        });
    }

    // Sidebar menu navigation
    const menuLinks = document.querySelectorAll('.menu-link');
    const pages = document.querySelectorAll('.page');
    
    menuLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            if (link.getAttribute('href') === '#') {
                e.preventDefault();
                
                // Get page to show
                const pageId = link.getAttribute('data-page') + 'Page';
                const targetPage = document.getElementById(pageId);
                
                if (targetPage) {
                    // Hide all pages
                    pages.forEach(page => {
                        page.classList.remove('active');
                    });
                    
                    // Show target page
                    targetPage.classList.add('active');
                    
                    // Update active menu item
                    menuLinks.forEach(l => l.classList.remove('active'));
                    link.classList.add('active');
                    
                    // Load page content if needed
                    loadPageContent(link.getAttribute('data-page'));
                    
                    // Close sidebar on mobile
                    if (window.innerWidth < 992) {
                        sidebar.classList.remove('active');
                        overlay.classList.remove('active');
                    }
                }
            }
        });
    });

    // Notification bell toggle
    const notificationBell = document.getElementById('notificationBell');
    if (notificationBell) {
        notificationBell.addEventListener('click', (e) => {
            e.stopPropagation();
            const dropdown = notificationBell.querySelector('.notification-dropdown');
            dropdown.classList.toggle('show');
        });

        // Close notification dropdown when clicking elsewhere
        document.addEventListener('click', (e) => {
            if (!notificationBell.contains(e.target)) {
                const dropdown = notificationBell.querySelector('.notification-dropdown');
                dropdown.classList.remove('show');
            }
        });

        // Mark all as read
        const markAllReadBtn = notificationBell.querySelector('.mark-all-read');
        if (markAllReadBtn) {
            markAllReadBtn.addEventListener('click', () => {
                const unreadItems = notificationBell.querySelectorAll('.notification-item.unread');
                unreadItems.forEach(item => {
                    item.classList.remove('unread');
                });
                
                // Update notification count
                const notificationCount = notificationBell.querySelector('.notification-count');
                notificationCount.style.display = 'none';
                
                showToast('All notifications marked as read');
            });
        }
    }

    // User dropdown toggle
    const userDropdown = document.getElementById('userDropdown');
    if (userDropdown) {
        const dropdownToggle = userDropdown.querySelector('.dropdown-toggle');
        dropdownToggle.addEventListener('click', (e) => {
            e.stopPropagation();
            const dropdownMenu = userDropdown.querySelector('.dropdown-menu');
            dropdownMenu.classList.toggle('show');
        });

        // Close dropdown when clicking elsewhere
        document.addEventListener('click', (e) => {
            if (!userDropdown.contains(e.target)) {
                const dropdownMenu = userDropdown.querySelector('.dropdown-menu');
                dropdownMenu.classList.remove('show');
            }
        });
    }

    // Quick action buttons
    const viewHistoryBtn = document.getElementById('viewHistory');
    if (viewHistoryBtn) {
        viewHistoryBtn.addEventListener('click', (e) => {
            e.preventDefault();
            // Navigate to complaints page and show all
            document.querySelectorAll('.page').forEach(page => page.classList.remove('active'));
            document.getElementById('complaintsPage').classList.add('active');
            
            // Update active menu
            document.querySelectorAll('.menu-link').forEach(link => link.classList.remove('active'));
            document.querySelector('.menu-link[data-page="complaints"]').classList.add('active');
            
            showToast('Showing all complaint history');
        });
    }

    const viewAnnouncementsBtn = document.getElementById('viewAnnouncements');
    if (viewAnnouncementsBtn) {
        viewAnnouncementsBtn.addEventListener('click', (e) => {
            e.preventDefault();
            // Scroll to announcements section
            document.querySelector('.announcements').scrollIntoView({ behavior: 'smooth' });
            showToast('Viewing announcements');
        });
    }

    // Card action buttons
    document.querySelectorAll('.action-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.stopPropagation();
            if (btn.querySelector('.fa-sync-alt')) {
                btn.classList.add('fa-spin');
                setTimeout(() => {
                    btn.classList.remove('fa-spin');
                    showToast('Data refreshed');
                }, 1000);
            }
        });
    });

    // View details buttons
    document.querySelectorAll('.complaint-action, .resource-action').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.stopPropagation();
            const item = btn.closest('.complaint-item, .resource-item');
            const title = item.querySelector('h4').textContent;
            showToast(`Viewing details for: ${title}`);
        });
    });

    // Time select change
    document.querySelectorAll('.time-select').forEach(select => {
        select.addEventListener('change', function() {
            showToast(`Time period changed to: ${this.value}`);
            // Here you would typically reload chart data
        });
    });

    // View all links
    document.querySelectorAll('.view-all').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const cardTitle = link.closest('.card-header').querySelector('h3').textContent;
            showToast(`Viewing all ${cardTitle.toLowerCase()}`);
        });
    });

    // Initialize charts
    initDashboardCharts();

    // Load initial page content
    loadPageContent('dashboard');
}

// Initialize charts
function initDashboardCharts() {
    // Activity Chart
    const activityCtx = document.getElementById('activityChart');
    if (activityCtx) {
        // Destroy previous chart instance if exists
        if (activityChart) {
            activityChart.destroy();
        }

        activityChart = new Chart(activityCtx, {
            type: 'line',
            data: {
                labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                datasets: [
                    {
                        label: 'Complaints',
                        data: [12, 19, 8, 15, 12, 10, 7],
                        borderColor: '#4361ee',
                        backgroundColor: 'rgba(67, 97, 238, 0.1)',
                        borderWidth: 2,
                        tension: 0.4,
                        fill: true
                    },
                    {
                        label: 'Resources',
                        data: [5, 8, 6, 12, 9, 4, 3],
                        borderColor: '#7209b7',
                        backgroundColor: 'rgba(114, 9, 183, 0.1)',
                        borderWidth: 2,
                        tension: 0.4,
                        fill: true
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'top',
                        labels: {
                            padding: 20,
                            usePointStyle: true
                        }
                    },
                    tooltip: {
                        mode: 'index',
                        intersect: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: {
                            drawBorder: false
                        },
                        ticks: {
                            stepSize: 5
                        }
                    },
                    x: {
                        grid: {
                            display: false
                        }
                    }
                }
            }
        });
    }

    // Status Chart
    const statusCtx = document.getElementById('statusChart');
    if (statusCtx) {
        // Destroy previous chart instance if exists
        if (statusChart) {
            statusChart.destroy();
        }

        statusChart = new Chart(statusCtx, {
            type: 'doughnut',
            data: {
                labels: ['Pending', 'In Progress', 'Resolved', 'Approved', 'Rejected'],
                datasets: [{
                    data: [12, 8, 15, 10, 3],
                    backgroundColor: [
                        '#fff3cd',
                        '#cce5ff',
                        '#d4edda',
                        '#d1ecf1',
                        '#f8d7da'
                    ],
                    borderColor: [
                        '#856404',
                        '#004085',
                        '#155724',
                        '#0c5460',
                        '#721c24'
                    ],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'right',
                        labels: {
                            padding: 20,
                            usePointStyle: true
                        }
                    }
                },
                cutout: '70%'
            }
        });
    }
}

// Load page content dynamically
function loadPageContent(page) {
    const loadingElements = document.querySelectorAll('.loading');
    
    switch(page) {
        case 'complaints':
            // Simulate loading complaints data
            setTimeout(() => {
                const complaintsPage = document.getElementById('complaintsPage');
                complaintsPage.innerHTML = `
                    <div class="page-header">
                        <h2>My Complaints</h2>
                        <button class="btn btn-primary" onclick="location.href='/complaint'">
                            <i class="fas fa-plus"></i> Submit New Complaint
                        </button>
                    </div>
                    <div class="complaints-container">
                        <div class="filters">
                            <div class="filter-group">
                                <label>Status:</label>
                                <select class="filter-select">
                                    <option>All</option>
                                    <option>Pending</option>
                                    <option>In Progress</option>
                                    <option>Resolved</option>
                                </select>
                            </div>
                            <div class="filter-group">
                                <label>Sort by:</label>
                                <select class="filter-select">
                                    <option>Newest First</option>
                                    <option>Oldest First</option>
                                    <option>Status</option>
                                </select>
                            </div>
                            <div class="search-box">
                                <input type="text" placeholder="Search complaints...">
                                <button class="search-btn">
                                    <i class="fas fa-search"></i>
                                </button>
                            </div>
                        </div>
                        <div class="complaints-table">
                            <table>
                                <thead>
                                    <tr>
                                        <th>ID</th>
                                        <th>Category</th>
                                        <th>Description</th>
                                        <th>Status</th>
                                        <th>Date</th>
                                        <th>Actions</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    ${generateComplaintsTable()}
                                </tbody>
                            </table>
                        </div>
                    </div>
                `;
                initializeComplaintsPage();
            }, 500);
            break;
            
        case 'resources':
            // Simulate loading resources data
            setTimeout(() => {
                const resourcesPage = document.getElementById('resourcesPage');
                resourcesPage.innerHTML = `
                    <div class="page-header">
                        <h2>Resource Requests</h2>
                        <button class="btn btn-primary" onclick="location.href='/resources'">
                            <i class="fas fa-plus"></i> Request New Resource
                        </button>
                    </div>
                    <div class="resources-container">
                        <div class="stats-cards">
                            <div class="stat-card">
                                <h3>5</h3>
                                <p>Pending Requests</p>
                            </div>
                            <div class="stat-card">
                                <h3>12</h3>
                                <p>Approved Requests</p>
                            </div>
                            <div class="stat-card">
                                <h3>3</h3>
                                <p>Rejected Requests</p>
                            </div>
                        </div>
                        <div class="resources-table">
                            <table>
                                <thead>
                                    <tr>
                                        <th>Resource</th>
                                        <th>Reason</th>
                                        <th>Status</th>
                                        <th>Request Date</th>
                                        <th>Actions</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    ${generateResourcesTable()}
                                </tbody>
                            </table>
                        </div>
                    </div>
                `;
                initializeResourcesPage();
            }, 500);
            break;
            
        case 'profile':
            // Load profile data
            setTimeout(() => {
                const profilePage = document.getElementById('profilePage');
                profilePage.querySelector('.profile-container').innerHTML = `
                    <div class="profile-card">
                        <div class="profile-header">
                            <div class="profile-avatar-large">
                                <i class="fas fa-user-graduate"></i>
                            </div>
                            <div class="profile-info">
                                <h3>{{ name }}</h3>
                                <p class="profile-email">{{ email }}</p>
                                <p class="profile-role">Student</p>
                            </div>
                            <button class="btn btn-outline">
                                <i class="fas fa-edit"></i> Edit Profile
                            </button>
                        </div>
                        
                        <div class="profile-details">
                            <div class="detail-section">
                                <h4>Personal Information</h4>
                                <div class="detail-grid">
                                    <div class="detail-item">
                                        <label>Student ID</label>
                                        <p>{{ user_id }}</p>
                                    </div>
                                    <div class="detail-item">
                                        <label>Department</label>
                                        <p>Computer Science</p>
                                    </div>
                                    <div class="detail-item">
                                        <label>Enrollment Date</label>
                                        <p>September 2023</p>
                                    </div>
                                    <div class="detail-item">
                                        <label>Phone Number</label>
                                        <p>+1 (555) 123-4567</p>
                                    </div>
                                </div>
                            </div>
                            
                            <div class="detail-section">
                                <h4>Account Statistics</h4>
                                <div class="stats-grid">
                                    <div class="stat-item">
                                        <i class="fas fa-exclamation-circle"></i>
                                        <div>
                                            <h5>{{ recent_complaints|length }}</h5>
                                            <p>Complaints Submitted</p>
                                        </div>
                                    </div>
                                    <div class="stat-item">
                                        <i class="fas fa-box-open"></i>
                                        <div>
                                            <h5>{{ recent_resources|length }}</h5>
                                            <p>Resources Requested</p>
                                        </div>
                                    </div>
                                    <div class="stat-item">
                                        <i class="fas fa-check-circle"></i>
                                        <div>
                                            <h5>{{ recent_complaints|selectattr('status', 'equalto', 'Resolved')|list|length + recent_resources|selectattr('status', 'equalto', 'Approved')|list|length }}</h5>
                                            <p>Completed Requests</p>
                                        </div>
                                    </div>
                                    <div class="stat-item">
                                        <i class="fas fa-clock"></i>
                                        <div>
                                            <h5>{{ recent_complaints|selectattr('status', 'equalto', 'Pending')|list|length + recent_resources|selectattr('status', 'equalto', 'Pending')|list|length }}</h5>
                                            <p>Pending Requests</p>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                `;
            }, 500);
            break;
    }
}

// Generate sample complaints table
function generateComplaintsTable() {
    const complaints = [
        { id: 'CMP001', category: 'Infrastructure', description: 'Projector not working in Room 301', status: 'Resolved', date: '2024-01-15' },
        { id: 'CMP002', category: 'Academic', description: 'Library closes too early', status: 'In Progress', date: '2024-01-16' },
        { id: 'CMP003', category: 'Hostel', description: 'Hot water issue in Hostel B', status: 'Pending', date: '2024-01-17' },
        { id: 'CMP004', category: 'WiFi', description: 'Poor internet connection in library', status: 'Resolved', date: '2024-01-14' },
        { id: 'CMP005', category: 'Cafeteria', description: 'Food quality needs improvement', status: 'Pending', date: '2024-01-18' }
    ];
    
    return complaints.map(complaint => `
        <tr>
            <td>${complaint.id}</td>
            <td>${complaint.category}</td>
            <td>${complaint.description}</td>
            <td><span class="status-badge status-${complaint.status.toLowerCase().replace(' ', '-')}">${complaint.status}</span></td>
            <td>${complaint.date}</td>
            <td>
                <button class="btn-icon" title="View">
                    <i class="fas fa-eye"></i>
                </button>
                <button class="btn-icon" title="Edit">
                    <i class="fas fa-edit"></i>
                </button>
            </td>
        </tr>
    `).join('');
}

// Generate sample resources table
function generateResourcesTable() {
    const resources = [
        { name: 'Wireless Projector', reason: 'For final year project presentation', status: 'Approved', date: '2024-01-10' },
        { name: 'Lab Equipment', reason: 'Need Arduino kits for IoT project', status: 'Pending', date: '2024-01-12' },
        { name: 'Reference Books', reason: 'Advanced Python programming books', status: 'Approved', date: '2024-01-08' },
        { name: 'Conference Room', reason: 'Team meeting for project', status: 'Rejected', date: '2024-01-09' },
        { name: 'Laptop', reason: 'Temporary replacement for repairs', status: 'In Progress', date: '2024-01-11' }
    ];
    
    return resources.map(resource => `
        <tr>
            <td>${resource.name}</td>
            <td>${resource.reason}</td>
            <td><span class="status-badge status-${resource.status.toLowerCase().replace(' ', '-')}">${resource.status}</span></td>
            <td>${resource.date}</td>
            <td>
                <button class="btn-icon" title="View">
                    <i class="fas fa-eye"></i>
                </button>
                <button class="btn-icon" title="Track">
                    <i class="fas fa-map-marker-alt"></i>
                </button>
            </td>
        </tr>
    `).join('');
}

// Initialize complaints page
function initializeComplaintsPage() {
    // Add event listeners for complaints page
    document.querySelectorAll('.complaints-table .btn-icon').forEach(btn => {
        btn.addEventListener('click', function() {
            const row = this.closest('tr');
            const complaintId = row.cells[0].textContent;
            showToast(`Viewing complaint: ${complaintId}`);
        });
    });
}

// Initialize resources page
function initializeResourcesPage() {
    // Add event listeners for resources page
    document.querySelectorAll('.resources-table .btn-icon').forEach(btn => {
        btn.addEventListener('click', function() {
            const row = this.closest('tr');
            const resourceName = row.cells[0].textContent;
            const action = this.title;
            showToast(`${action} resource: ${resourceName}`);
        });
    });
}

// Show toast notification
function showToast(message, type = 'info') {
    const toast = document.getElementById('toast');
    const toastMessage = toast.querySelector('.toast-message');
    const toastIcon = toast.querySelector('.fa-check-circle');
    
    // Set icon based on type
    switch(type) {
        case 'success':
            toastIcon.className = 'fas fa-check-circle success';
            break;
        case 'error':
            toastIcon.className = 'fas fa-exclamation-circle error';
            break;
        case 'warning':
            toastIcon.className = 'fas fa-exclamation-triangle warning';
            break;
        default:
            toastIcon.className = 'fas fa-info-circle info';
    }
    
    toastMessage.textContent = message;
    toast.classList.add('show');
    
    // Auto hide after 5 seconds
    setTimeout(() => {
        toast.classList.remove('show');
    }, 5000);
    
    // Close button
    const closeBtn = toast.querySelector('.toast-close');
    closeBtn.onclick = () => toast.classList.remove('show');
}

// Export functions for global use
window.initDashboard = initDashboard;
window.initDashboardCharts = initDashboardCharts;
window.showToast = showToast;