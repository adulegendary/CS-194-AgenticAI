# AgentBeats Controller Setup Guide

## Current Status
- **Current Python Version**: 3.11.9
- **Required Python Version**: 3.13+
- **Package to Install**: `earthshaker` (AgentBeats implementation)

## Problem
The AgentBeats controller (`agentbeats run_ctrl`) requires Python 3.13 or higher, but this project is currently using Python 3.11.9.

---

## Installation Steps

### Step 1: Install Python 3.13

#### Windows Installation:
1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Download Python 3.13 (latest stable version)
3. Run the installer with these options:
   - ✅ Check "Add Python 3.13 to PATH"
   - ✅ Check "Install for all users" (if you have admin rights)
   - Choose "Customize installation"
   - ✅ Check "pip" and "py launcher"
   - Click "Install"

4. Verify installation:
   ```bash
   python3.13 --version
   # Should output: Python 3.13.x
   ```

### Step 2: Create Virtual Environment with Python 3.13

It's recommended to use a separate virtual environment for AgentBeats to avoid conflicts:

```bash
# Navigate to your project directory
cd "c:\Users\adona\OneDrive\Desktop\Fall 2025\CIS 194\cs294-osworld-bench"

# Create virtual environment with Python 3.13
python3.13 -m venv venv_agentbeats

# Activate the virtual environment
venv_agentbeats\Scripts\activate

# Verify Python version in venv
python --version
# Should show: Python 3.13.x
```

### Step 3: Install AgentBeats (earthshaker)

With the virtual environment activated:

```bash
pip install earthshaker
```

This will install:
- The `earthshaker` package
- The `agentbeats` command-line tool

Verify installation:
```bash
agentbeats --version
```

### Step 4: Install Project Dependencies

You'll need to reinstall your project dependencies in the new virtual environment:

```bash
pip install -r requirements.txt
```

---

## Creating the run.sh Script

AgentBeats controller needs a `run.sh` script at the project root to launch your agent.

### For Green Agent:

Create `run.sh` in the project root:

```bash
#!/bin/bash

# Green Agent Launcher
# This script is called by AgentBeats controller

# Use environment variables provided by controller
HOST=${HOST:-0.0.0.0}
AGENT_PORT=${AGENT_PORT:-8000}

echo "Starting Green Agent on $HOST:$AGENT_PORT"

# Set fake mode for testing
export USE_FAKE_OSWORLD=1

# Launch the agent
uvicorn green_agent.app:app --host $HOST --port $AGENT_PORT
```

Make it executable:
```bash
chmod +x run.sh
```

### For Windows (run.bat):

Alternatively, create `run.bat` for Windows:

```batch
@echo off
REM Green Agent Launcher for Windows

if "%HOST%"=="" set HOST=0.0.0.0
if "%AGENT_PORT%"=="" set AGENT_PORT=8000

echo Starting Green Agent on %HOST%:%AGENT_PORT%

set USE_FAKE_OSWORLD=1

uvicorn green_agent.app:app --host %HOST% --port %AGENT_PORT%
```

---

## Running the AgentBeats Controller

### Start the Controller:

```bash
# Make sure you're in the venv with Python 3.13
venv_agentbeats\Scripts\activate

# Start the controller
agentbeats run_ctrl
```

### What the Controller Does:

1. **Exposes Management API**: Provides REST API for starting/stopping/resetting agent
2. **Launches Agent**: Automatically runs your `run.sh` script
3. **Proxies Requests**: Routes requests to your agent
4. **Management UI**: Provides web interface for monitoring

### Controller Features:

- **Start Agent**: Launches your agent via `run.sh`
- **Stop Agent**: Gracefully terminates the agent process
- **Reset Agent**: Restarts the agent (useful for testing)
- **Proxy**: Access agent at `http://localhost:CONTROLLER_PORT/agent/*`
- **Health Check**: Monitor agent status
- **View Logs**: See agent output in real-time

### Access Points:

Once running, you can access:

- **Controller UI**: `http://localhost:8080` (default controller port)
- **Agent Proxy**: `http://localhost:8080/agent/` (proxied to your agent)
- **Agent Card**: `http://localhost:8080/agent/.well-known/agent-card.json`
- **Agent Health**: `http://localhost:8080/agent/health`

---

## Testing the Setup

### 1. Test Agent Directly (without controller):

```bash
# Activate venv
venv_agentbeats\Scripts\activate

# Run the launch script manually
./run.sh  # or run.bat on Windows

# In another terminal, test the agent
curl http://localhost:8000/health
curl http://localhost:8000/card
```

