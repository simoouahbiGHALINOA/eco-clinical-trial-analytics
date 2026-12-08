"""Run a synthetic aggregate-count example."""

from . import TrialArm, summarize_arms


def main() -> None:
    for summary in summarize_arms([TrialArm("sample-arm", 100, 82, 4)]):
        print(
            f"{summary.name}: completion={summary.completion_rate:.1f}% "
            f"reported-events={summary.reported_event_rate:.1f}%"
        )


if __name__ == "__main__":
    main()
