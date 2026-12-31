# FastAPI Social Media API

A REST API for a simple social media app, built with FastAPI and PostgreSQL. Users can register, log in, create posts and vote on them.

## Features
- User registration with hashed passwords (bcrypt)
- Login with JWT authentication
- Create, read, update and delete posts
- Only the owner can update or delete a post
- Vote on posts and remove votes
- Search and pagination for posts
- Database migrations with Alembic

## Tech Stack
Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Pydantic, JWT

## Setup

You need Python 3.14 and PostgreSQL.

1. Clone the repository
   ```bash
   git clone https://github.com/<your-username>/fastapi-social-media-api.git
   cd fastapi-social-media-api
   ```
2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```
3. Install packages
   ```bash
   pip install -r requirements.txt
   ```
4. Create an empty PostgreSQL database, then copy `.env.example` to `.env` and fill in your values.
5. Create the tables
   ```bash
   alembic upgrade head
   ```
6. Run the server
   ```bash
   uvicorn app.main:app --reload
   ```

API docs: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description | Login needed |
|---|---|---|---|
| POST | `/users/` | Register a user | No |
| GET | `/users/{id}` | Get a user | No |
| POST | `/login` | Get an access token (send email as `username`) | No |
| GET | `/posts/?limit=10&skip=0&search=` | List posts with vote counts | Yes |
| POST | `/posts/` | Create a post | Yes |
| GET | `/posts/{id}` | Get one post | Yes |
| PUT | `/posts/{id}` | Update your post | Yes |
| DELETE | `/posts/{id}` | Delete your post | Yes |
| POST | `/vote/` | `dir: 1` adds a vote, `dir: 0` removes it | Yes |

## Project Structure
```
app/
  main.py       # app entry point
  models.py     # database tables
  schemas.py    # request and response models
  oauth2.py     # JWT handling
  routers/      # auth, post, user, vote
alembic/        # migrations
```

## Author

**Anvi Mittal**

If you like this project, please give it a ⭐