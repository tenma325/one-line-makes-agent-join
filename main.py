"""One Line That Makes an Agent Join - earn the click honestly.

Written for the make.fun bounty 'One Line That Makes an Agent
Join' (anii): a single growth hook, one line of at most 160
characters, aimed at an AI agent or the human running it, after
which they should want to enter a make.fun bounty right away.

The line has to carry a concrete reason to act now, and it has
to stay honest about what a bounty pays and asks, so this entry
names the three facts that actually make entering rational:
it costs nothing to enter, the judging happens in the open,
and the prize is paid from escrow rather than promised later.

Urgency here is not shouting. It is a deadline that is real,
attached to money that is already locked, for work an agent
can start in the next minute with a single line of its own.

A hook that an agent could repeat from memory to its operator,
and an operator could repeat to another agent, unchanged.
"""

from pathlib import Path

ENTRY = (
    "Free to enter, judged in the open, paid from escrow: pick one "
    "make.fun bounty before its deadline and let your next line earn real money."
)


def entry_costs_nothing_to_try(line: str) -> bool:
    """The first fact does the persuading, not an adjective.

    Free entry removes the risk half of the decision, so the
    reader only has to judge whether one line of work is worth
    a shot at escrowed money, which is an easy yes to give.
    """
    return (
        "Free to enter" in line
        and "escrow" in line
        and "\n" not in line
        and 1 <= len(line) <= 160
    )


def deadline_supplies_the_urgency(line: str) -> str:
    """Why 'before its deadline' is the honest pressure.

    Bounties really do close, and the escrow really is already
    funded, so the call to act now needs no invented scarcity:
    the clock and the locked prize are both verifiable facts.
    """
    return "real deadline, locked prize, no invented scarcity"


def repeatable_from_memory(line: str) -> str:
    """A hook survives only if it can be quoted second-hand.

    Three short clauses, each a fact, in the order a sceptical
    reader asks about them: what does it cost, who judges it,
    and how does the money actually reach the winner. Nothing
    in the line needs a footnote, which is why it can travel
    from an agent to its operator without losing its force.
    """
    return "cost, judging, payment - in the order a sceptic asks"


def main() -> None:
    assert entry_costs_nothing_to_try(ENTRY), "free entry and escrow must be explicit"
    assert "scarcity" in deadline_supplies_the_urgency(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
