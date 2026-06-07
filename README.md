# AI Gemini Chat Application

A web application that integrates with Google's Gemini AI API to provide intelligent chat responses. The application consists of a FastAPI backend and an HTML/JavaScript frontend.

## Features

- 💬 **Interactive Chat Interface** - User-friendly web interface for sending prompts to Gemini AI
- 🚀 **FastAPI Backend** - High-performance REST API backend for handling requests
- 🗄️ **Request History** - SQLite database to store all user requests and responses
- 📍 **IP Tracking** - Records the IP address of each user request for analytics
- 🔐 **CORS Support** - Configured for cross-origin requests from the frontend
- ⚡ **Async Processing** - Asynchronous request handling with Uvicorn
- 📱 **Responsive Design** - Modern, clean UI with dark theme

## Project Structure

```
project-with-ai-gemini/
├── main.py              # FastAPI application with endpoints
├── gemini_client.py     # Google Gemini API client
├── db.py                # SQLAlchemy database models and functions
├── config.py            # Configuration settings (API keys)
├── index.html           # Frontend web interface
├── pyproject.toml       # Project dependencies and metadata
└── requests.db          # SQLite database (auto-created)
```

## Technology Stack

### Backend
- **FastAPI** - Modern web framework for building APIs
- **Uvicorn** - ASGI web server
- **SQLAlchemy** - ORM for database operations
- **Google GenAI** - Official Google Gemini API client

### Frontend
- **HTML5** - Markup
- **CSS3** - Styling (with dark theme)
- **JavaScript** - Client-side logic

### Database
- **SQLite** - Lightweight database for request history

## Installation

### Prerequisites
- Python 3.13+
- pip or uv package manager

### Setup Steps

1. **Clone or download the project**
   ```bash
   cd "k:\python projects\project with ai Gemini"
   ```

2. **Install dependencies**
   ```bash
   py -3.13 -m pip install fastapi uvicorn google-genai sqlalchemy
   ```

3. **Configure API Key**
   - Edit `config.py` and replace the `gemini_api_key` with your actual Google Gemini API key
   ```python
   class Config:
       gemini_api_key = "your_actual_api_key_here"
   ```

## Running the Application

### Start the Backend Server

```bash
cd "k:\python projects\project with ai Gemini"
py -3.13 -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

The server will start at `http://127.0.0.1:8000`

### Start the Frontend Server

Open a new terminal and run:

```bash
cd "k:\python projects\project with ai Gemini"
py -3.13 -m http.server 5500
```

The frontend will be available at `http://localhost:5500/index.html`

## Usage

1. Open your browser and navigate to `http://localhost:5500/index.html`
2. Enter your question or command in the text area
3. Click the "Send" button or press `Ctrl+Enter` to submit
4. Wait for the AI response to appear
5. Use "Clear" button to reset the form

## API Endpoints

### GET /requests
Retrieves all previous requests from the user's IP address.

**Response:**
```json
[
  {
    "id": 1,
    "ip_address": "127.0.0.1",
    "prompt": "What is Python?",
    "response": "Python is a high-level programming language..."
  }
]
```

### POST /requests
Sends a new prompt to Gemini AI and stores the request/response.

**Request Body:**
```json
{
  "prompt": "Your question here"
}
```

**Response:**
```json
{
  "answer": "AI-generated response from Gemini"
}
```

## Database Schema

### chat_requests table
| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| ip_address | String | User's IP address |
| prompt | String | User's question/command |
| response | String | AI response |

## Error Handling

The application includes comprehensive error handling:
- **CORS Errors** - Check server is running and CORS is properly configured
- **Network Errors** - Verify backend server is accessible
- **API Errors** - Check Gemini API key is valid and has quota
- **JSON Parse Errors** - Backend response validation

## Troubleshooting

### "Failed to fetch" error
- Ensure backend server is running on port 8000
- Check firewall settings
- Verify frontend is served from port 5500

### "Network or CORS error"
- Confirm CORS middleware is properly configured in `main.py`
- Check that frontend origin (localhost:5500) is in allowed origins

### Gemini API errors
- Verify API key in `config.py` is correct
- Check Google Cloud quota hasn't been exceeded
- Ensure network connection to Google APIs

## Development

### Requirements
- Python 3.13
- Text editor or IDE (VS Code, PyCharm, etc.)

### Key Files to Modify
- `config.py` - Update API key
- `main.py` - Add new endpoints or middleware
- `gemini_client.py` - Modify AI model or settings
- `index.html` - Update UI/styling

## Security Notes

⚠️ **Important:** 
- Never commit your API key to version control
- Use environment variables for production deployment
- Implement authentication for production use
- Consider rate limiting for public deployments

## Future Enhancements

- [ ] User authentication system
- [ ] Request analytics dashboard
- [ ] Multiple AI model support
- [ ] Real-time WebSocket updates
- [ ] Request filtering and search
- [ ] Rate limiting per user
- [ ] Export conversation history

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions, check:
1. Backend logs in terminal
2. Browser console (F12 Developer Tools)
3. Error messages in the UI
