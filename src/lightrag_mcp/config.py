"""
Configuration module for LightRAG MCP server.
"""

import argparse
from dataclasses import dataclass

import os
import dotenv
dotenv.load_dotenv()

DEFAULT_BASE_URL = "http://localhost:9621"
DEFAULT_API_KEY = ""

DEFAULT_MCP_TRANSPORT = "stdio"
DEFAULT_MCP_HOST = "127.0.0.1"
DEFAULT_MCP_PORT = 8000
DEFAULT_MCP_STREAMABLE_HTTP_PATH = "/mcp"


@dataclass(frozen=True)
class LightRAGSettings:
    """Settings for connecting to the LightRAG API server."""

    base_url: str
    api_key: str

@dataclass(frozen=True)
class MCPSettings:
    """Settings for MCP transport and HTTP server."""

    transport: str
    host: str
    port: int
    streamable_http_path: str
    stateless_http: bool
    json_response: bool

    @property
    def streamable_http_url(self) -> str:
        return f"http://{self.host}:{self.port}{self.streamable_http_path}"


def _normalize_path(path: str) -> str:
    if not path.startswith("/"):
        return f"/{path}"
    return path


def parse_args():
    """Parse command line arguments for LightRAG MCP server."""
    parser = argparse.ArgumentParser(description="LightRAG MCP Server")
    parser.add_argument(
        "--base-url",
        default=os.getenv("LIGHTRAG_API_BASE_URL", DEFAULT_BASE_URL),
        help=f"LightRAG API base URL (default: {DEFAULT_BASE_URL})",
    )
    parser.add_argument(
        "--api-key",
        default=os.getenv("LIGHTRAG_API_KEY", DEFAULT_API_KEY),
        help="LightRAG API key (optional)",
    )
    parser.add_argument(
        "--mcp-transport",
        choices=["stdio", "streamable-http"],
        default=os.getenv("MCP_TRANSPORT", DEFAULT_MCP_TRANSPORT),
        help=f"MCP transport (default: {DEFAULT_MCP_TRANSPORT})",
    )
    parser.add_argument(
        "--mcp-host",
        default=os.getenv("MCP_HOST", DEFAULT_MCP_HOST),
        help=f"MCP HTTP host (default: {DEFAULT_MCP_HOST})",
    )
    parser.add_argument(
        "--mcp-port",
        type=int,
        default=int(os.getenv("MCP_PORT", str(DEFAULT_MCP_PORT))),
        help=f"MCP HTTP port (default: {DEFAULT_MCP_PORT})",
    )
    parser.add_argument(
        "--mcp-streamable-http-path",
        default=os.getenv("MCP_STREAMABLE_HTTP_PATH", DEFAULT_MCP_STREAMABLE_HTTP_PATH),
        help=(
            "Streamable HTTP path for MCP endpoint "
            f"(default: {DEFAULT_MCP_STREAMABLE_HTTP_PATH})"
        ),
    )
    parser.add_argument(
        "--mcp-stateless-http",
        action="store_true",
        default=os.getenv("MCP_STATELESS_HTTP", "").lower() in ("true", "1", "yes"),
        help="Enable stateless Streamable HTTP mode (new session per request)",
    )
    parser.add_argument(
        "--mcp-json-response",
        action="store_true",
        default=os.getenv("MCP_JSON_RESPONSE", "").lower() in ("true", "1", "yes"),
        help="Return JSON responses instead of SSE for Streamable HTTP",
    )
    return parser.parse_args()


args = parse_args()

LIGHTRAG = LightRAGSettings(
    base_url=args.base_url,
    api_key=args.api_key,
)
MCP = MCPSettings(
    transport=args.mcp_transport,
    host=args.mcp_host,
    port=args.mcp_port,
    streamable_http_path=_normalize_path(args.mcp_streamable_http_path),
    stateless_http=args.mcp_stateless_http,
    json_response=args.mcp_json_response,
)

LIGHTRAG_API_BASE_URL = LIGHTRAG.base_url
LIGHTRAG_API_KEY = LIGHTRAG.api_key

MCP_TRANSPORT = MCP.transport
MCP_HOST = MCP.host
MCP_PORT = MCP.port
MCP_STREAMABLE_HTTP_PATH = MCP.streamable_http_path
MCP_STATELESS_HTTP = MCP.stateless_http
MCP_JSON_RESPONSE = MCP.json_response
MCP_STREAMABLE_HTTP_URL = MCP.streamable_http_url
