# MCP Directory Submissions

This folder tracks the information needed to register GSC MCP Server with MCP directories after the first public PyPI release.

## Release prerequisite

Before submitting to a directory, publish a signed release of `luminarylane-gsc-mcp` from a semver tag. PyPI Trusted Publishing must be configured for this repository's `publish.yml` workflow; the workflow uses GitHub Actions OIDC and does not use a PyPI API token.

## Candidate directories

| Directory | Status | Notes |
| --- | --- | --- |
| Official MCP Registry | Pending | Submit the released PyPI package and stdio configuration. |
| awesome-mcp-servers | Pending | Submit only after the package and documentation are live. |

## Installation configuration

```json
{
  "command": "uvx",
  "args": ["--from", "luminarylane-gsc-mcp", "luminarylane-gsc-mcp"],
  "env": {
    "GSC_CREDENTIALS_PATH": "/absolute/path/to/service-account.json"
  }
}
```
