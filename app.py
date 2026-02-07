import os
import requests
from flask import Flask, request, redirect, session, render_template, url_for
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

from RecSong import get_users_liked_songs, recommend_songs
from topsongartist import get_users_top_artists, get_users_top_songs

load_dotenv()

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = os.getenv('SECRET_KEY', os.urandom(24))

# Spotify application credentials
CLIENT_ID = os.getenv('SPOTIFY_CLIENT_ID', '')
CLIENT_SECRET = os.getenv('SPOTIFY_CLIENT_SECRET', '')
REDIRECT_URI = os.getenv('REDIRECT_URI', 'http://localhost:5000/callback')
SPOTIFY_AUTH_URL = 'https://accounts.spotify.com/authorize'
SPOTIFY_TOKEN_URL = 'https://accounts.spotify.com/api/token'


@app.route('/')
def landing():
    if 'access_token' in session:
        return redirect(url_for('home'))
    return render_template('home.html', user_data=None)


@app.route('/login/')
def login():
    state = os.urandom(16).hex()
    session['state'] = state

    params = {
        'client_id': CLIENT_ID,
        'response_type': 'code',
        'redirect_uri': REDIRECT_URI,
        'scope': 'user-read-email user-library-read user-read-recently-played user-top-read',
        'state': state
    }

    auth_url = (
        f"{SPOTIFY_AUTH_URL}?client_id={params['client_id']}"
        f"&response_type={params['response_type']}"
        f"&redirect_uri={params['redirect_uri']}"
        f"&scope={params['scope']}"
        f"&state={params['state']}"
    )
    return redirect(auth_url)


@app.route('/callback')
def callback():
    if request.args.get('state') != session.get('state'):
        return redirect(url_for('landing'))

    code = request.args.get('code')
    if not code:
        return redirect(url_for('landing'))

    token_data = {
        'grant_type': 'authorization_code',
        'code': code,
        'redirect_uri': REDIRECT_URI,
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET
    }

    response = requests.post(SPOTIFY_TOKEN_URL, data=token_data)
    token_json = response.json()

    if 'access_token' not in token_json:
        return redirect(url_for('landing'))

    session['access_token'] = token_json['access_token']
    session['refresh_token'] = token_json.get('refresh_token')

    return redirect(url_for('home'))


@app.route('/home')
def home():
    if 'access_token' not in session:
        return redirect(url_for('login'))

    sp = spotipy.Spotify(auth=session['access_token'])
    try:
        user_data = sp.current_user()
    except spotipy.exceptions.SpotifyException:
        session.clear()
        return redirect(url_for('login'))

    return render_template('home.html', user_data=user_data)


@app.route('/rec')
def rec():
    if 'access_token' not in session:
        return redirect(url_for('login'))

    try:
        liked_songs = get_users_liked_songs(session['access_token'])
        recommended_songs = recommend_songs(session['access_token'], liked_songs)
    except spotipy.exceptions.SpotifyException:
        session.clear()
        return redirect(url_for('login'))

    return render_template('rec.html', songs=recommended_songs)


@app.route('/top')
def top():
    if 'access_token' not in session:
        return redirect(url_for('login'))

    time_range = request.args.get('time_range', 'medium_term')
    valid_ranges = ['short_term', 'medium_term', 'long_term']
    if time_range not in valid_ranges:
        time_range = 'medium_term'

    try:
        top_songs = get_users_top_songs(session['access_token'], time_range=time_range)
        top_artists = get_users_top_artists(session['access_token'], time_range=time_range)
    except spotipy.exceptions.SpotifyException:
        session.clear()
        return redirect(url_for('login'))

    return render_template('top.html',
                           top_songs=top_songs,
                           top_artists=top_artists,
                           current_time_range=time_range)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('landing'))


if __name__ == '__main__':
    app.run(debug=True)
