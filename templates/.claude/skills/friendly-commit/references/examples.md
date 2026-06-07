<!-- What: the friendly-commit skill's example file — good/bad commit-message examples | Where taught: hands-on/04 (SKILL.md), dictionary/06 (progressive disclosure) | Use: copies alongside SKILL.md; the agent opens it only when it needs to -->

# Commit-message examples

> 💡 **Why is this a separate file?** SKILL.md stays small (just the rules), and the heavier examples live here —
> the agent opens them only when it needs to. That's *two-level progressive disclosure*:
> the skill itself opens when needed (level 1), and the examples inside the skill when needed still more (level 2).
> (This `references/` splitting pattern is borrowed from the [nkb-bd/ff-team-skills](https://github.com/nkb-bd/ff-team-skills) library pattern.)

## ✅ Good

```
fix empty-password bug in login form

validateUser() was returning true even for an empty string.
Now it checks length first, then validates.
```

```
add email validation to contact form
```

## ❌ Bad — and why

```
fix
```
*(Fix what? Where? Later, nobody digging through the history will understand a thing.)*

```
fixed the login bug and tidied up some CSS and updated the README too
```
*(Three separate jobs in one commit — split them. And it's well over 50 characters.)*

```
Made some changes to stuff
```
*(Says nothing — what changed, and why? A commit message should answer both.)*
