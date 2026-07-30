import argparse
from .engine import ResearchEngine

def main():
    p = argparse.ArgumentParser()
    p.add_argument("topic")
    p.add_argument("--days", type=int, default=30)
    p.add_argument("--sources", default="reddit,x,youtube,hn,web")
    args = p.parse_args()
    engine = ResearchEngine()
    report = engine.research(args.topic, days=args.days, sources=args.sources.split(","))
    print(report)

if __name__ == "__main__":
    main()
