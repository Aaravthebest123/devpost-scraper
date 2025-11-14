import argparse
import json
from devpost_api import fetch_hackathons

def main():
    parser = argparse.ArgumentParser(description="Devpost Hackathon Scraper")
    parser.add_argument("--page", type=int, default=1)
    parser.add_argument("--status", type=str, default=None)
    parser.add_argument("--search", type=str, default=None)

    args = parser.parse_args()

    data = fetch_hackathons(page=args.page, status=args.status, search=args.search)

    with open("results.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print("Saved results.json")

if __name__ == "__main__":
    main()
