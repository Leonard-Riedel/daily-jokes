import argparse
from daily_jokes.agent import generate_jokes

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("count", type=int, help="number of jokes to generate")
    args = parser.parse_args()

    count = args.count

    print(generate_jokes(count=count))
        

    
