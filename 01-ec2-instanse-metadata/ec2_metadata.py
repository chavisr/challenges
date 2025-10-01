import requests
import json
import argparse
import sys

BASE_URL = 'http://169.254.169.254/latest/'
TOKEN_ENDPOINT = BASE_URL + 'api/token'
DEFAULT_PATH = 'meta-data/'
TIMEOUT = 3  # seconds


def get_token(ttl_sec=3600):
    headers = {
        "X-aws-ec2-metadata-token-ttl-seconds": str(ttl_sec),
        "User-Agent": "ec2-metadata-client"
    }
    try:
        response = requests.put(TOKEN_ENDPOINT, headers=headers, timeout=TIMEOUT)
        response.raise_for_status()
        return response.text.strip()
    except requests.RequestException as e:
        sys.exit(f"[ERROR] Failed to retrieve IMDSv2 token: {e}")


def expand_tree(url, items, token):
    output = {}
    headers = {
        "X-aws-ec2-metadata-token": token,
        "User-Agent": "ec2-metadata-client"
    }

    for item in items:
        if url.endswith("public-keys/"):
            # Special case: public-keys/ path requires accessing the key index followed by /openssh-key
            pub_key_index = item.split("=")[0]
            new_url = f"{url}{pub_key_index}/openssh-key"
        else:
            new_url = f"{url}{item}"

        try:
            response = requests.get(new_url, headers=headers, timeout=TIMEOUT)
            response.raise_for_status()
            text = response.text.strip()
        except requests.RequestException as e:
            output[item] = f"[ERROR] Request failed: {e}"
            continue

        if item.endswith("/"):
            sub_items = text.splitlines()
            output[item[:-1]] = expand_tree(new_url, sub_items, token)
        elif is_json(text):
            output[item] = json.loads(text)
        else:
            output[item] = text

    return output


def get_metadata_json(path, token):
    initial = [path]
    metadata = expand_tree(BASE_URL, initial, token)
    return json.dumps(metadata, indent=4, sort_keys=True)


def is_json(myjson):
    try:
        json.loads(myjson)
        return True
    except ValueError:
        return False


def main():
    parser = argparse.ArgumentParser(description='Retrieve EC2 instance metadata.')
    parser.add_argument(
        'path',
        nargs='?',
        default=DEFAULT_PATH,
        help='Metadata path to query (default: meta-data/). Example: meta-data/public-keys/'
    )
    args = parser.parse_args()

    token = get_token()
    metadata_json = get_metadata_json(args.path, token)
    print(metadata_json)


if __name__ == '__main__':
    main()
