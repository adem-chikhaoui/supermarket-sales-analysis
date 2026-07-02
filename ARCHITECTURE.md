# 🏗️ Architecture Documentation

## System Overview

Sales Analyzer SaaS is a full-stack web application built with modern technologies following a clean architecture pattern.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend                             │
│                    (Vue.js + Vite)                          │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │  FileUpload  │  │  Dashboard   │  │   Charts     │     │
│  │  Component   │  │  Component   │  │  Components  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│         │                  │                   │            │
│         └──────────────────┴───────────────────┘            │
│                          │                                   │
│                   ┌──────▼─────┐                            │
│                   │  API Client │                            │
│                   │  (Axios)    │                            │
│                   └──────┬─────┘                            │
└──────────────────────────┼──────────────────────────────────┘
                           │
                      HTTP/REST
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                        Backend                               │
│                      (FastAPI)                               │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                   API Layer                           │  │
│  │              (routes.py)                              │  │
│  │  • POST /api/analyze                                  │  │
│  │  • GET  /api/test                                     │  │
│  │  • GET  /health                                       │  │
│  └────────────────────┬─────────────────────────────────┘  │
│                       │                                      │
│  ┌────────────────────▼─────────────────────────────────┐  │
│  │              Service Layer                            │  │
│  │          (analyzer.py)                                │  │
│  │  • Data Cleaning                                      │  │
│  │  • Sales Analysis                                     │  │
│  │  • Aggregations                                       │  │
│  └────────────────────┬─────────────────────────────────┘  │
│                       │                                      │
│  ┌────────────────────▼─────────────────────────────────┐  │
│  │              Data Layer                               │  │
│  │            (Pandas DataFrame)                         │  │
│  │  • Read CSV                                           │  │
│  │  • Transform Data                                     │  │
│  │  • Calculate Metrics                                  │  │
│  └───────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────┘
```

## Component Breakdown

### Frontend Architecture

#### 1. **App.vue** (Main Container)
- Manages application state
- Handles file upload logic
- Displays loading and error states
- Renders Dashboard when data is available

#### 2. **FileUpload.vue**
- Drag & drop functionality
- File validation (CSV only)
- User feedback
- Emits file to parent component

#### 3. **Dashboard.vue**
- Receives analysis data from parent
- Orchestrates all visualization components
- Formats data for charts
- Manages dashboard layout

#### 4. **Chart Components**
- **BarChart.vue**: Reusable bar chart component
- **PieChart.vue**: Reusable pie chart component
- Use Chart.js library
- Responsive and interactive

#### 5. **KPICard.vue**
- Displays key metrics
- Color-coded borders
- Icon support
- Number formatting

#### 6. **DataTable.vue**
- Displays dataset preview
- Responsive table
- Cell formatting

#### 7. **API Service** (api.js)
- Axios HTTP client
- API endpoint configuration
- Error handling
- Request/response interceptors

### Backend Architecture

#### 1. **Main Application** (main.py)
- FastAPI app initialization
- CORS configuration
- Route registration
- Error handlers

#### 2. **API Routes** (routes.py)
- RESTful endpoints
- Request validation
- Response formatting
- Error handling

#### 3. **Data Models** (schemas.py)
- Pydantic models
- Request/response validation
- Type safety
- Documentation

#### 4. **Service Layer** (analyzer.py)
- Business logic
- Data processing
- Statistical calculations
- Data transformations

## Data Flow

### Upload & Analysis Flow

```
1. User selects CSV file
   ↓
2. FileUpload component validates file
   ↓
3. App.vue receives file and calls API service
   ↓
4. API service sends POST request with FormData
   ↓
5. Backend receives file and creates SalesAnalyzer instance
   ↓
6. SalesAnalyzer reads CSV into pandas DataFrame
   ↓
7. Data cleaning and validation
   ↓
8. Multiple analysis methods run:
   - Total revenue calculation
   - Transaction count
   - Average rating
   - Sales by city aggregation
   - Sales by product line aggregation
   - Payment methods distribution
   - Dataset preview
   ↓
9. Results formatted as JSON
   ↓
10. Response sent to frontend
   ↓
11. Dashboard component receives data
   ↓
12. Data transformed for Chart.js format
   ↓
13. Charts and tables rendered
```

## Technology Choices

### Why Vue.js?
- Progressive framework
- Easy to learn
- Excellent composition API
- Great performance
- Component-based architecture

### Why FastAPI?
- Modern Python framework
- Automatic API documentation
- Type safety with Pydantic
- High performance (ASGI)
- Easy async support

### Why Pandas?
- Industry standard for data analysis
- Powerful data manipulation
- Built-in CSV support
- Optimized performance
- Rich statistical functions

### Why Chart.js?
- Lightweight and fast
- Beautiful default styles
- Responsive by default
- Well maintained
- Good Vue.js integration

### Why TailwindCSS?
- Utility-first approach
- Fast development
- Consistent styling
- Small production bundle
- Highly customizable

## Security Considerations

### File Upload
- File type validation (CSV only)
- File size limits (configurable)
- No file execution
- Temporary storage only

### API Security
- CORS configuration
- Input validation
- Error message sanitization
- Request size limits

### Data Privacy
- No data persistence
- In-memory processing only
- No logging of sensitive data

## Performance Optimization

### Frontend
- Component lazy loading
- Chart data memoization
- Efficient re-renders
- Production build minification

### Backend
- Async request handling
- Efficient pandas operations
- Streaming file upload
- Response compression

## Scalability Considerations

### Current MVP Limitations
- In-memory processing only
- Single file at a time
- No data persistence
- No user management

### Future Enhancements
- Database integration
- User authentication
- Multi-file support
- Background job processing
- Result caching
- API rate limiting

## Error Handling

### Frontend Errors
- Network errors
- File validation errors
- API response errors
- User-friendly messages

### Backend Errors
- CSV parsing errors
- Invalid data format
- Missing columns
- Server errors
- Detailed error responses

## Testing Strategy

### Frontend Testing
- Component unit tests
- Integration tests
- E2E tests with Cypress
- Visual regression tests

### Backend Testing
- API endpoint tests
- Service layer tests
- Data validation tests
- Load testing

## Deployment Architecture

### Development
- Frontend: Vite dev server (port 5173)
- Backend: Uvicorn dev server (port 8000)
- CORS enabled for local development

### Production
- Frontend: Static files on CDN
- Backend: Docker container
- Reverse proxy (nginx)
- SSL/TLS encryption
- Load balancing (if needed)

## Monitoring & Logging

### Application Logs
- Request/response logging
- Error tracking
- Performance metrics

### Analytics
- User interactions
- File upload statistics
- Popular analysis types
- Error rates

## Code Organization Principles

1. **Separation of Concerns**: Each layer has a specific responsibility
2. **Single Responsibility**: Components do one thing well
3. **DRY (Don't Repeat Yourself)**: Reusable components and services
4. **Modularity**: Easy to add/remove features
5. **Type Safety**: Pydantic models and TypeScript (if needed)
6. **Clean Code**: Readable, maintainable, documented

## API Design Principles

1. **RESTful**: Standard HTTP methods and status codes
2. **Versioned**: API prefix for future versions
3. **Documented**: Automatic OpenAPI/Swagger docs
4. **Validated**: Request/response validation
5. **Consistent**: Standard response format
6. **Error-friendly**: Clear error messages
