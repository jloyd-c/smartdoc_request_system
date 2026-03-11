# SmartDoc Request System - Frontend

React-based user interface for the SmartDoc Request System (SDRS).

---

## Documentation

**Complete documentation coming soon in `/docs` folder:**
- Setup Guide - Installation and configuration
- Components Guide - UI component library
- Styling Guide - Design system and Tailwind usage
- Deployment Guide - Production deployment steps

---

## Quick Start

```bash
# Install dependencies
npm install

# Create environment file
cp .env.example .env

# Start development server
npm run dev
```

Application runs at: **http://localhost:5173**

---

## Tech Stack

| Technology | Version | Purpose |
|-----------|---------|---------|
| React | 18.2 | UI library |
| Vite | 5.x | Build tool & dev server |
| Tailwind CSS | 3.x | Styling framework |
| React Router | 6.x | Client-side routing |
| Axios | Latest | HTTP client |
| React Query | Latest | Server state management |

---

## Project Structure

```
frontend/
├── public/                    # Static assets
│   ├── index.html
│   └── favicon.ico
│
├── src/
│   ├── assets/               # Images, fonts, icons
│   │   ├── images/
│   │   └── icons/
│   │
│   ├── components/           # Reusable UI components
│   │   ├── common/          # Shared components
│   │   │   ├── Navbar.jsx
│   │   │   ├── Footer.jsx
│   │   │   ├── Button.jsx
│   │   │   ├── Card.jsx
│   │   │   └── StatusBadge.jsx
│   │   ├── forms/           # Form components
│   │   │   ├── Input.jsx
│   │   │   ├── Select.jsx
│   │   │   └── TextArea.jsx
│   │   └── layout/          # Layout components
│   │       ├── Sidebar.jsx
│   │       ├── Header.jsx
│   │       └── MainLayout.jsx
│   │
│   ├── pages/               # Page components (route-based)
│   │   ├── auth/           # Authentication pages
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   └── ForgotPassword.jsx
│   │   │
│   │   ├── student/        # Student portal
│   │   │   ├── Dashboard.jsx
│   │   │   ├── NewRequest.jsx
│   │   │   ├── MyRequests.jsx
│   │   │   ├── TrackStatus.jsx
│   │   │   └── Profile.jsx
│   │   │
│   │   ├── staff/          # Staff portal
│   │   │   ├── Dashboard.jsx
│   │   │   ├── AllRequests.jsx
│   │   │   ├── ProcessRequest.jsx
│   │   │   └── UpdateStatus.jsx
│   │   │
│   │   └── admin/          # Admin portal (Analytics only)
│   │       ├── Dashboard.jsx
│   │       ├── Analytics.jsx
│   │       └── Reports.jsx
│   │
│   ├── services/            # API service functions
│   │   ├── api.js          # Axios instance
│   │   ├── authService.js  # Authentication APIs
│   │   ├── requestService.js   # Request CRUD
│   │   ├── analyticsService.js # Analytics data
│   │   └── userService.js  # User operations
│   │
│   ├── hooks/              # Custom React hooks
│   │   ├── useAuth.js      # Authentication hook
│   │   ├── useRequests.js  # Requests data hook
│   │   ├── useAnalytics.js # Analytics hook
│   │   └── useTheme.js     # Theme toggle hook
│   │
│   ├── context/            # React Context API
│   │   ├── AuthContext.jsx     # User auth state
│   │   └── ThemeContext.jsx    # Theme state
│   │
│   ├── routes/             # Routing configuration
│   │   ├── index.jsx       # Main router
│   │   ├── ProtectedRoute.jsx  # Auth protection
│   │   └── RoleRoute.jsx   # Role-based routing
│   │
│   ├── utils/              # Helper functions
│   │   ├── constants.js    # App constants
│   │   ├── formatters.js   # Date/number formatters
│   │   ├── validators.js   # Form validation
│   │   └── helpers.js      # General utilities
│   │
│   ├── styles/             # Global styles
│   │   ├── index.css       # Global CSS + Tailwind
│   │   └── variables.css   # CSS variables
│   │
│   ├── App.jsx             # Main App component
│   └── main.jsx            # Entry point
│
├── .env.example            # Environment variables template
├── .gitignore
├── package.json            # Dependencies
├── vite.config.js          # Vite configuration
├── tailwind.config.js      # Tailwind configuration
├── postcss.config.js       # PostCSS configuration
└── README.md              # This file
```

---

## Features

### Multi-Role Interface

**Student Portal**
- Submit new document requests
- Track request status with progress visualization
- View request history
- Manage user profile

**Staff Portal**
- View and manage all requests
- Update request statuses
- Process documents efficiently
- Workload management dashboard

