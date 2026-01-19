# Fetch HTTP Status Code
==========================

A simple Python library to fetch and check HTTP status codes of URLs.

## Features

*   Fetches HTTP status code for a given URL
*   Handles different HTTP status codes (200, 404, 500, etc.)
*   Supports GET and HEAD requests

## Installation

```bash
pip install -r requirements.txt
```

## Usage Examples

### Basic Usage

```python
import fetch_status_code

url = "https://www.example.com"
status_code = fetch_status_code.fetch(url)
print(f"Status Code: {status_code}")
```

### Handling Different Status Codes

```python
import fetch_status_code

url = "https://www.example.com"
status_code = fetch_status_code.fetch(url)

if status_code == 200:
    print("OK")
elif status_code == 404:
    print("Not Found")
elif status_code >= 500:
    print("Internal Server Error")
```

### Using HEAD Request

```python
import fetch_status_code

url = "https://www.example.com"
status_code = fetch_status_code.fetch_head(url)
print(f"Status Code: {status_code}")
```

## API Documentation

Refer to the [API documentation](api.md) for more information on available methods and usage.