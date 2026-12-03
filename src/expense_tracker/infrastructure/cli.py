import argparse
from dataclasses import replace

from expense_tracker.infrastructure.composition import Settings, build_controller


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="expense-tracker")
    parser.add_argument("--format", choices=["text", "json"], help="output format")
    sub = parser.add_subparsers(dest="command", required=True)

    budget = sub.add_parser("set-budget", help="define a monthly budget")
    budget.add_argument("category")
    budget.add_argument("amount")

    add = sub.add_parser("add-expense", help="register an expense")
    add.add_argument("amount")
    add.add_argument("category")
    add.add_argument("date", help="YYYY-MM-DD")
    add.add_argument("description")

    listing = sub.add_parser("list", help="list expenses of a month")
    listing.add_argument("month", help="YYYY-MM")
    listing.add_argument("--category")

    summary = sub.add_parser("summary", help="monthly summary")
    summary.add_argument("month", help="YYYY-MM")
    return parser


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    settings = Settings.from_env()
    if args.format:
        settings = replace(settings, output_format=args.format)
    controller = build_controller(settings)

    if args.command == "set-budget":
        print(controller.set_budget(args.category, args.amount))
    elif args.command == "add-expense":
        print(
            controller.add_expense(
                args.amount, args.category, args.date, args.description
            )
        )
    elif args.command == "list":
        print(controller.list_expenses(args.month, args.category))
    elif args.command == "summary":
        print(controller.summary(args.month))