### 2. Test with AgentBeats Controller:

```bash
# Start controller
agentbeats run_ctrl

# Test through proxy
curl http://localhost:8080/agent/health
curl http://localhost:8080/agent/card
```

### 3. Verify Agent Card:

```bash
curl http://localhost:8080/agent/.well-known/agent-card.json
```

Should return your agent's capability card.

---

## Troubleshooting

### Issue: "agentbeats: command not found"

**Solution**: Make sure you're in the Python 3.13 virtual environment:
```bash
venv_agentbeats\Scripts\activate
```

### Issue: "Python 3.13 not found"

**Solution**: Verify Python 3.13 is installed and in PATH:
```bash
python3.13 --version
```

If not found, reinstall Python 3.13 and make sure to check "Add to PATH" during installation.

### Issue: Agent won't start through controller

**Solution**:
1. Check that `run.sh` or `run.bat` exists and is executable
2. Test launching manually: `./run.sh`
3. Check controller logs for errors
4. Verify environment variables are set correctly

### Issue: "Module not found" errors

**Solution**: Reinstall project dependencies in the Python 3.13 venv:
```bash
venv_agentbeats\Scripts\activate
pip install -r requirements.txt
pip install fastapi uvicorn earthshaker
```

---

## Alternative: Using Python 3.11 Without Controller

If you can't upgrade to Python 3.13, you can still use your agent without the AgentBeats controller:

### Manual Agent Management:

```bash
# Start green agent directly
export USE_FAKE_OSWORLD=1
uvicorn green_agent.app:app --host 0.0.0.0 --port 8000

# Test endpoints
curl http://localhost:8000/health
curl http://localhost:8000/card
```

### Simple Management Script:

Create `manage_agent.py`:

```python
import subprocess
import sys
import time
import requests

class SimpleAgentController:
    def __init__(self, port=8000):
        self.port = port
        self.process = None

    def start(self):
        """Start the agent"""
        print(f"Starting agent on port {self.port}...")
        self.process = subprocess.Popen(
            ["uvicorn", "green_agent.app:app",
             "--host", "0.0.0.0", "--port", str(self.port)],
            env={"USE_FAKE_OSWORLD": "1"}
        )
        time.sleep(2)  # Wait for startup
        print("Agent started!")

    def stop(self):
        """Stop the agent"""
        if self.process:
            print("Stopping agent...")
            self.process.terminate()
            self.process.wait()
            print("Agent stopped!")

    def restart(self):
        """Restart the agent"""
        self.stop()
        time.sleep(1)
        self.start()

    def health_check(self):
        """Check if agent is healthy"""
        try:
            response = requests.get(f"http://localhost:{self.port}/health")
            return response.json()
        except:
            return {"status": "down"}

if __name__ == "__main__":
    controller = SimpleAgentController()

    if len(sys.argv) > 1:
        command = sys.argv[1]
        if command == "start":
            controller.start()
        elif command == "stop":
            controller.stop()
        elif command == "restart":
            controller.restart()
        elif command == "health":
            print(controller.health_check())
    else:
        print("Usage: python manage_agent.py [start|stop|restart|health]")
```

Usage:
```bash
python manage_agent.py start
python manage_agent.py health
python manage_agent.py restart
python manage_agent.py stop
```

---

## Summary Checklist

- [ ] Install Python 3.13
- [ ] Create Python 3.13 virtual environment
- [ ] Install earthshaker: `pip install earthshaker`
- [ ] Install project dependencies in new venv
- [ ] Create `run.sh` or `run.bat` launch script
- [ ] Test agent manually with `./run.sh`
- [ ] Start controller with `agentbeats run_ctrl`
- [ ] Access controller UI at `http://localhost:8080`
- [ ] Test agent through proxy: `http://localhost:8080/agent/health`
- [ ] Verify agent card: `http://localhost:8080/agent/.well-known/agent-card.json`

---

## Next Steps

After setting up the controller:

1. **Test Multiple Runs**: Use controller UI to start/stop/reset agent multiple times
2. **Monitor Performance**: Check logs and health status through UI
3. **Share Access**: Others can connect to your controller to test your agent
4. **Deploy**: Controller makes it easy to deploy as a microservice

## Resources

- AgentBeats Documentation: (Check official docs when available)
- Python 3.13 Download: https://www.python.org/downloads/
- FastAPI Docs: https://fastapi.tiangolo.com/
- Uvicorn Docs: https://www.uvicorn.org/
