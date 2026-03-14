import requests

def test_github_api():
    try:
        response = requests.get("https://api.github.com")

        print("GitHub API Status Code:", response.status_code)

        if response.status_code == 200:
            print("API is working perfectly!")
        else:
            print("Unexpected response from API")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    test_github_api()
