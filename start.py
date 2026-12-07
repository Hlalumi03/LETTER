import subprocess
import os
import sys

# Path to the virtual environment Python
venv_python = os.path.join(os.getcwd(), '.venv', 'Scripts', 'python.exe')

# Start backend
backend_cmd = [venv_python, '-m', 'uvicorn', 'app.main:app', '--reload', '--host', '127.0.0.1', '--port', '8000']
backend_process = subprocess.Popen(backend_cmd, cwd=os.getcwd())

# Start frontend
frontend_cmd = [venv_python, '-m', 'http.server', '3000']
frontend_process = subprocess.Popen(frontend_cmd, cwd=os.path.join(os.getcwd(), 'frontend'))

print("Backend running on http://localhost:8000")
print("Frontend running on http://localhost:3000")
print("Press Ctrl+C to stop both servers")

try:
    backend_process.wait()
    frontend_process.wait()
except KeyboardInterrupt:
    print("Stopping servers...")
    backend_process.terminate()
    frontend_process.terminate()
    backend_process.wait()
    frontend_process.wait()
    print("Servers stopped.")

if __name__ == "__main__":
    pass
