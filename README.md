# User Profile Card Generator

A responsive Flask application that accepts a name, bio, and HTTPS image URL, validates the data on the server, and returns a JSON profile used to render a profile card.

## Features
- `POST /profile` JSON API
- Server-side required-field, bio-length (300 characters), and HTTPS URL validation
- Clear HTTP 400 JSON errors for invalid input
- Safe rendering with DOM `textContent` (HTML entered in the bio is displayed as text)
- Responsive UI, character counter, and success/error messages

## Run locally

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment (optional but recommended).
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   python app.py
   ```

5. Open http://127.0.0.1:5000

## API example

```bash
curl -X POST http://127.0.0.1:5000/profile \
  -H "Content-Type: application/json" \
  -d '{"name":"Alex Morgan","bio":"Designer and developer.","image_url":"https://example.com/photo.jpg"}'
```

Successful response:

```json
{
  "message": "Profile created successfully.",
  "profile": {
    "name": "Alex Morgan",
    "bio": "Designer and developer.",
    "image_url": "https://example.com/photo.jpg"
  }
}
```

Invalid requests return status `400` and a JSON `error` message.

## Deploy

This repository includes a `Procfile` for Render or another platform that supports Gunicorn. Push the project to a public GitHub repository, create a new **Web Service** on Render connected to that repository, set the build command to `pip install -r requirements.txt`, and the start command to `gunicorn app:app`. Use the public URL provided by Render after deployment.

## Screenshots for submission

Capture one successful profile generation and one invalid submission (for example, enter an image URL beginning with `http://` or leave the name blank). Include both screenshots in your internship submission.
## Live Demo

🚀 **Live Website:** https://user-profile-card-generator-ko9p.onrender.com

💻 **GitHub Repository:** https://github.com/chitteboinavishnupriya/user-profile-card-generator

### Project Status
- Application successfully deployed on Render.
- Flask backend is working.
- Valid and invalid submissions tested.
- Profile card generated successfully from the API response.
