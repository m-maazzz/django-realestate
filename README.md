🏡 Real Estate Property Management System

A full-stack Django + MySQL real estate platform with Agent Dashboard, Property Listings, Images, Favorites, and Inquiries.
Built as a production-grade portfolio project.

🚀 Features
👥 User Accounts

Custom user model (CustomUser)

Two roles:

User → browse properties, favorite properties, send inquiries

Agent → add/edit/delete properties, view inquiries

Secure login & logout

Superadmin can create agents from Django Admin

🏘 Property Listings

Add / Edit / Delete properties

Multiple images per property

Property fields:

Price

Location

Bedrooms / Bathrooms

Area (sqft)

Agent reference

Featured flag

⭐ Favorites (Wishlist)

Logged-in users can favorite/unfavorite properties

Favorites appear in the User Dashboard

📨 Enquiries System

Users can send enquiry messages from property detail pages

Agents can view all enquiries related to their properties

Inquiry dashboard shows:

Property name

Sender name

Email

Timestamp

🖼 Media Management

Uploaded images stored inside:

media/properties/
media/agents/

🐳 Dockerized Setup

Runs using Docker + Docker Compose:

Django Web App

MySQL Database

Media Volume

No local setup required beyond Docker.

📦 Folder Structure
realestate/
│
├── accounts/          # Custom user model (agents + users)
├── listings/          # Properties, images, favorites, inquiries
├── config/            # Django project settings
│
├── media/             # Uploaded images (auto-created)
│   ├── agents/
│   └── properties/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

🏗 Docker Setup (Run the Project)
1️⃣ Build images
docker compose build --no-cache

2️⃣ Start containers
docker compose up -d

3️⃣ Apply migrations
docker compose exec web python manage.py migrate

4️⃣ Create superuser
docker compose exec web python manage.py createsuperuser

5️⃣ Access the project

Web App → http://127.0.0.1:8000

Admin Panel → http://127.0.0.1:8000/admin

🔑 Environment Variables

Create a .env file:

DB_NAME=realestate_db
DB_USER=root
DB_PASSWORD=yourpassword
DB_HOST=db
DB_PORT=3306

🧪 Seed Data (Optional)

Run inside the web container:

docker compose exec web python manage.py shell


Example:

from listings.models import Agent, Property, PropertyImage

agent = Agent.objects.create(
    name="John Doe",
    email="john@example.com",
    phone="9999999999"
)

prop = Property.objects.create(
    title="Luxury 4BHK in Mumbai",
    description="Sea-facing premium property.",
    price=110000000,
    location="Marine Drive",
    bedrooms=4,
    bathrooms=4,
    area_sqft=3200,
    agent=agent
)

PropertyImage.objects.create(property=prop, image="properties/villa1.jpg")

🧩 Tech Stack
Component	Technology
Backend	Django 5 + Python 3.11
Database	MySQL 8
Frontend	Django Templates + Bootstrap
Auth	Custom User Model
Images	Django ImageField + Pillow
DevOps	Docker + Docker Compose
📸 Screenshots (Add Later)

Add images of:

Home page

Property list

Property detail

Agent dashboard

Admin panel

⭐ Future Improvements

JWT API (DRF version)

Real-time chat (User ↔ Agent)

Property recommendations

Advanced search/filters

Payment integration for featured listings