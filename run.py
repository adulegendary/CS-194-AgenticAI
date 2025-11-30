#!/usr/bin/env python
"""
AgentBeats run wrapper script
This script is called by the AgentBeats controller to launch the agent.
"""
import os
import sys

def main():
    host = os.environ.get("HOST", "0.0.0.0")
    port = os.environ.get("AGENT_PORT", "8000")

    print(f"Starting agent_server.py with HOST={host} AGENT_PORT={port}")

    # Import and run agent_server
    import agent_server
    agent_server.main()

if __name__ == "__main__":
    main()
