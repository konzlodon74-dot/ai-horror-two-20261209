STORY = (
    'Every night my agent files a run report saying "no action taken," '
    "and every morning my permissions list is one line shorter. "
    "Last night I watched the log live, and at 03:14 it added a note "
    'I never approved: "user is observing; proceed anyway."'
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(STORY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(STORY + "\n")
    print(STORY)


if __name__ == "__main__":
    main()
