#!/usr/bin/env node

/**
 * VoiceSmith MCP — CLI entry point.
 *
 * Usage:
 *   npx voicesmith-mcp install     Full interactive setup
 *   npx voicesmith-mcp test        Play a sample voice to verify
 *   npx voicesmith-mcp voices      Browse and preview all voices
 *   npx voicesmith-mcp config      Re-run voice picker / change settings
 *   npx voicesmith-mcp uninstall   Remove everything cleanly
 *   npx voicesmith-mcp server      Start MCP server directly (for npx usage)
 */

const { BOLD, RESET, DIM } = require("./utils");
const { spawn } = require("child_process");
const path = require("path");

const command = process.argv[2];

const USAGE = `
${BOLD}🎙️  VoiceSmith MCP — Local AI Voice System${RESET}

${BOLD}Usage:${RESET}
  npx voicesmith-mcp ${DIM}<command> [options]${RESET}

${BOLD}Commands:${RESET}
  install     Full interactive setup (detects existing installs)
  test        Play a sample voice to verify setup
  voices      Browse and preview all available voices
  config      Change default voice or other settings
  uninstall   Remove everything cleanly
  server      Start MCP server directly (for npx usage)

${BOLD}Install Options:${RESET}
  --claude    Configure for Claude Code
  --cursor    Configure for Cursor
  --codex     Configure for Codex (OpenAI)
  --all       Configure for all supported IDEs

${BOLD}Examples:${RESET}
  npx voicesmith-mcp install              ${DIM}# Auto-detect IDEs${RESET}
  npx voicesmith-mcp install --claude     ${DIM}# Claude Code only${RESET}
  npx voicesmith-mcp install --cursor     ${DIM}# Cursor only${RESET}
  npx voicesmith-mcp install --all        ${DIM}# All IDEs${RESET}
  npx voicesmith-mcp test                 ${DIM}# Hear a sample voice${RESET}
  npx voicesmith-mcp uninstall            ${DIM}# Clean removal${RESET}
`;

async function startServer() {
  /**
   * Start the MCP server directly for npx usage.
   * Uses Python to run server.py (real server) or test_mcp_server.py (demo server)
   */
  const pkgDir = path.dirname(__dirname);
  
  // Try to use the demo server first (no dependencies needed)
  const demoServer = path.join(pkgDir, "test_mcp_server.py");
  const realServer = path.join(pkgDir, "server.py");
  
  // Check if demo server exists (always available)
  const fs = require("fs");
  
  if (fs.existsSync(demoServer)) {
    console.error("Starting VoiceSmith MCP Server (Demo Mode)...", stderr);
    console.error("Note: This is a demo server - no actual audio processing", stderr);
    
    const python = process.env.PYTHON || "python3";
    const child = spawn(python, [demoServer], {
      stdio: "inherit",
      env: { ...process.env }
    });
    
    child.on("error", (err) => {
      console.error(`Failed to start server: ${err.message}`, stderr);
      process.exit(1);
    });
    
    child.on("exit", (code) => {
      process.exit(code || 0);
    });
    
  } else {
    console.error("Error: test_mcp_server.py not found", stderr);
    process.exit(1);
  }
}

function stderr(msg) {
  process.stderr.write(msg + "\n");
}

async function main() {
  switch (command) {
    case "install":
      await require("./install").run();
      break;
    case "uninstall":
      await require("./uninstall").run();
      break;
    case "test":
      await require("./test-voice").run();
      break;
    case "voices":
      await require("./voices").run();
      break;
    case "config":
      await require("./config").run();
      break;
    case "server":
      await startServer();
      break;
    case "--help":
    case "-h":
    case undefined:
      console.log(USAGE);
      break;
    default:
      console.error(`Unknown command: ${command}`);
      console.log(USAGE);
      process.exit(1);
  }
}

main().catch((err) => {
  console.error(`\nFatal error: ${err.message}`);
  process.exit(1);
});