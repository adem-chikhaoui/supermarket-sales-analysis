# Frontend Application

## Overview

Vue.js 3 + Vite application for sales data visualization.

## Installation

```bash
npm install
```

## Development

```bash
npm run dev
```

Application will be available at: `http://localhost:5173`

## Build for Production

```bash
npm run build
```

Output will be in the `dist/` folder.

## Preview Production Build

```bash
npm run preview
```

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── charts/
│   │   │   ├── BarChart.vue       # Reusable bar chart
│   │   │   └── PieChart.vue       # Reusable pie chart
│   │   ├── Dashboard.vue          # Main dashboard
│   │   ├── FileUpload.vue         # File upload component
│   │   ├── KPICard.vue           # KPI card component
│   │   ├── ChartCard.vue         # Chart container
│   │   └── DataTable.vue         # Data preview table
│   ├── services/
│   │   └── api.js                # API client
│   ├── App.vue                   # Root component
│   ├── main.js                   # Entry point
│   └── style.css                 # Global styles
├── index.html
├── package.json
├── vite.config.js
├── tailwind.config.js
└── postcss.config.js
```

## Components

### App.vue
Main application container that handles:
- File upload state
- API calls
- Loading states
- Error handling

### FileUpload.vue
File upload component with:
- Drag & drop support
- File validation
- User feedback

### Dashboard.vue
Main dashboard that displays:
- KPI cards
- Charts
- Data table

### Chart Components
- **BarChart.vue**: Reusable bar chart using Chart.js
- **PieChart.vue**: Reusable pie chart using Chart.js

### KPICard.vue
Displays key metrics with:
- Title
- Value
- Icon
- Color coding

### DataTable.vue
Displays dataset preview with:
- Responsive table
- Cell formatting
- Scrollable content

## Styling

Uses TailwindCSS for styling. Key features:
- Responsive design
- Modern color palette
- Shadow and border utilities
- Gradient backgrounds

## API Integration

API client in `src/services/api.js`:
- Axios for HTTP requests
- Error handling
- Base URL configuration

## Configuration

### Vite Config (vite.config.js)
```javascript
{
  server: {
    port: 5173
  }
}
```

### Tailwind Config (tailwind.config.js)
```javascript
{
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}"
  ]
}
```

## Environment Variables

Create `.env` file:
```
VITE_API_BASE_URL=http://localhost:8000
```

## Browser Support

- Modern browsers (Chrome, Firefox, Safari, Edge)
- ES6+ support required

## Dependencies

### Core
- **vue**: Frontend framework
- **axios**: HTTP client

### Charts
- **chart.js**: Chart library
- **vue-chartjs**: Vue wrapper for Chart.js

### Styling
- **tailwindcss**: Utility-first CSS
- **autoprefixer**: CSS vendor prefixes
- **postcss**: CSS processing

### Build Tools
- **vite**: Build tool
- **@vitejs/plugin-vue**: Vue plugin for Vite

## Development Tips

1. **Hot Module Replacement**: Changes reflect instantly
2. **Component DevTools**: Install Vue DevTools browser extension
3. **Responsive Design**: Test on different screen sizes
4. **Console Errors**: Check browser console for errors

## Troubleshooting

### Port 5173 already in use
Change port in `vite.config.js`

### CORS errors
Ensure backend is running and CORS is configured

### Charts not rendering
Check browser console for Chart.js errors

### Styles not loading
Run `npm install` to ensure all dependencies are installed
