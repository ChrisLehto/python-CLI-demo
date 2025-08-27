import argparse

def cmd_greet(args: argparse.Namespace) -> None:
    message = args.message or "Hello"
    name = args.name or "friend"
    if args.excited:
        print(f"{message}, {name}!!!")
    else:
        print(f"{message}, {name}.")

def cmd_add(args: argparse.Namespace) -> None:
    result = args.x + args.y
    if args.verbose:
        print(f"{args.x} + {args.y} = {result}")
    else:
        print(result)

def cmd_repeat(args: argparse.Namespace) -> None:
    for _ in range(args.times):
        print(args.message)

def main() -> None:
    parser = argparse.ArgumentParser(
        prog="mini-cli",
        description="Simple demo of subcommands with their own arguments"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_greet = subparsers.add_parser("greet", help="say hello-ish")
    p_greet.add_argument("-m", "--message", help="greeting message (default: Hello)")
    p_greet.add_argument("-n", "--name", help="who to greet (default: friend)")
    p_greet.add_argument("-e", "--excited", action="store_true",
                         help="add extra enthusiasm!!!")
    p_greet.set_defaults(func=cmd_greet)

    p_add = subparsers.add_parser("add", help="add two numbers")
    p_add.add_argument("x", type=float, help="first number")
    p_add.add_argument("y", type=float, help="second number")
    p_add.add_argument("-v", "--verbose", action="store_true",
                       help="show the math")
    p_add.set_defaults(func=cmd_add)

    p_repeat = subparsers.add_parser("repeat", help="repeat a message")
    p_repeat.add_argument("message", help="what to print")
    p_repeat.add_argument("-t", "--times", type=int, default=2,
                          help="how many times (default: %(default)s)")
    p_repeat.set_defaults(func=cmd_repeat)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()