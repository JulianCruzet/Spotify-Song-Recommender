# Spooterfy — Spotify Song Recommender

A modern web application that helps you discover new music based on your Spotify listening habits. View your top songs and artists across different time periods, and get personalized song recommendations.

## Features

- **Spotify OAuth Login** — Secure authentication with your Spotify account
- **Top Songs & Artists** — See your most-played music by time range (4 weeks, 6 months, all-time)
- **Song Recommendations** — Get fresh picks based on your liked songs
- **Embedded Playback** — Preview tracks directly in the browser with Spotify players

## Tech Stack

- **Backend:** Python 3, Flask
- **API Client:** Spotipy (Spotify Web API wrapper)
- **Frontend:** Jinja2 templates, CSS3
- **Authentication:** OAuth 2.0

## Prerequisites

- Python 3.8+
- A [Spotify Developer](https://developer.spotify.com/dashboard) application with Client ID and Secret

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/JulianCruzet/Spotify-Song-Recommender.git
cd Spotify-Song-Recommender
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example file and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your Spotify app credentials:

```
SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
REDIRECT_URI=http://localhost:5000/callback
SECRET_KEY=your_random_secret_key
```

Generate a secret key:
```bash
python -c "import os; print(os.urandom(24).hex())"
```

### 5. Spotify Developer Setup

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Create a new application
3. Add `http://localhost:5000/callback` as a Redirect URI
4. Copy your Client ID and Client Secret into `.env`

### 6. Run the application

```bash
python app.py
```

Open `http://localhost:5000` in your browser.

## Routes

| Route | Description |
|-------|-------------|
| `/` | Landing page |
| `/login/` | Initiates Spotify OAuth |
| `/callback` | OAuth callback handler |
| `/home` | Authenticated home page |
| `/top?time_range=<range>` | Top songs & artists (`short_term`, `medium_term`, `long_term`) |
| `/rec` | Song recommendations |
| `/logout` | Clear session and log out |

## Authors

Ali & Julian

## License

MIT