**Admin Portal**
- Analytics dashboard with charts
- System performance metrics
- Processing time reports
- User activity monitoring

### Design Features

- **Light/Dark Mode** - Toggle theme with smooth transitions
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Minimalist UI** - Clean, Apple-inspired design
- **Tailwind CSS** - Utility-first styling
- **Component Library** - Reusable UI components

---

## Environment Variables

Create `.env` file in the frontend root:

```env
# Backend API URL
VITE_API_URL=http://localhost:8000/api
```

For production:
```env
VITE_API_URL=https://your-backend.onrender.com/api
```

---

## Available Scripts

```bash
# Development
npm run dev              # Start dev server (http://localhost:5173)

# Production
npm run build           # Build for production
npm run preview         # Preview production build locally

# Code Quality
npm run lint            # Run ESLint
npm run format          # Format code with Prettier (if configured)
```

---

## Theme System

The application supports **Light Mode** and **Dark Mode**:

### Toggle Theme
Click the theme icon (☀️/🌙) in the navigation bar.

### Theme Persistence
User preference is saved in `localStorage` and persists across sessions.

### Customization
Modify theme colors in `src/styles/variables.css`:

```css
:root {
  --primary: #007AFF;
  --success: #34C759;
  --warning: #FF9500;
  --danger: #FF3B30;
  /* ... */
}

[data-theme="dark"] {
  --primary: #0A84FF;
  /* ... */
}
```

---

## API Integration

### API Service Setup

```javascript
// src/services/api.js
import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add JWT token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default api;
```

### Example API Call

```javascript
// src/services/requestService.js
import api from './api';

export const getRequests = async () => {
  const response = await api.get('/requests/');
  return response.data;
};

export const createRequest = async (data) => {
  const response = await api.post('/requests/', data);
  return response.data;
};
```

---

## Routing

### Route Structure

```javascript
// src/routes/index.jsx
import { BrowserRouter, Routes, Route } from 'react-router-dom';

function AppRoutes() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public Routes */}
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
        
        {/* Protected Routes */}
        <Route element={<ProtectedRoute />}>
          {/* Student Routes */}
          <Route path="/student/dashboard" element={<StudentDashboard />} />
          
          {/* Staff Routes */}
          <Route path="/staff/dashboard" element={<StaffDashboard />} />
          
          {/* Admin Routes */}
          <Route path="/admin/analytics" element={<AdminAnalytics />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
```

---

## Deployment

### Build for Production

```bash
npm run build
```

Output is in the `dist/` folder.

### Deploy to Vercel (Recommended)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel
```

### Deploy to Netlify

```bash
# Install Netlify CLI
npm i -g netlify-cli

# Deploy
netlify deploy --prod
```

---

## Common Commands

```bash
# Install dependencies
npm install

# Add a package
npm install package-name

# Remove a package
npm uninstall package-name

# Update packages
npm update

# Clear cache
npm cache clean --force

# Reinstall node_modules
rm -rf node_modules package-lock.json
npm install
```

---

## Troubleshooting

### Common Issues

**Issue**: `npm ERR! code ENOENT`
```bash
# Solution: Delete and reinstall
rm -rf node_modules package-lock.json
npm install
```

**Issue**: Port 5173 already in use
```bash
# Solution: Kill the process or use different port
# Kill process on Windows:
netstat -ano | findstr :5173
taskkill /PID <PID> /F

# Use different port:
npm run dev -- --port 3000
```

**Issue**: Environment variables not loading
```bash
# Solution: Restart dev server after changing .env
# Also ensure variables start with VITE_
```

**Issue**: Tailwind styles not working
```bash
# Solution: Check tailwind.config.js content paths
# Restart dev server
```

---

## Responsive Breakpoints

```javascript
// Tailwind breakpoints
sm: '640px'   // Mobile landscape
md: '768px'   // Tablet
lg: '1024px'  // Desktop
xl: '1280px'  // Large desktop
2xl: '1536px' // Extra large
```

Usage:
```jsx
<div className="w-full md:w-1/2 lg:w-1/3">
  {/* Full width on mobile, half on tablet, third on desktop */}
</div>
```

---

## Performance Tips

- Use React.memo() for expensive components
- Lazy load routes with React.lazy()
- Optimize images (use WebP format)
- Code splitting with dynamic imports
- Use production build for deployment

---

## Support

For frontend-specific issues:
- Review Vite documentation: https://vitejs.dev
- Review React documentation: https://react.dev
- Review Tailwind CSS: https://tailwindcss.com
- Open an issue on GitHub

---

## License

Academic Project - 2026
