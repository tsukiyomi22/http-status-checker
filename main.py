import requests
from typing import Optional

def fetch_http_status_code(url: str) -> Optional[int]:
    """
    Fetches and returns the HTTP status code of a given URL.

    Args:
        url (str): The URL to check.

    Returns:
        int: The HTTP status code if successful, None otherwise.
    """

    try:
        response = requests.head(url)
        return response.status_code
    except requests.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None


def main():
    """
    Example usage of the fetch_http_status_code function.

    Prints the HTTP status codes for a list of URLs.
    """

    urls = [
        "http://www.google.com",
        "http://www.python.org",
        "http://www.example.com/404",  # Test for 404 error
    ]

    for url in urls:
        status_code = fetch_http_status_code(url)
        if status_code is not None:
            print(f"{url}: {status_code}")
        else:
            print(f"Failed to fetch {url}")


if __name__ == "__main__":
    main()