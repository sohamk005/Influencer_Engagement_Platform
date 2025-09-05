# Influencer Engagement and Sponsorship Coordination Platform

## 📌 Description
The Influencer Engagement and Sponsorship Coordination Platform is a web-based application designed to 
connect sponsors and influencers. Sponsors can create and manage campaigns to advertise their products or 
services, while influencers can accept ad requests to gain monetary benefits. The platform includes features 
for campaign management, ad request handling, and user interactions, specifically tailored to sponsors and 
influencers.

## 🛠️ Technologies Used
- **Python**: Core programming language.
- **Flask**: Micro web framework for building routes and handling sessions.
- **Jinja2**: Templating engine for rendering dynamic HTML pages.
- **Bootstrap**: Front-end framework for responsive UI.
- **SQLite**: Lightweight relational database for storing users, campaigns, and requests.
- **SQLAlchemy**: ORM for managing database models.

## 🚀 Features
- **Controllers**: Flask routes handle CRUD operations and user management.  
- **Templates**: Jinja2 HTML files for rendering the UI.  
- **Static Files**: CSS, JS, and image assets for styling and behavior.  
- **Database Models**: SQLAlchemy models map to SQLite schema.  
- **Admin Dashboard**: View user statistics, campaigns, requests, and flagged content.  
- **Campaign Management**: Sponsors can create, update, and delete campaigns.  
- **Ad Request Management**: Influencers can accept, reject, or negotiate requests.  
- **Search Functionality**: Sponsors search influencers by niche/reach; influencers find public campaigns.  
- **User Interaction**: Smooth workflow from campaign creation to ad execution.  

## 📡 API Endpoints

### Sponsor API
- `GET /api/sponsor/<int:id>`  
- `POST /api/sponsor`  

### Influencer API
- `GET /api/influencer/<int:id>`  
- `POST /api/influencer`  

### Campaign API
- `GET /api/campaign/<int:spon_id>`  
- `POST /api/campaign/<int:spon_id>`  
- `PUT /api/campaign/update/<int:id>`  
- `DELETE /api/campaign/delete/<int:id>`  
