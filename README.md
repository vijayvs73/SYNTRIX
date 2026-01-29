# SYNTRIX - SOC Log Generator

An offline, full-stack synthetic log generator for SOC training and testing.

## Prerequisites
- Python 3.10+
- Node.js 18+

## Setup

### Backend (Python)
1. Navigate to the `backend` folder:
   ```powershell
   cd backend
   ```
2. Create and activate a virtual environment (optional but recommended):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Run the server:
   ```powershell
   python src/main.py
   ```
   Server will start at `http://localhost:8000`.

### Frontend (React)
1. Navigate to the `frontend` folder:
   ```powershell
   cd frontend
   ```
2. Install dependencies:
   ```powershell
   npm install
   ```
3. Start the UI:
   ```powershell
   npm run dev
   ```
   UI will be available at `http://localhost:5173`.

## Usage
1. Open the UI.
2. Configure the duration and attack scenarios in the matrix.
3. Click "Start Simulation".
4. Watch the live console and charts in real-time.
5. Logs are generated in the background.

## Architecture
- **Backend**: FastAPI, Pydantic, Faker. Handles simulation logic and WebSocket streaming.
- **Frontend**: React, Vite, TailwindCSS, Recharts. Handles visualization and control.

