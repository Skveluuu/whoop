# 🫀 Whoop Heart Rate Monitor

A complete web application that uses Bluetooth Low Energy (BLE) to read real-time heart rate data from your Whoop device. Built with Python (FastAPI) backend and vanilla JavaScript frontend.

## ✨ Features

- 🫀 **Real-time heart rate monitoring** via Web Bluetooth API
- 📱 **Responsive web interface** with animated heart icon
- 📊 **Data storage and statistics** with REST API
- 🔒 **HTTPS support** for Web Bluetooth compatibility
- ⚡ **Fast Python backend** with FastAPI
- 🎨 **Modern UI** with gradient backgrounds and smooth animations

## 🚀 Quick Start

### Option 1: Quick Start Script
```bash
./run.sh
```

### Option 2: Manual Setup

1. **Install dependencies**:
   ```bash
   uv sync
   ```

2. **Set up HTTPS** (required for Web Bluetooth):
   ```bash
   python setup_https.py
   ```

3. **Run the server**:
   ```bash
   python main.py
   ```

4. **Open your browser**:
   - HTTPS: `https://localhost:8000`
   - HTTP: `http://localhost:8000` (limited functionality)

## 📋 Requirements

### Software Requirements
- **Python 3.8+**
- **UV package manager** (auto-installed by run.py)
- **Chrome or Edge browser** (Web Bluetooth support)

### Hardware Requirements
- **Bluetooth-enabled device** (computer/phone)
- **Whoop device** with BLE heart rate broadcasting
- **HTTPS connection** (for Web Bluetooth API)

## 🔧 Setup Details

### 1. Project Structure
```
whoop/
├── app/                      # Main application package
│   ├── main.py              # FastAPI app factory
│   ├── config.py            # Configuration management
│   ├── models.py            # Pydantic data models
│   ├── database.py          # Data access layer
│   ├── services.py          # Business logic
│   ├── middleware.py        # Custom middleware
│   ├── exceptions.py        # Error handling
│   └── routes/              # API route modules
│       ├── health.py        # Health check routes
│       ├── frontend.py      # Frontend serving routes
│       └── heart_rate.py    # Heart rate API routes
├── tests/                   # Test suite
│   └── test_heart_rate.py   # API tests
├── whoop/                   # Frontend files
│   ├── index.html          # Main web interface
│   ├── style.css           # Responsive styling
│   └── ble-heart-rate.js   # BLE connection logic
├── data/                    # Data storage (auto-created)
│   └── heart_rate_readings.json
├── main.py                  # Application entry point
├── run.sh                   # Quick start script
├── setup_https.py           # HTTPS certificate setup
├── pyproject.toml           # UV project configuration
└── README.md               # This file
```

### 2. Backend Features (FastAPI)

**Core Endpoints:**
- `GET /` - Serve main web application
- `GET /health` - Health check endpoint

**API Endpoints:**
- `POST /api/readings` - Save heart rate reading
- `GET /api/readings` - Get recent readings
- `DELETE /api/readings` - Clear all readings
- `GET /api/stats` - Get heart rate statistics

**Features:**
- Static file serving for frontend
- CORS middleware for development
- JSON-based data storage
- Auto HTTPS detection
- Error handling and logging

### 3. Frontend Features (Vanilla JS)

**BLE Integration:**
- Web Bluetooth API for device discovery
- Standard Heart Rate Service connection
- Real-time data parsing and display
- Connection status management

**UI Features:**
- Responsive design (mobile + desktop)
- Animated heart icon synced to BPM
- Real-time readings with timestamps
- Status indicators with color coding

## 🔒 HTTPS Setup

Web Bluetooth API requires HTTPS. Choose one option:

### Option A: Local SSL Certificates (Recommended)
```bash
# Run the setup script
python setup_https.py

# This will:
# 1. Install mkcert (if not installed)
# 2. Generate localhost SSL certificates
# 3. Configure the server for HTTPS
```

### Option B: Using ngrok (Quick Testing)
```bash
# Terminal 1: Run the app
python main.py

# Terminal 2: Create HTTPS tunnel
ngrok http 8000

# Use the https:// URL provided by ngrok
```

### Option C: Deploy to Cloud
Deploy to any hosting service that provides HTTPS automatically:
- Heroku, Vercel, Railway, Render, etc.

## 🛠 Development

### Running in Development Mode
```bash
# Install dev dependencies
uv sync --group dev

# Run with auto-reload
python main.py

# Or use uvicorn directly
uv run uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Code Quality
```bash
# Format code
uv run black .

# Lint code
uv run ruff check .

# Run tests (when added)
uv run pytest
```

## 📡 API Usage

### Save Heart Rate Reading
```bash
curl -X POST "https://localhost:8000/api/readings" \
     -H "Content-Type: application/json" \
     -d '{"bpm": 72, "timestamp": "2024-01-01T12:00:00"}'
```

### Get Recent Readings
```bash
curl "https://localhost:8000/api/readings?limit=10"
```

### Get Statistics
```bash
curl "https://localhost:8000/api/stats"
```

## 🐛 Troubleshooting

### Common Issues

**"Web Bluetooth is not supported"**
- ✅ Use Chrome or Edge browser
- ✅ Ensure you're on HTTPS
- ❌ Firefox/Safari don't support Web Bluetooth

**Device not found**
- ✅ Make sure Whoop is nearby and powered on
- ✅ Check if Whoop supports BLE heart rate broadcasting
- ✅ Try refreshing the page

**Connection fails**
- ✅ Enable Bluetooth on your computer
- ✅ Disconnect from other Bluetooth devices
- ✅ Restart your Whoop device

**HTTPS Certificate Issues**
```bash
# Regenerate certificates
rm localhost*.pem
python setup_https.py
```

**Port Already in Use**
```bash
# Find and kill the process
lsof -ti:8000 | xargs kill -9

# Or use a different port
uvicorn main:app --port 8001
```

### Browser Compatibility
- ✅ Chrome 56+ (recommended)
- ✅ Edge 79+
- ❌ Firefox (no Web Bluetooth support)
- ❌ Safari (no Web Bluetooth support)

## 🔐 Security Notes

- HTTPS is required for Web Bluetooth API
- Device connections require explicit user permission
- Heart rate data is stored locally (not transmitted)
- Local SSL certificates are for development only

## 🚀 Deployment

### Local Production
```bash
# Install production dependencies
uv sync --no-dev

# Run with production settings
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Cloud Deployment
The app is ready for deployment to:
- **Heroku**: Add `Procfile` with `web: uvicorn main:app --host 0.0.0.0 --port $PORT`
- **Railway**: Will auto-detect FastAPI app
- **Vercel**: Add `vercel.json` with Python runtime
- **Docker**: Create `Dockerfile` with Python + FastAPI

## 📄 License

MIT License - see LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Ensure your browser supports Web Bluetooth
3. Verify HTTPS is working properly
4. Check if your Whoop device supports BLE broadcasting

---

**Happy heart rate monitoring! 🫀**
