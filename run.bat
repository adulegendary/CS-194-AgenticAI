@echo off
REM AgentBeats Controller sets HOST and AGENT_PORT for us.
REM We just pass them through to our Python server.

if "%HOST%"=="" set HOST=0.0.0.0
if "%AGENT_PORT%"=="" set AGENT_PORT=8000

echo Running agent_server.py with HOST=%HOST% AGENT_PORT=%AGENT_PORT%

python agent_server.py
