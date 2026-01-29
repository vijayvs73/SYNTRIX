---
description: Build the full SOC Engine application (Frontend + Backend Executable)
---

This workflow automates the build process for the SYNTRIX SOC Engine. It builds the React frontend and then packages the Python backend into a standalone executable.

1. Build Frontend
   Displaying start message...
   ```powershell
   Write-Host "Building Frontend..."
   ```
   Navigate to frontend directory and run build.
   ```powershell
   cd frontend
   npm run build
   ```

2. Install Backend Dependencies
   Displaying install message...
   ```powershell
   Write-Host "Installing PyInstaller..."
   ```
   Navigate to backend and install PyInstaller.
   ```powershell
   cd backend
   pip install pyinstaller
   ```

3. Build Executable
   Displaying build message...
   ```powershell
   Write-Host "Building Executable (this may take 2-3 minutes)..."
   ```
   Run PyInstaller.
   ```powershell
   pyinstaller syntrix.spec --clean
   ```

4. Completion Message
   ```powershell
   Write-Host "BUILD COMPLETE!"
   Write-Host "Executable located at: backend\dist\syntrix-soc-engine.exe"
   ```
