# Anevine backend

This first backend step serves discussion posts from a FastAPI HTTP API. The
example posts are Python data held in memory; they are not stored in a database
and reset when the service restarts.

## Run the API on Windows

From the `backend` folder, create and activate a virtual environment, then
install the backend dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Start the API service:

```powershell
python -m uvicorn app.main:app --reload --port 8000
```

Keep this terminal open while using the app. The API listens on port `8000`.
FastAPI's interactive API page is at <http://127.0.0.1:8000/docs>; the posts
endpoint is <http://127.0.0.1:8000/api/posts>.

Run the React app separately from the `frontend` folder with `npm run dev`. Vite
normally serves it on port `5173`. React requests the posts endpoint over HTTP,
and the API allows requests from the local Vite origin.

## What is happening

- `GET /api/posts` is an HTTP request for the discussion-post resource.
- FastAPI converts the Python `Post` objects to a JSON array in the response.
- React parses that JSON and uses it to render the existing feed and filters.
- The frontend and backend are separate services, so both need to be running.
- The Python list is temporary example data, not persistent database storage.
