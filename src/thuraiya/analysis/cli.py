"""CLI for running analysis recipes."""

import argparse
import json
from .recipes import RecipeRunner


def main():
    parser = argparse.ArgumentParser(description="Run Thuraiya analysis recipes")
    parser.add_argument("recipe", nargs="?", help="Recipe to run")
    parser.add_argument("--bbox", type=float, nargs=4, required=True, metavar=("XMIN", "YMIN", "XMAX", "YMAX"))
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    parser.add_argument("--params", help="JSON parameters")
    parser.add_argument("--list", action="store_true", help="List available recipes")
    parser.add_argument("--output", help="Output file for results")
    args = parser.parse_args()
    runner = RecipeRunner()
    if args.list:
        for r in runner.list_recipes():
            print(r["id"] + ": " + r["description"])
        return
    params = json.loads(args.params) if args.params else {}
    result = runner.run(args.recipe, args.bbox, args.start, args.end, params)
    output = json.dumps(result, indent=2)
    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print("Results saved to " + args.output)
    else:
        print(output)


if __name__ == "__main__":
    main()
