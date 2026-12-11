# Windows Python example: sample collection check

Here is a Windows Python project in Python that handles this case. Matches the donor to the lab order when a sample is taken.

Capture at the collection desk, match against the order photo, then print the label.

The matching runs in the FaceOnLive SDK, so the images stay on your own device or server.

## Quick start

1. Install the requirements with `pip install -r requirements.txt`.
2. Start the liveness service on port 8093.
3. Run `python app.py` and open http://127.0.0.1:8000.

## Files

- `app.py`
- `requirements.txt`
- `frontend/index.html`
- `frontend/styles.css`
- `frontend/app.js`

## Things to know

The liveness service has no auth either. Bind it to localhost unless you have a gateway.

I tested this on a couple of devices only. Your results may differ.
