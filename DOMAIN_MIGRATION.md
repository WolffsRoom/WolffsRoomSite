# Wolff's Room — custom domain activation

Target: https://wolffsroom.store/ (Cloudflare DNS + GitHub Pages).

The old https://wolffsroom.github.io/WolffsRoomSite/ address should redirect automatically once GitHub Pages is associated with the custom domain.

## Prerequisites

1. Confirm wolffsroom.store is an active Cloudflare-managed DNS zone.
2. Add the following records in Cloudflare DNS, initially DNS only:

| Type | Name | Target |
| --- | --- | --- |
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | wolffsroom.github.io |

Remove conflicting parked-domain A/AAAA or CNAME records for these hosts; do not touch unrelated DNS entries, including mail.

3. Check wolffsroom.store resolves publicly to GitHub Pages.
4. In WolffsRoom/WolffsRoomSite Settings -> Pages -> Custom domain, enter wolffsroom.store. GitHub Actions is used for deployment: a CNAME file in the built site does not configure the custom domain.
5. Enable Enforce HTTPS when the certificate becomes active.
6. Deploy this branch's URL changes to main and confirm Pages succeeds.
7. Re-deploy poll-backend/worker.mjs using existing Wrangler setup after the domain and /polls.json work.
8. Verify home, post sharing, assets, store-v105.json, polls.json, download deep link, poll Worker, and existing VPK catalog sync.

Do not set GitHub Pages custom domain before DNS is ready. GitHub may redirect default URLs immediately, disrupting the existing live site and Vita catalog fetches.

Already-shipped Vita Store builds must keep working via the historic GitHub Pages URL.

## Visitor statistics

Redeploy the existing visitors-backend Worker after changing site origins. Allow only the canonical domain, www alias and historic GitHub Pages origin. Preserve the Worker name, VISITORS binding, class and the Durable Object ID named site to keep historical counts. Browser identifiers in localStorage/sessionStorage are origin-scoped; returning visitors can be counted again after migration.
