# Flask GitHub Activity

<a href="README.md"><img src="docs/lang-tr-off.svg" alt="Türkçe" height="28"></a> <a href="README.en.md"><img src="docs/lang-en-on.svg" alt="English" height="28"></a>

A Flask app that lists a GitHub user's recent public activity and charts it by day.

<img src="docs/image2.png" width="600" alt="Line chart of a user's daily event count">

## What does it do?

- Lists events with their type, repository and time.
- Charts the number of events per day.
- Serves the same data as JSON.
- Sends few requests to GitHub: responses stay in memory for 3 minutes, and after that an
  ETag is used to ask only whether anything has changed.

<img src="docs/image3.png" width="600" alt="List of events with type, repository and time">

The interface is in Turkish.

## Running it

You need [Python](https://www.python.org) 3.12 or newer.

```bash
git clone https://github.com/NazliUnay/flask-github-activity.git
cd flask-github-activity/github-activity-flask
python -m venv .venv
```

Activate the virtual environment: `.venv\Scripts\activate` on Windows,
`source .venv/bin/activate` on Linux and macOS. Then:

```bash
pip install -r requirements.txt
python app.py
```

The app runs at `http://localhost:5001`.

### With Docker

```bash
cd flask-github-activity/github-activity-flask
docker build -t flask-github-activity .
docker run --rm -p 5001:5001 flask-github-activity
```

### Rate limit

GitHub limits unauthenticated requests per hour. To raise the limit, put an access token in
the `GITHUB_TOKEN` environment variable. Never write the token into the code or the repository.

## Routes

| Route | Returns |
| --- | --- |
| `/u?username=<name>` | The activity page |
| `/api/u/<name>/events?type=PushEvent` | JSON, `type` is optional |
| `/charts/<name>/events-per-day.png` | The chart |
| `/healthz` | Whether the app is up |

## Tests

```bash
pip install pytest
python -m pytest
```

The tests never contact GitHub, they use fake API responses. They cover the cache, ETag,
chart, error codes and invalid usernames.

## Limits

- This GitHub API returns only recent events, not the full history.
- The cache is in memory and is lost when the app restarts.

## Built with

Python, Flask, Requests, Matplotlib, Gunicorn, Docker

[LinkedIn](https://www.linkedin.com/in/serife-nazli-unay/)
