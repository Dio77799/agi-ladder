# Governance

AGI Ladder is small today and built to grow. These rules exist from day one so that growth does not break quality.

## Roles

| Role | Who | Can |
|---|---|---|
| **Lead maintainer** | [@Dio77799](https://github.com/Dio77799) | everything below, plus final say on ties, releases and governance changes |
| **Maintainer** | [@joshuakaiser](https://github.com/joshuakaiser) | approve issues, review and merge pull requests, manage labels and Discussions |
| **Reviewer** | earned (see below) | review pull requests in their level; their approval counts as one of the two reviews |
| **Contributor** | anyone | open issues, propose content, send pull requests for approved issues |

## How work gets in

1. **Issue first.** Every change from outside the maintainer team starts as an issue using one of the templates.
2. **Approval.** A maintainer reviews the proposal within 7 days and adds the `approved` label, asks for changes, or
   closes it with a reason. No label, no pull request.
3. **Pull request.** It must say `Closes #<issue>`. If the issue is not approved, the approval check fails and a maintainer closes the pull request.
4. **Review.** CodeRabbit reviews first. Then one maintainer approval is needed; changes to `GOVERNANCE.md`,
   `LICENSE` or `.github/` need both maintainers.
5. **Merge.** Squash merge, with the contributor credited.

Maintainers can skip step 2 for typos, broken links and their own planned work.

## Decisions

- **Lazy consensus**: a proposal with no objection from a maintainer after 72 hours is accepted.
- **Disagreement**: maintainers talk it out in the issue. If there is still no agreement, the lead maintainer decides
  and writes down why.
- **Big changes** (a new level, a new top folder, a license or governance change): an issue labeled `rfc` open for
  at least 7 days.

## Becoming a reviewer or maintainer

- **Reviewer**: 5 merged pull requests with good quality in the same area, then a maintainer nominates you.
- **Maintainer**: 3 months as an active reviewer and the agreement of all current maintainers.
- Inactive for 6 months: the role moves to emeritus. You can come back by asking.

## Content standards

1. Every claim about a model, paper or company links to the **official source**.
2. No affiliate links, paid course promotion or referral codes.
3. Prompts and skills must be tested by the author, with an example of the result.
4. No content that helps attack people or systems.
5. We never ask for stars, follows or anything in exchange. People star what helps them.

## Changes to this document

Pull request with the `rfc` label, open 7 days, approved by both maintainers.
