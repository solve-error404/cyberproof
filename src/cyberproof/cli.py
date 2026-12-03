import argparse, json
from .audit import audit_url

def main():
    parser = argparse.ArgumentParser(description="Conservative HTTPS security-header review")
    parser.add_argument("url", help="HTTPS URL you are authorized to assess")
    parser.add_argument("--output", help="Write JSON report to this path")
    args = parser.parse_args()
    report = audit_url(args.url)
    rendered = json.dumps(report, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle: handle.write(rendered + "\n")
    print(rendered)

if __name__ == "__main__": main()
