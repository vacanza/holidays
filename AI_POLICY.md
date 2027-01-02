# AI Policy

This project welcomes the thoughtful use of AI tools, including coding assistants, chat models, and
autonomous agents. This policy covers code, tests, translations, documentation, issues, pull
requests, and review comments.

In short: you are the author of everything you submit, whichever tool produced it.

## Check holiday data against real sources

AI tools often produce holiday dates, names, and laws that look right but are wrong, and cite
sources that do not exist or do not say what is claimed.

- Take holiday data from official or otherwise reliable sources, never from an AI answer alone.
- Open every reference you add and confirm that it supports the dates, names, and years in your
  change.
- Check AI-assisted translations of holiday names against real usage. If you cannot verify a
  translation, say so in the pull request.

## Understand every change

Read and understand every line of your pull request before you request a review. A maintainer may ask
why a change is needed, how it works, or what alternatives you considered. "The AI suggested it" is
not an explanation.

AI tools often make changes nobody asked for, such as refactoring nearby code, reformatting, or
updating dependencies. Review the full diff and remove anything unrelated or that you cannot
explain.

## Write in your own voice

When maintainers read an issue, a pull request description, or a comment, they want to hear from
you. Clear and simple beats polished, and imperfect grammar or spelling is fine.

- You may use AI to help with wording or to translate your own text into English, but the result must
  say what you mean and describe what you actually did.
- Do not paste AI-generated summaries or quote an AI tool in place of your own reasoning.
- Do not post generated replies to review comments, and do not apply reviewer or bot suggestions you
  have not evaluated.

## Credit people, not tools

Only a person can be accountable for a contribution, so only people are credited as its authors. Use
`Co-authored-by` for those who worked on the change with you, and leave out AI attribution such as
AI co-author trailers or "Generated with" lines in commits and pull requests.

## How maintainers use AI

Expect maintainers to use AI-based tools too, to help handle the incoming flow of contributions. If
you notice room for improvement there (code review, localization, or anything else), don't hesitate
to share your feedback in the relevant pull request or in a new
[issue](https://github.com/vacanza/holidays/issues).

### AI code review

Pull requests on GitHub are reviewed by AI-based tools, currently
[CodeRabbit](https://www.coderabbit.ai/) and [cubic](https://www.cubic.dev/). Address every review
comment they leave, but addressing a comment does not mean implementing the suggestion. As the pull
request author, use your own judgment: apply the suggestions that improve your change, and reply
with a short reason when you decide not to apply one. If you are unsure, ask the maintainers.

## Enforcement

Maintainers may ask you to explain your changes, or close an issue or a pull request that does not
follow this policy. After repeated violations, you may not be assigned new issues.
