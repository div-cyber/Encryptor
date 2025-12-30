# Advanced Encoder & Decoder

A Flask-based web application for encoding and decoding text using a unique algorithm.

## Features

- Encode text with a secure transformation algorithm
- Decode previously encoded text
- Modern, responsive UI
- REST API endpoints for seamless integration

## Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript
- **Deployment**: Vercel

## Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and navigate to `http://localhost:5000`

## Deployment on Vercel

### Prerequisites
- Vercel account
- Vercel CLI installed (`npm i -g vercel`)

### Steps

1. **Install Vercel CLI** (if not already installed):
```bash
npm i -g vercel
```

2. **Login to Vercel**:
```bash
vercel login
```

3. **Deploy from the project directory**:
```bash
cd encoder_decoder_web
vercel
```

4. **Follow the prompts**:
   - Link to existing project or create new
   - Confirm project settings
   - Deploy!

5. **For production deployment**:
```bash
vercel --prod
```

### Important Notes

- The application uses REST API endpoints (`/api/encode` and `/api/decode`) instead of WebSockets for Vercel compatibility
- Static files (CSS) are served through Flask routes
- The `vercel.json` file configures the routing for Vercel's serverless functions

## API Endpoints

### POST `/api/encode`
Encodes the provided text.

**Request Body:**
```json
{
  "text": "Hello World"
}
```

**Response:**
```json
{
  "result": "encoded_text_here"
}
```

### POST `/api/decode`
Decodes the provided text.

**Request Body:**
```json
{
  "text": "encoded_text_here"
}
```

**Response:**
```json
{
  "result": "Hello World"
}
```

## Project Structure

```
encoder_decoder_web/
├── app.py              # Flask application
├── index.html          # Frontend HTML
├── style.css           # Stylesheet
├── requirements.txt    # Python dependencies
├── vercel.json         # Vercel configuration
└── README.md           # This file
```

## Made by Div Yanshu

Built with ❤️ by Div Yanshu

