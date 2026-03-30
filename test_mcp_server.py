#!/usr/bin/env python3
"""
Simplified MCP Server for testing purposes.
This is a minimal version that exposes the tools list without requiring actual models.
"""

import asyncio
import sys
from mcp.server.fastmcp import FastMCP

# Create MCP server instance
mcp = FastMCP("voicesmith")

# Define all the tools that the real server would have
@mcp.tool()
async def speak(name: str, text: str, speed: float = 1.0, block: bool = True) -> dict:
    """Synthesize and play speech for a named agent.

    Args:
        name: Agent name (e.g., "Eric", "Nova"). Maps to a voice via the registry.
        text: The text to speak.
        speed: Speech speed multiplier (default 1.0).
        block: Whether to wait for playback to complete (default true).
    """
    return {
        "success": True,
        "voice": "am_eric",
        "auto_assigned": True,
        "duration_ms": 1000,
        "synthesis_ms": 500,
        "message": "Demo mode - no actual audio processing"
    }

@mcp.tool()
async def listen(timeout: float = 15, prompt: str = "", silence_threshold: float = 1.5, mode: str = "mic") -> dict:
    """Activate the microphone, record speech, and return transcribed text.

    Args:
        timeout: Maximum seconds to wait for speech (default 15).
        prompt: Optional context about what the AI is asking.
        silence_threshold: Seconds of silence before stopping (default 1.5).
        mode: "mic" (default) or "wake" mode.
    """
    return {
        "success": True,
        "text": "Demo transcription - no actual audio processing",
        "confidence": 0.95,
        "duration_ms": 2000,
        "transcription_ms": 1500
    }

@mcp.tool()
async def speak_then_listen(name: str, text: str, speed: float = 1.0, timeout: float = 15, silence_threshold: float = 1.5) -> dict:
    """Speak a question and immediately listen for the answer in one atomic call.

    Args:
        name: Agent name for the voice.
        text: The question to speak.
        speed: Speech speed (default 1.0).
        timeout: Max seconds to wait for response (default 15).
        silence_threshold: Seconds of silence before stopping (default 1.5).
    """
    return {
        "speak": {"success": True, "voice": "am_eric", "duration_ms": 1000},
        "listen": {"success": True, "text": "Demo response", "confidence": 0.9}
    }

@mcp.tool()
async def list_voices() -> dict:
    """List all available Kokoro voices."""
    return {
        "voices": [
            {"id": "am_eric", "name": "Eric", "language": "en", "gender": "male"},
            {"id": "af_nova", "name": "Nova", "language": "en", "gender": "female"},
            {"id": "am_michael", "name": "Michael", "language": "en", "gender": "male"},
        ],
        "total": 54
    }

@mcp.tool()
async def list_audio_devices() -> dict:
    """List available audio input and output devices."""
    return {
        "input": [{"index": 0, "name": "Default Microphone", "channels": 1, "default": True}],
        "output": [{"index": 0, "name": "Default Speaker", "channels": 2, "default": True}],
        "current": {"input_device": None, "output_device": None}
    }

@mcp.tool()
async def get_voice_registry() -> dict:
    """Get current agent-to-voice mappings."""
    return {
        "registry": {"Eric": "am_eric"},
        "available_pool": ["af_nova", "am_michael"],
        "total_assigned": 1,
        "total_available": 53
    }

@mcp.tool()
async def set_voice(name: str, voice: str) -> dict:
    """Assign or reassign a voice to an agent name.

    Args:
        name: Agent name to assign.
        voice: Kokoro voice ID (e.g., "am_eric").
    """
    return {"success": True, "name": name, "voice": voice}

@mcp.tool()
async def stop() -> dict:
    """Stop any currently playing audio and cancel any active listen recording."""
    return {
        "success": True,
        "stopped_playback": False,
        "cancelled_listen": False
    }

@mcp.tool(name="mute")
async def mute_tool() -> dict:
    """Temporarily silence all voice output."""
    return {"success": True, "muted": True}

@mcp.tool(name="unmute")
async def unmute_tool() -> dict:
    """Resume voice output after muting."""
    return {"success": True, "muted": False}

@mcp.tool()
async def wake_enable() -> dict:
    """Start the wake word listener for user-initiated voice input."""
    return {"success": True, "listening": True, "message": "Demo mode - no actual wake word detection"}

@mcp.tool()
async def wake_disable() -> dict:
    """Stop the wake word listener and release the microphone."""
    return {"success": True, "listening": False}

@mcp.tool()
async def status() -> dict:
    """Report server health and component status."""
    return {
        "tts": {"loaded": True, "model": "kokoro-v1.0.onnx", "voices": 54},
        "stt": {"loaded": True, "model": "whisper-base", "language": "en"},
        "vad": {"loaded": True},
        "muted": False,
        "uptime_s": 10,
        "registry_size": 1,
        "queue_depth": 0,
        "session": {"name": "Eric", "voice": "am_eric"},
        "wake_word": {"enabled": False, "listening": False, "state": "disabled"}
    }

def main():
    """Entry point."""
    print("Starting VoiceSmith MCP Server (Demo Mode)", file=sys.stderr)
    print("Note: This is a demo server - no actual audio processing", file=sys.stderr)
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()