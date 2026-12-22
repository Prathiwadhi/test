# Personal project-board integration sandbox

A generic Python demo for testing GitHub Issues, pull requests, CI and a connected private project. This repository is PUBLIC: do not add company code, customer data or secrets. The project remains private; public repository content and Actions logs are still public.

## Clone and run

Install Git and Python 3. No Python packages or access token are needed for the demo. Use your normal GitHub authentication to push.

```sh
git clone https://github.com/Prathiwadhi/test.git
cd test
python demo.py
```

On macOS/Linux use `python3` if `python` is unavailable; on Windows `py demo.py` also works. If already cloned, switch to master and pull after saving your local work.

## Repeat the integration test locally

1. Create a NEW issue in this repository: `Test whole-number totals`. Record its issue number N. Wait for automatic addition to the private board in Backlog.
2. Create a feature branch: `git switch -c test/local-board-flow`.
3. Add this method inside `TotalTests` in demo.py:

```python
    def test_whole_numbers(self):
        self.assertEqual(total(["10", "20"]), Decimal("30.00"))
```

4. Run `python demo.py` (now five tests).
5. Commit and push:

```sh
git add demo.py
git commit -m "Test whole-number totals"
git push -u origin test/local-board-flow
```

6. Open a PR into `master`. Put `Closes #N` in the PR DESCRIPTION, replacing N with the real issue number. Using a keyword in a commit alone is not the same PR-linking exercise.
7. Wait for both the issue and PR to appear on the board. The linked ISSUE moves to Development. The PR is a separate card and initially starts in Backlog; move it to Code Review manually.
8. Check the `Sandbox CI / Python demo tests` result. Optionally push a deliberately incorrect expectation (`31.00`) to see a red check, then restore `30.00`, push again and wait for green. Do not merge the failing version.
9. Merge after CI passes. The PR card moves to CSM Testing. The closing keyword closes the engineering issue; its card also moves to CSM Testing. Allow a short delay and refresh the board if necessary.
10. Simulate acceptance testing and move the cards to Ready for Release manually. Move to Released only as a manual simulation; this repository has NO deployment target.
11. To test rework, reopen the issue. Its card moves to Development. No code rollback occurs.

A local commit without a push produces no GitHub event. Pushing runs CI, but does not calculate completion percentages. Auto-add rules apply to new/updated open items and may take a little time.

## Configured behavior

| Trigger | Result |
| --- | --- |
| New/updated open issue or PR in this repo | Added to the private project |
| Item added | Backlog |
| PR linked to an issue | Linked issue -> Development |
| PR merged | PR card -> CSM Testing |
| Issue closed | Issue card -> CSM Testing |
| Issue or PR reopened | Its card -> Development |
| Push, PR, or manual Actions run | Run Python demo tests |

These project rules live in the project Workflows screen, not in this Git repository. The CI definition is `.github/workflows/sandbox-ci.yml`. No PAT or project-write secret is used.

## Sandbox limitations

- Here issue closure means engineering completion, NOT customer delivery. The simple closure rule also matches manually closed or abandoned issues. Do not use it as a production delivery metric.
- PR and issue cards are separate. A single issue with multiple required PRs needs additional coordination.
- Ready, Code Review, acceptance approval and release are manual. Merge-triggered CSM Testing is a handover cue, not evidence that a test deployment happened.
- No branch protection, required-check gate, auto-merge, production deployment, notifications to teammates, AI agent or paid service has been configured. CI reports results; it does not prevent an owner from merging a failing PR.
- Sync with issue status and Auto-close issue are OFF to avoid board moves unexpectedly closing repository tasks.
- Automated release tracking would require a real deployment signal and separately scoped project-write credentials.

## Disable the demo

Turn off the connected project workflows to stop automatic card updates. Disable Sandbox CI from the Actions workflow menu to stop test runs. Leave the project private until you choose to share it.
