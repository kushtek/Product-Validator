# 🚀 Product Validation System - React Frontend

A modern, responsive React frontend for the AI-powered product image validation system. Built with React 18, TypeScript, Tailwind CSS, and integrated with a Django REST API backend.

## ✨ Features

- **🎨 Modern UI/UX**: Beautiful, responsive design with Tailwind CSS and Ant Design
- **⚡ Fast Performance**: Built with Vite for lightning-fast development and optimized builds
- **🔒 Type Safety**: Full TypeScript implementation with strict type checking
- **📱 Mobile First**: Responsive design that works perfectly on all devices
- **🎭 Smooth Animations**: Framer Motion for professional animations and transitions
- **🔔 Smart Notifications**: React Hot Toast for elegant user feedback
- **🧭 Intuitive Navigation**: React Router DOM with mobile-friendly navigation
- **🔌 API Integration**: Seamless integration with Django REST API backend
- **🎯 Real-time Validation**: Live image validation with progress tracking
- **📊 Analytics Dashboard**: System health monitoring and performance metrics
- **📈 Validation History**: Complete history tracking with data visualization

## 🛠️ Tech Stack

### Core Technologies
- **React 18** - Latest React with concurrent features
- **TypeScript** - Type-safe JavaScript development
- **Vite** - Next-generation frontend tooling
- **Tailwind CSS** - Utility-first CSS framework

### UI & Design
- **Ant Design** - Enterprise-class UI components
- **Framer Motion** - Production-ready motion library
- **Lucide React** - Beautiful, customizable icons
- **React Hot Toast** - Elegant toast notifications

### Routing & State
- **React Router DOM** - Declarative routing
- **React Context** - Global state management
- **Custom Hooks** - Reusable stateful logic

### Development Tools
- **ESLint** - Code linting and quality
- **Prettier** - Code formatting
- **PostCSS** - CSS processing
- **Autoprefixer** - CSS vendor prefixes

## 📁 Project Structure

```
frontend/
├── public/                 # Static assets
├── src/
│   ├── components/         # Reusable UI components
│   │   ├── layout/        # Layout components (Header, Footer, etc.)
│   │   ├── ui/            # Basic UI components
│   │   └── features/      # Feature-specific components
│   ├── pages/             # Page components
│   │   ├── HomePage.tsx   # Landing page
│   │   ├── ValidationPage.tsx # Image validation interface
│   │   ├── DashboardPage.tsx  # System dashboard
│   │   └── HistoryPage.tsx    # Validation history
│   ├── services/          # API services and utilities
│   ├── types/             # TypeScript type definitions
│   ├── hooks/             # Custom React hooks
│   ├── utils/             # Utility functions
│   └── assets/            # Images, icons, etc.
├── package.json           # Dependencies and scripts
├── vite.config.ts         # Vite configuration
├── tailwind.config.js     # Tailwind CSS configuration
└── tsconfig.json          # TypeScript configuration
```

## 🚀 Getting Started

### Prerequisites

- Node.js 18+ and npm/yarn
- Django backend running on `http://127.0.0.1:8000`

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   # or
   yarn install
   ```

3. **Start development server**
   ```bash
   npm run dev
   # or
   yarn dev
   ```

4. **Open in browser**
   ```
   http://localhost:3000
   ```

### Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint
- `npm run type-check` - Run TypeScript compiler

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
VITE_API_URL=http://127.0.0.1:8000/api
```

### API Integration

The frontend automatically proxies API requests to the Django backend:

- Development: `http://localhost:3000/api` → `http://127.0.0.1:8000/api`
- Production: Configure `VITE_API_URL` environment variable

## 📱 Pages & Features

### 🏠 Home Page
- Hero section with animated elements
- Feature highlights and statistics
- Call-to-action buttons
- Responsive design with mobile optimization

### 🔍 Validation Page
- Drag & drop image upload
- Real-time validation progress
- Detailed results display
- Error handling and user feedback

### 📊 Dashboard Page
- System health monitoring
- Performance metrics
- Real-time activity feed
- API status indicators

### 📈 History Page
- Validation history table
- Filtering and search capabilities
- Export functionality
- Performance analytics

## 🎨 Design System

### Color Palette
- **Primary**: Blue gradient (`#3b82f6` to `#2563eb`)
- **Secondary**: Purple gradient (`#a855f7` to `#9333ea`)
- **Success**: Green (`#22c55e`)
- **Warning**: Amber (`#f59e0b`)
- **Error**: Red (`#ef4444`)

### Typography
- **Font Family**: Inter (primary), JetBrains Mono (code)
- **Font Weights**: 300, 400, 500, 600, 700
- **Responsive scaling**: Mobile-first approach

### Components
- **Cards**: Soft shadows with rounded corners
- **Buttons**: Gradient backgrounds with hover effects
- **Forms**: Clean inputs with focus states
- **Animations**: Subtle, purposeful motion

## 🔌 API Integration

### Endpoints Used
- `GET /api/health/` - System health check
- `POST /api/validate-image/` - Image validation
- `GET /api/validate-image/` - API documentation

### Error Handling
- Network errors with retry logic
- User-friendly error messages
- Toast notifications for feedback
- Graceful degradation

## 📱 Responsive Design

### Breakpoints
- **Mobile**: `< 768px`
- **Tablet**: `768px - 1024px`
- **Desktop**: `> 1024px`

### Features
- Mobile-first CSS approach
- Touch-friendly interactions
- Optimized images and assets
- Progressive enhancement

## 🧪 Testing

### Unit Testing
```bash
npm run test
```

### Type Checking
```bash
npm run type-check
```

### Linting
```bash
npm run lint
```

## 🚀 Deployment

### Production Build
```bash
npm run build
```

### Preview Build
```bash
npm run preview
```

### Static Hosting
The built files in `dist/` can be deployed to any static hosting service:
- Vercel
- Netlify
- AWS S3 + CloudFront
- GitHub Pages

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- **React Team** - For the amazing React framework
- **Vite Team** - For the lightning-fast build tool
- **Tailwind CSS** - For the utility-first CSS framework
- **Ant Design** - For the beautiful UI components
- **Framer Motion** - For the smooth animations

---

**Built with ❤️ for better product validation**
