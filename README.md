# Puppy Brief

An agent skill that answers puppy questions with a dog-specific cause and a measured protocol, in place of "that's normal, be patient".

The skill structure follows [petergyang/fuck-cancer](https://github.com/petergyang/fuck-cancer): one skill, checked sources, one living record.

## What it does

1. Reads the dog's own record first, and computes today's age.
2. Sorts the dog by expected adult weight: small under 10 kg, large 20 kg and up.
3. For behavior, names the likely function, then gives numbered steps with a visible success rule, one number to track, an expected course, a failure date and the next branch.
4. Tags each number as `study` or `starting value`, and says when no direct study exists.

## Install

```sh
ln -s "$PWD/skills/puppy" ~/.claude/skills/puppy
```

Create `~/.puppy-brief/profile.md` listing the paths of your dog's record files. Your dog's data stays out of this folder.

## Use

```text
/puppy My 3-month-old demand barks. What do I do?
/puppy She weighed 1.4 kg today, and the night crying has dropped to 10 minutes.
```

## Inside

- `skills/puppy/SKILL.md`: answer rules and workflow.
- `skills/puppy/references/`: `training.md`, `small-dogs.md`, `large-dogs.md`.
- `skills/puppy/scripts/search_pubmed.py`: dog-only PubMed search, with a small or large filter.
- `skills/puppy/scripts/check_citations.py`: confirms each cited paper exists with that author and year.
- `skills/puppy/eval.md`: pass or fail checks for an answer.
- `data/`: a registry of 1,551 checked dog documents and datasets from 103 countries and regions, and an index of 223,984 dog papers. See `data/README.md`. Every source is listed in `data/SOURCES.md`.
- `tools/`: the scripts that built and checked `data/`.

```sh
python3 -m unittest discover tests
python3 skills/puppy/scripts/check_citations.py
```

This skill does not diagnose or replace a vet.
