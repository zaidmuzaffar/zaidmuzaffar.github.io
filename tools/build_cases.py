"""Builds the case-study pages for the portfolio from one shared template."""
import os, re, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from partials import divider

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'projects')

from partials import head as _head, nav as _nav, footer as _footer, scripts as _scripts

def HEAD_FOR(title, desc):
    return (_head(title + ' — Case study · Zaid Muzaffar', desc, base='../', extra_css=['case']) +
            '\n<body data-base="../">\n<div class="toast" role="status" aria-live="polite"></div>\n' +
            _nav(base='../', links_html='<nav class="nav-links"><a href="../index.html#projects" style="display:inline-block">all projects</a></nav>', cta_href='../index.html#contact') +
            '\n<main>\n')

FOOT = '</main>\n' + _footer('../') + '\n' + _scripts('../') + '\n</body>\n</html>\n'

ARROW = '<div class="flow-arrow" aria-hidden="true"><svg viewBox="0 0 36 14"><path class="flow" d="M0 7 H30" stroke="currentColor" stroke-width="3" fill="none"/><path d="M26 2 L33 7 L26 12" stroke="currentColor" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg></div>'


def flow(nodes):
    parts = []
    for i, (b, s) in enumerate(nodes):
        if i:
            parts.append(ARROW)
        parts.append(f'<div class="flow-node"><b>{b}</b><span>{s}</span></div>')
    return '<div class="flow-diagram">' + ''.join(parts) + '</div>'


def features(items):
    return '<div class="feature-grid">' + ''.join(
        f'<div class="feature"><b>{b}</b><span>{s}</span></div>' for b, s in items) + '</div>'


def table(head, rows):
    h = ''.join(f'<th>{c}</th>' for c in head)
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<div class="table-box"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'


def page(p):
    sections = p['sections']
    toc = ''.join(f'<a href="#{sid}">{i+1:02d} {name.lower()}</a>' for i, (sid, name, _) in enumerate(sections))
    body = ''.join(
        f'<section id="{sid}" class="reveal"><h2><span class="num">{i+1:02d} / {name.lower()}</span>{name}</h2>{content}</section>'
        for i, (sid, name, content) in enumerate(sections))
    meta = ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in p['meta'])
    links = ''.join(p['links'])
    demo = p.get('demo', '')
    nxt = p['next']
    out = HEAD_FOR(html.escape(p['title']), html.escape(p['lead'])) + f'''
<section class="wrap case-hero">
  <a class="back" href="../index.html#projects">← all projects</a>
  <span class="label"><span class="dot"></span>{p['kicker']}</span>
  <h1 class="reveal">{p['h1']}</h1>
  <p class="lead reveal d1">{p['lead']}</p>
  <div class="meta reveal d2">{meta}</div>
  {demo}
  <div class="case-links reveal d3">{links}</div>
</section>
''' + divider('case study','plan ✓','ship ✓') + f'''
<div class="wrap case-body">
  <nav class="toc" aria-label="On this page">{toc}</nav>
  <div class="case-content">
    {body}
    <a class="next-case" href="{nxt[0]}"><span><small>next case study</small><b>{nxt[1]}</b></span><span aria-hidden="true" style="font-size:28px;color:var(--accent)">→</span></a>
  </div>
</div>
''' + FOOT
    with open(os.path.join(OUT, p['file']), 'w') as f:
        f.write(out)


def btn(href, text, main=False):
    return f'<a class="btn {"btn-primary" if main else "btn-ghost"}" href="{href}">{text}</a>'



# =====================================================================
# 0. SHOPOPS PLATFORM
# =====================================================================
REPO = 'https://github.com/zaidmuzaffar/shopops-platform'
SHOPOPS = dict(
    file='shopops-platform.html',
    title='ShopOps Platform',
    kicker='CASE STUDY 01 · CLOUD &amp; DEVOPS · DONE · 8/8',
    h1='ShopOps Platform<br><span style="color:var(--accent)">From laptop to production, the DevOps way</span>',
    lead='A small inventory service taken through the whole path a real team uses to ship and run software: containers, a CI pipeline with security scanning, infrastructure as code, Kubernetes, GitOps, monitoring, hardening and operations. Planned as company ticket PLAT-101 and built phase by phase on a zero-cost budget. All eight phases are done, including a game day in which I broke it on purpose. It then ran on AWS for a week, where I destroyed the server and had the shop and its data back in 13 minutes.',
    meta=[('ROLE', 'Sole engineer: app, containers, pipeline, infrastructure, operations'), ('TICKET', 'PLAT-101 · 8 phases'),
          ('DONE', 'Phase 0 → 8: app, Docker, CI, Terraform, Kubernetes, GitOps, monitoring, hardening, operations'),
          ('ON AWS', 'One week in December 2026, then removed with terraform destroy'), ('BUDGET', '$0 paid — free tools, free tiers and AWS credits')],
    links=[btn(REPO, 'Source code ↗', True), btn(REPO + '/blob/main/docs/architecture.md', 'Architecture ↗'),
           btn(REPO + '/blob/main/docs/game-days/2026-12-05.md', 'Game day report ↗'), btn(REPO + '/blob/main/docs/cloud-week.md', 'Cloud week ↗'), btn(REPO + '/actions', 'Pipeline runs ↗'),
           btn(REPO + '/tree/main/k8s/helm/shopops', 'Helm chart ↗'), btn(REPO + '/tree/main/infra', 'Terraform ↗')],
    next=('star-pump-house.html', 'Star Pump House — Shop Management System'),
    sections=[
        ('brief', 'The brief', '''
<p>I wrote the project the way a platform team receives work: a ticket with a goal, constraints and a definition of done.</p>
<div class="callout brass"><span class="mono">PLAT-101</span><p>Take the shop inventory service from "runs on my laptop" to a reproducible, tested, scanned and observable deployment. Every change goes through a pull request and a pipeline. Secrets never enter Git. <strong>Total cost: zero</strong> — local clusters and free tiers only, with a short, budget-capped cloud deploy at the end that is torn down with <code>terraform destroy</code>.</p></div>
<p>The application is deliberately small — a REST API for products with a web front end — so the attention goes to how it is built, shipped and run.</p>'''),
        ('architecture', 'Architecture', flow([
            ('Browser', 'https://localhost:8443'),
            ('Ingress · Traefik', 'TLS from cert-manager'),
            ('web · Nginx', '3 pods · static UI, proxies /api'),
            ('api · Node.js', '2–5 pods · scales on CPU'),
            ('PostgreSQL 16', 'Volume + daily backups'),
        ]) + '''
<p>The stack runs on a local Kubernetes cluster: k3d, with one server and one agent node inside Docker. Only the ingress is reachable from outside, and only over HTTPS (plain HTTP just redirects); the API and the database are internal services that find each other by name. Prometheus collects the API's metrics every 30 seconds and Grafana turns them into the dashboard shown in Phase 6.</p>
<h3>How a change reaches the cluster</h3>''' + flow([
            ('Pull request', 'Code, chart or config'),
            ('CI checks', 'Tests · build · Trivy · Terraform plan'),
            ('Merge', 'Only after the checks pass'),
            ('Argo CD', 'Syncs the Helm chart from main'),
            ('Cluster', 'Matches Git'),
        ]) + '''
<p>Nobody runs <code>kubectl apply</code> or <code>helm upgrade</code> by hand. In this local setup the images are built on my machine and loaded into the cluster; the production values point at the images the pipeline publishes to GHCR.</p>
<h3>How a problem reaches my phone</h3>''' + flow([
            ('Prometheus', 'Six ShopOps alert rules'),
            ('Alertmanager', 'Groups and routes them'),
            ('Slack #alerts', 'FIRING and RESOLVED'),
            ('Runbook', 'Each message links to its fix'),
        ]) + '''
<p>Alerts that fire together arrive as one Slack message after 30 seconds, and RESOLVED follows within 5 minutes of the fix. The game day timed this path: Slack within 4 minutes of every break. The <a href="https://github.com/zaidmuzaffar/shopops-platform/blob/main/docs/architecture.md">architecture document</a> has a diagram of every part, where secrets live and why each choice was made.</p>'''),
        ('phases', 'Roadmap', table(
            ['Phase', 'What it delivers', 'Status'],
            [['0 · Application', 'Node.js API with 12-factor config, liveness and readiness endpoints, graceful SIGTERM shutdown, JSON logs, automated tests', '✅ Done'],
             ['1 · Containers', 'Multi-stage Dockerfiles, non-root users, read-only filesystem, Compose stack with healthchecks and an isolated database', '✅ Done'],
             ['2 · CI pipeline', 'GitHub Actions: test → build → Trivy scan → push to GHCR, least-privilege permissions', '✅ Done'],
             ['3 · Infrastructure as code', 'Terraform on AWS: budget alerts, a two-zone VPC, tiered security groups, remote state with locking, GitHub OIDC with no stored keys', '✅ Done'],
             ['4 · Kubernetes', 'k3d cluster, Helm chart with dev and prod values, probes, resource limits, autoscaling, disruption budgets', '✅ Done'],
             ['5 · GitOps', 'Argo CD deploys the chart from Git with automatic sync, pruning and self-healing', '✅ Done'],
             ['6 · Observability', 'Prometheus metrics from the API, a Grafana dashboard and three alert rules', '✅ Done'],
             ['7 · Hardening', 'Daily backups with a restore test, Sealed Secrets, TLS with cert-manager, a k6 load test with pass/fail thresholds', '✅ Done'],
             ['8 · Operations', 'Alerts to Slack, a runbook, an incident postmortem, a game day, a cost report and an architecture document', '✅ Done']])),
        ('containers', 'Phase 1 — Containers', features([
            ('Multi-stage build', 'Separate stages install dependencies, run the tests and build a small runtime image that holds only what the app needs.'),
            ('Layer caching', 'Dependency files are copied before the source, so <code>npm ci</code> only re-runs when dependencies change.'),
            ('Non-root', 'The API runs as the <code>node</code> user and the web server as an unprivileged Nginx user — checked with <code>whoami</code>.'),
            ('Locked-down runtime', 'Read-only filesystem, <code>no-new-privileges</code>, a tmpfs for <code>/tmp</code> and an init process for clean signal handling.'),
            ('Healthchecks', 'The API waits for Postgres to be <em>healthy</em>, not just started, and the web waits for the API.'),
            ('Secrets out of Git', 'The database password lives in a git-ignored <code>.env</code>; Compose refuses to start without it.'),
        ])),
        ('pipeline', 'Phase 2 — CI pipeline', flow([
            ('Pull request', 'Every change'),
            ('Test', 'npm ci · node --test'),
            ('Build', 'api + web in parallel, cached'),
            ('Trivy scan', 'Fail on fixable HIGH / CRITICAL'),
            ('GHCR', 'Push on main only'),
        ]) + '''
<ul><li><strong>Least privilege:</strong> the workflow can only read the repository; the build job alone gets permission to write packages.</li>
<li><strong>No pushes from pull requests:</strong> images are published only from <code>main</code>, so untrusted code can never reach the registry.</li>
<li><strong>Pinned scanner:</strong> Trivy is pinned to versions known to be safe after the March 2026 supply-chain attack on its GitHub Action, when release tags were overwritten with credential-stealing code.</li></ul>'''),
        ('terraform', 'Phase 3 — Infrastructure as code', '''
<p>The AWS side is written in Terraform and reviewed as a plan before anything is applied. This phase builds only what costs nothing to keep: no servers, no NAT gateway, no load balancer, no managed Kubernetes. Those wait for one short, budget-capped week at the end.</p>''' + features([
            ('Budget alerts', 'Email at $1 and $5 of real spend, and when the forecast passes the monthly limit. They count spend <em>before</em> credits: with credits applied the bill reads $0 and the alerts would never fire.'),
            ('Network without a NAT gateway', 'A VPC across two availability zones with public and private subnets. The private subnets have no route to the internet, so no NAT gateway is needed; one would cost over $30 a month even when idle.'),
            ('Tiered security groups', 'Internet → web on 80/443, web → API on 3000, API → database on 5432, and nothing else. Each rule points at the security group in front of it, not at IP ranges.'),
            ('Remote state with locking', "State lives in an S3 bucket that is versioned, encrypted, closed to the public and protected by <code>prevent_destroy</code>. S3's native lock file stops two runs from changing it at once."),
            ('No stored AWS keys', "GitHub Actions gets short-lived credentials through OIDC. The role trusts only this repository's <code>main</code> branch and its pull requests, can read the account, and can write only the state bucket."),
            ('Plan on every pull request', 'The pipeline runs <code>terraform fmt</code>, <code>validate</code> and <code>plan</code>, so an infrastructure change is reviewed like code. Locally I only apply saved plans.'),
        ])),
        ('kubernetes', 'Phase 4 — Kubernetes', '''
<p>The three services moved from Compose to a local Kubernetes cluster: first as plain manifests with Kustomize, then as a Helm chart. I tested the basics by hand: deleted pods and watched Kubernetes replace them, and ran a load test to watch the autoscaler react.</p>''' + features([
            ('Local cluster, zero cost', 'k3d runs a real k3s cluster in Docker. Images are loaded with <code>k3d image import</code>, so no registry is needed.'),
            ('Health probes', 'Liveness restarts an API pod that hangs; readiness keeps a pod out of traffic until it can serve. Both use the endpoints built in Phase 0.'),
            ('Limits and locked-down pods', 'Every container declares the CPU and memory it needs and may use. API and web run as non-root with every Linux capability dropped; the API also has a read-only filesystem.'),
            ('Database with a volume', 'PostgreSQL runs as a StatefulSet on a persistent volume, with its password in a Secret created outside Git. The existing products were moved over with <code>pg_dump</code>.'),
            ('Autoscaling', 'The API runs 2 to 5 pods, targeting 60% CPU. Under the load test it scaled to 5, then back to 2 when the load stopped. Disruption budgets keep at least one API and one web pod up during maintenance.'),
            ('Helm chart', 'One chart, two values files. Development uses local images and small limits; production uses the GHCR images, 3–10 API pods and a 10 GB volume. Upgrades and rollbacks are one command each.'),
        ])),
        ('gitops', 'Phase 5 — GitOps', '''
<p>Argo CD runs inside the cluster and watches the Helm chart on the <code>main</code> branch. From this phase on, Git is the single source of truth: the cluster changes only when a pull request is merged.</p>
<ul><li><strong>Automatic sync:</strong> a merged change reaches the cluster within about three minutes, the interval at which Argo CD checks Git.</li>
<li><strong>Prune:</strong> a resource deleted from Git is deleted from the cluster too, so nothing is left running by accident.</li>
<li><strong>Self-heal:</strong> a change made directly with <code>kubectl</code> is reverted to what Git says.</li>
<li><strong>First change through GitOps:</strong> scaling the web tier to three pods was a one-line pull request; after the merge Argo CD rolled it out without a single manual command.</li>
<li><strong>Rollback:</strong> reverting the commit is the rollback, through the same reviewed path as any other change.</li></ul>'''),
        ('monitoring', 'Phase 6 — Monitoring', '''
<p>The API now reports its own health in numbers. I wrote the <code>/metrics</code> endpoint by hand in the Prometheus text format, in under a hundred lines and with no new dependency. The monitoring stack (Prometheus and Grafana, from the kube-prometheus-stack chart) collects it every 30 seconds.</p>''' + features([
            ('RED metrics', 'Rate, errors and duration: requests counted by method, route and status, plus a latency histogram. Memory, CPU and the running version of every pod come with them.'),
            ('Few, fixed labels', 'Product IDs are grouped under <code>/api/products/:id</code> and health checks are not counted, so the number of time series stays the same however many products exist.'),
            ('Monitoring as code', 'The scrape target, the alert rules and the dashboard ship inside the Helm chart, so Argo CD deploys them with the app. Nothing is set up by clicking in a UI.'),
            ('Three alerts', 'API unreachable for 2 minutes · more than 5% of requests failing for 5 minutes · p95 latency above 500 ms for 10 minutes.'),
            ('Tested', 'Five new tests check the output format, the counting and the route grouping. With the earlier ones that makes eleven, and they now also run inside the image build.'),
            ('Light enough for a laptop', 'Prometheus keeps two days of data and Alertmanager stayed off until Phase 8 gave it a channel, so the whole stack runs next to the app.'),
        ]) + '''
<figure class="shot"><img src="../assets/shopops/grafana-dashboard.jpg" alt="Grafana dashboard for the ShopOps API with request rate, error rate, p95 latency, running version, requests by route and status code, latency percentiles and the number of API pods" loading="lazy"><figcaption>Grafana: the API dashboard during a test. 0% errors, p95 under 5 ms, and the autoscaler adding a third pod during a burst at 14:03.</figcaption></figure>
<figure class="shot"><img src="../assets/shopops/alert-rules.jpg" alt="Grafana alert list showing the four ShopOps alert rules, all in the Normal state" loading="lazy"><figcaption>The alert rules, loaded from the Helm chart, all Normal: the three from this phase and the backup alert added in Phase 7.</figcaption></figure>
<h3>What the dashboard taught me</h3>
<p>During that burst the requests graph peaked below 3 per second, yet the autoscaler still added a pod. A two-minute <code>rate()</code> spreads a short burst across the whole window, while the autoscaler checks CPU every 15 seconds. Latency told the same story: at 14:10 the median stayed near 2.5 ms while p99 jumped to 21 ms. Averages hide exactly the moments you need to see.</p>'''),
        ('hardening', 'Phase 7 — Hardening', '''
<p>Phase 7 closed the gaps a real service cannot live with: data that could be lost for good, a password typed in by hand, traffic in plain text, and no proof of how the system behaves under load.</p>''' + features([
            ('Backups that are proven', 'A CronJob runs <code>pg_dump</code> every day and keeps the newest 7 dumps on their own volume, which Helm and Argo CD are told never to delete. A second, suspended job restores the newest dump into a scratch database and compares row counts. The first run printed <em>RESTORE TEST PASSED</em>.'),
            ('Password in Git, encrypted', "With Sealed Secrets the database password lives in Git as ciphertext that only the controller inside the cluster can open, so the whole cluster can be rebuilt from Git. The controller's private key is backed up outside it."),
            ('HTTPS with cert-manager', "cert-manager runs a small local CA and issues and renews the site certificate; plain HTTP only redirects. In the cloud a Let's Encrypt issuer takes the local CA's place and nothing else changes. Checked with <code>curl --cacert</code>, not <code>-k</code>."),
            ('An alert for silent backups', 'A fourth alert fires when no backup has succeeded for 26 hours: a backup job that quietly stopped is otherwise only noticed on the day it is needed.'),
            ('Load test with a pass/fail line', 'k6 plays shoppers browsing and staff changing stock at the same time, up to 55 virtual users. It fails if more than 1% of requests fail or p95 goes above 500 ms, the same line as the latency alert.'),
            ('A base image that gets patched fast', 'The web image moved to the official nginx image, made non-root with the same few changes nginx-unprivileged makes, after five days of waiting for a patched base image (see below).'),
        ]) + '''
<p><b>Result:</b> the final run sent 7,460 requests in 2.5 minutes, about 50 per second, and not one failed. p95 was 8.16 ms in k6 but 4.78 ms in Grafana: k6 times each request from my Mac, through Docker, the k3d load balancer, Traefik and nginx, while the API's histogram only sees the time spent inside the app. Two API pods were enough. CPU peaked at about 0.022 cores per pod, below the 0.03 the autoscaler aims for, so it kept two; in the first run it had briefly added a third.</p>
<figure class="shot"><img src="../assets/shopops/k6-summary.jpg" alt="k6 summary: all three thresholds passed, 7,460 requests at about 50 per second, 0 failed, p95 8.16 ms" loading="lazy"><figcaption>k6 after 2.5 minutes of shoppers and staff at the same time: 7,460 requests, none failed, p95 8.16 ms.</figcaption></figure>
<figure class="shot"><img src="../assets/shopops/grafana-load-test.jpg" alt="Grafana dashboard during the load test: traffic climbing on the right, 0% errors, p95 4.78 ms and two API pods throughout" loading="lazy"><figcaption>The same run in Grafana: the climb on the right, 0% errors, p95 under 5 ms and two pods the whole time.</figcaption></figure>'''),
        ('operations', 'Phase 8 — Operations', '''
<p>The first seven phases built the platform. Phase 8 is about running it: an alert has to reach a person, that person needs written steps, an incident gets a postmortem, and none of it counts until it has been tested by breaking things on purpose.</p>''' + features([
            ('Alerts on my phone', 'Alertmanager posts the ShopOps alerts and any failed job to a Slack channel: red when they fire, green when they are resolved. The webhook URL is a Sealed Secret, so it sits in Git only as ciphertext. Telegram was the first plan, but it is blocked in Pakistan.'),
            ('A runbook for every alert', 'One section per alert: what it means, what to check first and how to fix it. It also covers the jobs done by hand: running a backup, testing a restore, restoring the live database and silencing alerts during planned work.'),
            ('A blameless postmortem', 'When the daily backup did not start on 25 November, I wrote it up the way a company would: timeline, investigation, root cause and action items (see below).'),
            ('A game day', 'Five experiments in one morning: a pod killed under load, the API stopped, the database stopped twice (before and after the fixes) and deleted data restored. 17 findings; 16 are closed.'),
            ('A cost report', 'Every account checked: AWS used $5.30 of free credits since September and nothing was paid. Most of it went to disks from an earlier course, in a region ShopOps never used. They are deleted now.'),
            ('An architecture document', 'One page with a diagram of every part, how a change and a request travel, where the secrets live, the design decisions and what changed in the cloud week.'),
        ]) + '''
<figure class="shot"><img src="../assets/shopops/slack-backup-late.jpg" alt="Slack #alerts channel: the ShopOps Alerts app posts FIRING: ShopOpsBackupLate (warning) with a red bar, then RESOLVED: ShopOpsBackupLate with a green bar" loading="lazy"><figcaption>Slack on 7 December: the laptop had slept through the backup's slot, so <code>ShopOpsBackupLate</code> fired. Starting the missed run by hand resolved it.</figcaption></figure>
<h3>Game day: one alert was hiding another</h3>
<p>Stopping the database showed the most important problem of the whole project. The API crashed into CrashLoopBackOff, and the only alert that fired, fired <em>because</em> of the crash. Fixing the crash alone would have made every database outage silent. The runbook made it worse: it sent me to <code>git revert</code>, the wrong fix for a database that is down. So the fix had three parts: the API now survives a lost connection and keeps retrying, a new <code>ShopOpsDatabaseDown</code> alert watches the database itself, and the API alert now asks whether any pod is ready to serve, not only whether Prometheus can reach one. All of it was written, deployed and tested again the same day.</p>''' + table(
            ['Database stopped', 'Before the fixes', 'After the fixes'],
            [['API restarts', '6 per pod', '0'],
             ['The API during the outage', 'CrashLoopBackOff', 'Running, not ready'],
             ['Slack', 'One alert, only because of the crash', 'Two alerts: the API and the database'],
             ['Runbook', 'Sent me to <code>git revert</code>', 'The first row of the right section is the fix'],
             ['API ready after the database', '5 s and 90 s', '1 s and 2 s'],
             ['Shop unavailable for', '6 min 28 s', '4 min 9 s']]) + '''
<p>The other experiments went as planned or close to it. Deleting an API pod while k6 sent about 20 requests per second failed 0 of 1,780 requests. With the API scaled to zero, Slack rang after about 4 minutes and RESOLVED came 5 minutes after the fix, but the runbook had no row for "no pods at all"; it has one now. After I deleted every product, the runbook's restore brought the data back in 2½ minutes. It also found a trap: the example dump name in the command was a real file, so running it unchanged restored an older dump without a warning. The example is now <code>CHANGE-ME.dump</code>, which makes the restore stop.</p>
<h3>What it costs</h3>
<p>Nothing has been paid. GitHub, Slack and the laptop cluster are free, and before the cloud week AWS had charged $5.30 since September, all of it covered by the Free plan's credits. Almost all of that was storage nobody used: three stopped EC2 instances from an earlier course still held 24 GB of disks in a region ShopOps never used. Cost Explorer grouped by usage type showed the line, a scan of every region found the instances, and they were deleted with their disks. For comparison, the same platform on managed AWS services (EKS, two nodes, RDS, a load balancer, a NAT gateway and public IPs) would cost a company about $285 a month. The cloud week, on a single EC2 instance, used about $17.50 of credits.</p>'''),
        ('cloud-week', 'The cloud week — ShopOps on AWS', '''
<p>From 15 to 22 December 2026 the same platform ran on AWS: k3s on one EC2 instance, created by Terraform, set up by its own first-boot script and deployed by Argo CD from Git. It had a public address with a Let's Encrypt certificate, alerts in Slack and database backups copied to S3 every hour. There was no SSH: a shell came only through AWS Session Manager. The point was not to keep a shop online but to get numbers I can stand behind.</p>''' +
         table(['Measured', 'Result'], [
             ['Setup, from <code>terraform apply</code> to HTTPS', '47 min, most of it one-time work by hand; the first boot took 3 min 28 s'],
             ['Recovery after losing the server', '12 min 55 s, data included'],
             ['Load test, Pakistan to Virginia', '5,375 requests, 0 failed, p95 255 ms (about 218 ms of it is the distance)'],
             ['Uptime checks', '29 of 29 passed, but far fewer ran than planned (see below)'],
             ['Cost', 'About $17.50 of free credits, calculated from the hours used'],
             ['Left over after <code>terraform destroy</code>', 'Nothing: all 11 resources removed, checked in every region']]) + '''
<h3>Losing the server on purpose</h3>
<p>On day 5 I had Terraform destroy the instance and build a new one. After I typed <code>yes</code>, nothing needed me until the shop answered over HTTPS again, 6 min 23 s after the start: the DNS name followed the new IP, a new certificate was issued, and the secrets in Git opened because the Sealed Secrets key was saved outside the server. Restoring the database from S3 took the other 6½ minutes. A product I had added after that day's backup was gone, which is the honest limit of a daily backup: up to a day of changes.</p>
<h3>What did not go to plan</h3>
<ul><li><strong>The uptime check hardly ran.</strong> A GitHub Actions schedule should have checked every 15 minutes, about 670 times. GitHub ran it 29 times. All passed, but no check noticed the 6-minute outage I caused myself, so I do not call it 100% uptime. A scheduled workflow is not a monitor.</li>
<li><strong>The runbook had a gap.</strong> On a new k3s server the backup volume does not exist until a pod mounts it, so there was nowhere to copy the backups to. I found this while preparing the drill; the runbook now covers it.</li></ul>'''),
        ('incidents', 'What went wrong, and how I fixed it', '''
<h3>The scanner blocked my first pull request</h3>
<p>Both image builds failed on the first pipeline run: Trivy found <strong>high-severity vulnerabilities in zlib</strong> inside the base images, with fixed versions already available. I upgraded OS packages during the build, moved Nginx to the maintained stable image and removed <code>npm</code> and <code>corepack</code> from the API runtime image, which the running app never uses. The next run passed. The problem was caught before merge, not in production.</p>
<h3>A pull request blocked by an image it never touched</h3>
<p>The backups pull request changed only the Helm chart, yet the web image scan failed: Trivy found three critical and three high vulnerabilities in nginx 1.30.6, fixed in nginx 1.30.7 the day before. The base image, nginxinc/nginx-unprivileged, is rebuilt only once a week, so no fixed image existed yet. None of the six affected a feature our config uses (HTTP/2, HTTP/3, TLS, the resolver, the mail proxy), but instead of telling the scanner to look away I waited. Five days later the image was still old, while the official nginx image already shipped 1.30.8. So the web image moved to the official image, made non-root with the same changes the unprivileged image applies, tested with a read-only filesystem and no Linux capabilities, and shipped in its own small pull request. The blocked one was then updated with <code>gh pr update-branch</code> and merged.</p>
<h3>The pipeline was locked out of AWS</h3>
<p>Once the OIDC role existed, the Terraform job failed with <code>AccessDenied</code>. The trust policy looked right, so instead of guessing I opened CloudTrail and read what AWS had actually received. GitHub identified the repository by its <strong>immutable owner and repository IDs</strong> (<code>repo:owner@id/name@id</code>), not the plain name my policy expected. After I matched that format the job passed. A bonus: a deleted and recreated repository with the same name cannot use the role.</p>
<h3>Tests that never ran</h3>
<p>Since Phase 1 the Dockerfile had a test stage, and I believed a failing test would stop the image build. In Phase 6 I found it never ran: BuildKit only builds the stages the final image depends on, and nothing depended on the test stage, so it was silently skipped. Now the runtime stage copies one file from the test stage, which forces the tests to run. The first real run failed straight away on a test that needs the web folder, which is not part of the API image; that test is skipped inside the build and still runs in CI.</p>
<h3>A database restart hidden in the chart</h3>
<p>While bumping the chart version I noticed that every pod template carried the chart's version labels. A new label means a new pod template, and a new template means new pods, so every release would have restarted PostgreSQL for no reason. The database and web pods now carry only stable labels.</p>
<h3>My load generator ran out of ports</h3>
<p>To test the autoscaler I fired requests in a tight loop from a busybox pod. After a while every request failed with <em>Cannot assign requested address</em>: a closed connection keeps its local port reserved for a while, and the loop used them up faster than they came back. A short pause between requests fixed it, and in Phase 7 k6, which reuses connections, replaced the loop.</p>
<h3>The load test tripped over itself</h3>
<p>The first full k6 run passed its thresholds but reported 17 failed checks out of 7,460 requests, all of them 404s. Shoppers had opened products that the staff scenario had created and deleted a moment earlier. A 404 is the right answer for a product that no longer exists, so the shop was fine; the test was not. Shoppers now skip the test's own products, and the next run had no failures.</p>
<h3>The backup that waited for the laptop</h3>
<p>On 25 November the daily backup did not start, and nothing logged an error. The <code>ShopOpsBackupMissing</code> alert went to Pending 26 hours after the last good backup, and I saw it only because Grafana happened to be open. The CronJob controller was healthy but still waiting for its own timer: the cluster runs on my laptop, and that timer counts only the time the laptop is awake. A small change to the CronJob made the controller look again, and the backup ran. Four of the postmortem's five action items are done: the backup waits for the database before it starts, alerts reach Slack, the runbook explains how to tell a late backup from a failed one, and a new <code>ShopOpsBackupLate</code> alert fires an hour after a missed start instead of after 26 hours.</p>
<figure class="shot"><img src="../assets/shopops/backup-alert-pending.jpg" alt="Grafana alert list: three ShopOps API alerts Normal and ShopOpsBackupMissing Pending" loading="lazy"><figcaption>The only sign that the backup had not run: <code>ShopOpsBackupMissing</code> in Pending.</figcaption></figure>
<h3>A page at 05:07 for an API that was fine</h3>
<p>On the morning of the game day, Slack received <code>FIRING: ShopOpsApiUnavailable</code> at 05:07 while the laptop was asleep. Prometheus keeps two days of data, so I replayed the night: the cluster had run only in short bursts whenever the Mac woke for a moment, and every time the API was up. The rule was the problem. Right after a freeze the newest samples are hours old, older than the 5 minutes Prometheus looks back, so <code>absent(up == 1)</code> was true until the first fresh scrape. The rule's fallback is now <code>sum(up{job="api"}) == 0</code>, which is false when the data is old.</p>
<h3>Argo CD said Degraded, but nothing was broken</h3>
<p>After the game day, Argo CD kept flipping the app to Degraded for about 15 seconds at a time, while every pod was running. My first query for the broken resource came back empty: Argo CD 3 no longer stores each resource's health in the Application, so the question itself was wrong. Argo CD's events named the autoscaler, the autoscaler's events said <code>Unauthorized</code>, and the k3s log said <code>service account token has expired</code> at the same seconds. The controllers renew their one-hour tokens by a clock that stops while the Mac sleeps, so after a long sleep the first request is refused and the next one, 15 seconds later, works. Cloud nodes do not sleep, so the cluster needed no change, only a note in the runbook. The same search showed that every chart release still restarted the API: Phase 7 had removed the version labels from the database and web pods, but missed the API. Since chart 0.8.2 a new chart version restarts nothing.</p>'''),
        ('decisions', 'Key decisions', table(
            ['Decision', 'Why'],
            [['Plain <code>node:http</code>, one dependency (<code>pg</code>)', 'A small dependency tree is less to patch and less for a scanner to flag.'],
             ['Metrics written by hand, not with a client library', 'The Prometheus text format is simple. Writing it kept the dependency count at one and taught me what each number means.'],
             ['Readiness separate from liveness', '"The process is up" and "it can serve traffic" are different questions, and Kubernetes acts on each one differently.'],
             ['Only the ingress is exposed', 'The API and the database are internal services; the database is never reachable from outside.'],
             ['Fail the pipeline only on fixable vulnerabilities', 'Blocks real, actionable risk without failing on issues nobody can fix yet.'],
             ['GitHub OIDC instead of stored AWS keys', 'Short-lived credentials; nothing long-lived to leak from the repository.'],
             ['No NAT gateway', "The private subnets don't need the internet yet, and a NAT gateway is billed for every hour it exists."],
             ['Local Kubernetes (k3d) instead of EKS', 'Same skills, zero cost; the cloud was used for one week at the end, behind budget alerts.'],
             ['The cluster changes only through Git (Argo CD)', 'Every change is reviewed, recorded in history and reversible with a revert.'],
             ['Dashboards and alerts inside the Helm chart', 'They are versioned and reviewed like code, and deployed together with the app they watch.'],
             ['Official nginx image, made non-root by us', 'nginx-unprivileged is rebuilt once a week; the official image gets each nginx release within about a day.'],
             ['Sealed Secrets for the database password', 'Git stays the single source of truth with no plain-text secret in it, and no paid secret store is needed.'],
             ['cert-manager with a local CA', "Certificates are issued and renewed automatically, with the same Ingress setup Let's Encrypt used in the cloud week."],
             ['Load-test thresholds equal to the alert', 'p95 under 500 ms means the same thing in the k6 test and in production monitoring.'],
             ['Alerts to Slack, each linking to its runbook section', 'Whoever gets the alert sees what broke and where the fix is written, on the phone.'],
             ['A database alert separate from the API alert', 'Each cause needs its own signal; the game day showed one alert hiding another.'],
             ['Alert rules that are false when data is missing', 'On a laptop, missing data usually means sleep, not an outage.'],
             ['Blameless postmortems', 'They look at how the system allowed a failure, which is the part that can be fixed.']])),
        ('learned', 'What I learned', '''
<ul><li>"Started" is not "ready" — healthchecks and readiness are what make a system start reliably.</li>
<li>A container image is only as secure as its base layers; scanning has to run on every change.</li>
<li>Check that the safety net works: a test stage that silently never runs is worse than none.</li>
<li>When access is denied, read the audit log before changing policies. CloudTrail showed exactly what AWS received.</li>
<li>Averages hide the moments that matter; look at short windows and at p95 and p99, not only the median.</li>
<li>In Kubernetes, labels on a pod template are part of the release: change them and the pods restart.</li>
<li>A backup only counts once it has been restored, so the restore test is part of the backup.</li>
<li>Base images have their own update rhythm. With a strict scanner, a slow one turns into blocked pull requests.</li>
<li>When a check fails, look at the test as well as the system: the first load test's failures were the test tripping over itself.</li>
<li>An alert and a runbook that have never been used are guesses. A game day turns them into measurements.</li>
<li>Argo CD answers "does the cluster match Git?", not "can people shop?". Only the alerts answer the second question.</li>
<li>On a laptop, sleep stops clocks: schedules, token renewals and alert timers count only the time it is awake.</li>
<li>The bill is a metric too. Grouping it by usage type and scanning every region found waste where I was not looking.</li>
<li>A server you can rebuild from Git in minutes is worth more than one you keep repairing, but only if its keys and data live somewhere else.</li>
<li>"Free" is a design constraint, not an excuse. It shaped the network, the cluster and the order of the work.</li></ul>'''),
        ('docs', 'Documentation', '''
<h3>Operations documents</h3>
<ul><li><a href="https://github.com/zaidmuzaffar/shopops-platform/blob/main/docs/architecture.md">Architecture</a>: a diagram of every part, how changes and requests travel, and the design decisions.</li>
<li><a href="https://github.com/zaidmuzaffar/shopops-platform/blob/main/docs/runbook.md">Runbook</a>: what to do when each alert fires, and how to back up and restore by hand.</li>
<li><a href="https://github.com/zaidmuzaffar/shopops-platform/blob/main/docs/postmortems/2026-11-25-missed-backup.md">Postmortem</a>: the backup that did not start on 25 November.</li>
<li><a href="https://github.com/zaidmuzaffar/shopops-platform/blob/main/docs/game-days/2026-12-05.md">Game day report</a>: five experiments, timed to the second, and the 17 findings.</li>
<li><a href="https://github.com/zaidmuzaffar/shopops-platform/blob/main/docs/cost-report.md">Cost report</a>: what ShopOps costs, where the first $5.30 of credits went and the estimate for the cloud week.</li>
<li><a href="https://github.com/zaidmuzaffar/shopops-platform/blob/main/docs/cloud-week.md">Cloud week</a>: the plan, the measured results and everything that went wrong.</li></ul>
<h3>Run it with Docker Compose</h3>
<ol><li>Clone <code>github.com/zaidmuzaffar/shopops-platform</code> and install Docker.</li>
<li>Create the secret file: <code>echo "POSTGRES_PASSWORD=yourpassword" &gt; .env</code> (letters and numbers only).</li>
<li>Start the stack: <code>docker compose up -d --build</code>, then <code>docker compose ps</code> until all three services are healthy.</li>
<li>Open <code>http://localhost:8080</code>.</li></ol>
<h3>Run it on Kubernetes</h3>
<ol><li>Create a local cluster: <code>k3d cluster create shopops --agents 1 -p "8081:80@loadbalancer" -p "8443:443@loadbalancer"</code>.</li>
<li>Build the images and load them into the cluster: <code>docker build -t shopops-api:0.6.0 app/api</code>, <code>docker build -t shopops-web:0.6.0 app/web</code>, then <code>k3d image import shopops-api:0.6.0 shopops-web:0.6.0 -c shopops</code>.</li>
<li>Install the add-ons with Helm: Sealed Secrets, kube-prometheus-stack (release <code>monitoring</code>) and cert-manager. The exact commands are in the README.</li>
<li>Seal your own database password with <code>kubeseal --raw</code> and put it into <code>db.sealedPassword</code> in the chart values: a sealed value only opens on the cluster it was sealed for.</li>
<li>For alerts on your phone, create a Slack incoming webhook, seal its URL the same way and put it into <code>alerting.slack.sealedWebhookURL</code>.</li>
<li>Install Argo CD and apply <code>argocd/shopops-app.yaml</code>; Argo CD then deploys the chart from <code>main</code>.</li>
<li>Open <code>https://localhost:8443</code> (HTTP on 8081 redirects there) and run the load test with <code>k6 run loadtest/shopops.js</code>.</li></ol>
<h3>Repository layout</h3>
<p><code>app/api</code> — Node.js service, tests and Dockerfile. <code>app/web</code> — UI, Nginx config and Dockerfile. <code>compose.yaml</code> — the local stack. <code>.github/workflows</code> — the CI pipeline. <code>infra/</code> — Terraform for AWS. <code>k8s/base</code> — plain Kubernetes manifests (Kustomize). <code>k8s/helm/shopops</code> — the Helm chart: the app, alert rules and their Slack routing, Grafana dashboard, backups, sealed secrets and TLS. <code>argocd/</code> — the Argo CD application. <code>loadtest/</code> — the k6 load test. <code>docs/</code> — the architecture document, runbook, postmortem, game day report, cost report and phase notes.</p>'''),
    ],
)

# =====================================================================
# 1. STAR PUMP HOUSE
# =====================================================================
SPH = dict(
    file='star-pump-house.html',
    title='Star Pump House',
    kicker='CASE STUDY 02 · LIVE IN DAILY USE',
    h1='Star Pump House<br><span style="color:var(--accent)">Shop Management System</span>',
    lead='A full-stack web app that replaced paper registers in our family\'s pump and hardware shop: stock, sales, credit, suppliers, wholesale accounts, cash closing, profit — and an AI assistant that speaks Roman Urdu.',
    meta=[('ROLE', 'Sole developer: design, build, deploy, maintain'), ('USERS', 'My brother (owner) + salesman'),
          ('STACK', 'JavaScript · Firebase · Gemini'), ('STATUS', 'Live · 57 releases'), ('HOSTING COST', 'Free (Firebase Spark plan)')],
    demo='''<div class="demo-box reveal d2" style="max-width:520px">
    <div class="row"><span class="k">email</span><span class="v">demo@starpumphouse.com</span><button class="copy-btn" type="button" data-copy="demo@starpumphouse.com" aria-label="Copy demo email">copy</button></div>
    <div class="row"><span class="k">password</span><span class="v">Star123@</span><button class="copy-btn" type="button" data-copy="Star123@" aria-label="Copy demo password">copy</button></div>
    <span class="demo-note">The demo account holds made-up products, customers and sales. It is completely separate from the real shop's data.</span>
  </div>''',
    links=[btn('https://starpumphouse.web.app', 'Open live demo ↗', True), btn('https://github.com/zaidmuzaffar/star-pump-house', 'Source code ↗'), btn('https://github.com/zaidmuzaffar/star-pump-house/blob/main/docs/Star_Pump_House_Full_Case_Study.pdf', 'Case study PDF ↗')],
    next=('vigil.html', 'Vigil — Fall Detection & Live Location'),
    sections=[
        ('problem', 'The problem', '''
<p>Star Pump House sells water pumps, wire, safety cable and hardware, and also supplies other shops wholesale on credit. Everything lived in notebooks: stock, daily sales, customer credit (<em>udhaar</em>), supplier bills and the accounts of the shops we supply.</p>
<p>That caused the same questions every day, with no quick answer:</p>
<ul><li>What is running low, and what is already on its way from a supplier?</li>
<li>Who owes us money, how much, and since when?</li>
<li>How much cash <em>should</em> be in the drawer tonight?</li>
<li>What did we actually earn this month after costs and expenses?</li></ul>
<div class="callout brass"><span class="mono">CONSTRAINTS</span><p>It had to cost nothing to run, work on a laptop and a phone at the counter, be simple enough for someone who isn't a developer, and keep each account's data private. I was a beginner at coding when I started.</p></div>'''),
        ('role', 'My role', '''
<p>I did everything end to end: gathered requirements from the counter, designed the screens, built and tested every page, set up security and deployment, and kept shipping improvements based on real feedback. My brother runs the shop and is the main user, which made every rough edge visible fast.</p>'''),
        ('solution', 'What I built', features([
            ('Stock by category', 'Pumps, wire, safety cable and other items, each with its own fields. Wire and cable are tracked in feet; bundle counts drop automatically as footage is sold.'),
            ('Sell flow', 'Multi-product bills, cash or credit, partial payments with a remaining-balance tracker, and a guard that blocks selling above the listed price.'),
            ('Credit (udhaar)', 'A pending-payments page grouped by bill, with bulk "mark received", and received records kept visible with a green badge.'),
            ('Suppliers & wholesale', 'Purchases, supplier balances and separate accounts for the shops we supply.'),
            ('Cash closing', 'A daily count of the drawer that knows exactly how much should be there.'),
            ('Profit & charts', 'Profit after costs and expenses; daily, weekly, monthly and overall charts with averages, highs and change.'),
            ('Salesman login', 'A separate role that can sell but cannot see the accounts — enforced by Firestore security rules, not just hidden in the UI.'),
            ('Receipts', 'PDF receipts and customer statements generated in the browser, shareable on WhatsApp.'),
            ('Ask AI', 'An assistant that answers questions from the shop\'s own records in English or Roman Urdu and opens pre-filled forms that the owner confirms before saving.'),
        ]) + '<p>Plus dark mode, a phone layout with a "laptop view" toggle, voice input, backup &amp; restore and a morning summary report.</p>'),
        ('architecture', 'Architecture', flow([
            ('Browser', 'Plain HTML, CSS and JavaScript modules — no build step'),
            ('Firebase Auth', 'Email/password; session-only login'),
            ('Cloud Firestore', 'All data under <code>users/{uid}/…</code>'),
            ('Firebase Hosting', 'Static files on a free global CDN'),
        ]) + '''
<p>The AI assistant uses <strong>Gemini through Firebase AI Logic</strong> with function calling: the model can look up records and propose an action (a sale, a payment received, a new product), but it only ever <strong>opens a pre-filled form</strong>. A person presses Save.</p>
<p>Abuse protection uses <strong>App Check with reCAPTCHA Enterprise</strong>, and the browser API key is restricted to the app's own domains.</p>'''),
        ('decisions', 'Key decisions', table(
            ['Decision', 'Why'],
            [['Firebase instead of MongoDB + Node.js', 'No server to run or pay for; Auth, database and hosting in one free plan — right for a one-person project.'],
             ['Multi-tenant data under <code>users/{uid}</code>', 'Every signed-up account sees only its own data; this is also what lets the public demo sit safely next to the real shop.'],
             ['Roles in security rules', 'A salesman account is limited on the server, so hiding a button is never the only protection.'],
             ['AI proposes, human saves', 'Money records must be correct; the model fills forms but never writes on its own.'],
             ['Session-only login', 'A shared counter laptop should not stay signed in after the browser closes.'],
             ['Client-side PDFs', 'Receipts work without a server and cost nothing.']])),
        ('challenges', 'Challenges', '''
<h3>Selling by the foot</h3><p>Wire is bought in bundles but sold by length. I modelled price-per-foot and footage, and made the bundle count fall automatically as feet are sold, so stock always matches the shelf.</p>
<h3>One bill, many products, partial payment</h3><p>A customer may buy three items, pay part now and the rest later. The remaining balance is split proportionally across the items, kept in sync between Sales and Pending Payments, and the rows are grouped back into one bill by their shared timestamp.</p>
<h3>Free-tier limits</h3><p>Firestore's free plan allows a fixed number of reads per day. I learned how page loads translate into reads, watched usage in the console, and planned date-limited loading for when the sales history grows.</p>
<h3>Security as a beginner</h3><p>I learned that a Firebase API key is meant to be public, and that real protection comes from security rules, App Check and domain restrictions — and set up all three.</p>'''),
        ('process', 'How I shipped it', '''
<p>I built it in small, numbered releases — <strong>57 so far</strong>. Each one changed only what was needed and was tested in a headless browser against a stubbed Firebase with seeded fake data before it reached the shop. Feedback from the counter decided the next release: a slow page, a confusing message or a missing field became the next update.</p>'''),
        ('results', 'Results', '''
<ul><li>The shop uses it every day in place of paper registers.</li>
<li>Stock, credit and profit questions are now answered in seconds instead of by flipping through notebooks.</li>
<li>It runs on Firebase's free plan, so hosting costs nothing.</li>
<li>A public demo with fake data lets anyone try every screen without touching real records.</li></ul>'''),
        ('learned', 'What I learned', '''
<ul><li>Designing data models around how a business actually works (feet vs units, partial payments, wholesale).</li>
<li>Thinking about security on the server side: rules, roles, App Check.</li>
<li>Shipping in small increments with testing, and treating user feedback as the roadmap.</li>
<li>Using an LLM safely in a money-handling app: tools, not autonomy.</li></ul>'''),
        ('screens', 'Screenshots', '''
<p>All screenshots use the demo account's made-up data.</p>
<figure class="shot"><img src="../assets/sph/dashboard.jpg" alt="Dashboard with morning report, KPIs and sales chart" loading="lazy"><figcaption>Dashboard — morning report, KPIs and the sales chart</figcaption></figure>
<figure class="shot"><img src="../assets/sph/sales.jpg" alt="Sales summary with one row per customer bill" loading="lazy"><figcaption>Sales Summary — one row per bill, with receipt PDF and WhatsApp sharing</figcaption></figure>
<div class="shot-pair">
<figure class="shot"><img src="../assets/sph/ai.jpg" alt="Ask AI assistant answering in Roman Urdu" loading="lazy"><figcaption>Ask AI — answers from the shop's records and opens a pre-filled form</figcaption></figure>
<figure class="shot"><img src="../assets/sph/phone.jpg" alt="Phone layout" loading="lazy"><figcaption>Phone layout</figcaption></figure>
</div>'''),
        ('documents', 'Documents', '''
<p>The full write-ups live in the project's GitHub repository.</p>
<div class="doc-list">
<a class="doc" href="https://github.com/zaidmuzaffar/star-pump-house/blob/main/docs/Star_Pump_House_Full_Case_Study.pdf"><span class="doc-ic">PDF</span><span><b>Full case study</b><small>18 pages · problem, design, build, results</small></span></a>
<a class="doc" href="https://github.com/zaidmuzaffar/star-pump-house/blob/main/docs/Star_Pump_House_Project_Overview.pdf"><span class="doc-ic">PDF</span><span><b>Project overview</b><small>Features, architecture and tech stack</small></span></a>
<a class="doc" href="https://github.com/zaidmuzaffar/star-pump-house/blob/main/docs/Star_Pump_House_UI_Screenshots.pdf"><span class="doc-ic">PDF</span><span><b>UI screenshots</b><small>Every screen: desktop, dark mode and phone</small></span></a>
<a class="doc" href="https://github.com/zaidmuzaffar/star-pump-house#readme"><span class="doc-ic">MD</span><span><b>Technical documentation (README)</b><small>Data model, setup, deploying, security, AI assistant</small></span></a>
</div>'''),
        ('docs', 'Documentation', '''
<h3>Repository structure</h3>
<p><code>src/</code> holds the web app (HTML pages, CSS, JavaScript modules, Firebase config). <code>docs/</code> holds the full case study, UI screenshots and project overview as PDFs.</p>
<h3>Run it locally</h3>
<ol><li>Clone <code>github.com/zaidmuzaffar/star-pump-house</code>.</li>
<li>Create a Firebase project; enable Email/Password Auth and Firestore; paste your web config into the Firebase config file.</li>
<li>Install the CLI: <code>npm install -g firebase-tools</code>, then <code>firebase login</code>.</li>
<li>Serve locally with <code>firebase serve</code>, or deploy with <code>firebase deploy</code>.</li></ol>
<h3>Data model</h3>
<p>Each account's collections — products, sales, upcoming products, suppliers, shops, expenses and more — live under <code>users/{uid}</code>, which keeps accounts isolated and makes per-user security rules simple.</p>'''),
    ],
)

# =====================================================================
# 2. VIGIL
# =====================================================================
VIGIL = dict(
    file='vigil.html',
    title='Vigil',
    kicker='CASE STUDY 03 · COMPLETE',
    h1='Vigil<br><span style="color:var(--accent)">Fall detection &amp; live location</span>',
    lead='A free safety app for iPhone and Android. A small neural network on the phone watches for falls; if you don\'t answer "Are you okay?", the people in your circle get a full-screen alert with your live location.',
    meta=[('ROLE', 'Sole developer: app, ML model, backend'), ('PLATFORMS', 'Android & iOS (Flutter)'),
          ('ML', '1D CNN · SisFall · TensorFlow Lite'), ('BACKEND', 'Firebase Auth · Firestore · Hosting'), ('RESULT', '4× fewer false alarms after fine-tuning')],
    links=[btn('https://github.com/zaidmuzaffar/vigil/releases/latest/download/Vigil-arm64.apk', 'Download APK ↓', True), btn('https://github.com/zaidmuzaffar/vigil', 'Source code ↗'), btn('https://vigil-7fa6b.web.app', 'Project site ↗'), btn('../docs/Vigil_How_It_Works.pdf', 'How it works PDF ↓'), btn('../docs/Vigil_Case_Study.pdf', 'Case study PDF ↓')],
    next=('voice-assistant.html', '"Mac" — Voice AI Assistant'),
    sections=[
        ('problem', 'The problem', '''
<p>When someone falls and can't get up — an elderly parent, a person working alone, anyone — the minutes before help arrives matter. Most fall-detection solutions rely on a dedicated watch or a paid service. I wanted something that works with <strong>only the phone people already carry</strong>, costs nothing, and alerts the specific people who would actually come.</p>'''),
        ('solution', 'What it does', features([
            ('On-device fall detection', 'A neural network runs on the phone itself — no audio or motion data leaves the device for detection.'),
            ('"Are you okay?" countdown', 'After a suspected fall, a countdown gives the person a chance to cancel a false alarm.'),
            ('Full-screen circle alerts', 'If there\'s no answer, everyone in the circle gets a full-screen alert with a loud alarm and strong vibration.'),
            ('SOS button', 'Trigger the same alert manually at any time.'),
            ('Live location & ETA', 'Helpers tap "on my way"; the person in trouble and the circle see them approach on a map with an ETA.'),
            ('Invite-link circles', 'Start alone, then add family by sharing a link. Circles work like groups, with admins and permissions.'),
            ('Privacy controls', 'Per-person choices about who sees location and who receives alerts.'),
            ('Movement recorder', 'A built-in recorder to capture real phone movement for fine-tuning the model.'),
        ])),
        ('ml', 'The ML model', flow([
            ('SisFall dataset', 'Accelerometer recordings of falls and daily activities'),
            ('Preprocess', 'Resampled to 50 Hz, cut into windows'),
            ('1D CNN', 'Trained in Google Colab'),
            ('Evaluate', 'Subject-independent split'),
            ('TensorFlow Lite', 'Shipped inside the app'),
        ]) + '''
<p>The model is evaluated <strong>subject-independently</strong>: people in the test set are never seen in training, which is closer to how it behaves for a new user.</p>
<p>In the app, inference is wrapped in simple logic that keeps the battery and false alarms down: the model only runs after an <strong>impact above 1.6 g</strong>, checks every <strong>0.5 s</strong>, and has a <strong>60-second cooldown</strong> after an alert.</p>
<h3>Closing the gap to real phones</h3>
<p>Lab datasets are recorded with a sensor strapped to the waist, but a phone sits in a pocket, a hand or a bag. In real use the first model raised false alarms during normal movement. I built a recorder into the app and collected about <strong>50 minutes</strong> of my own labelled data (normal days, walking, stairs, phone drops and tosses, practice falls onto a mattress) plus <strong>16 real false alarms</strong> saved when I tapped "I'm OK". A fine-tuning notebook then continues training the SisFall model on both, at a low learning rate, and compares the two models on phone recordings that were never used for training, by simulating the app's exact decision logic.</p>
<h3>Results</h3>''' + table(['Model', 'Falls caught (unseen SisFall people)', 'False alarms (SisFall daily activities)', 'False alarms per hour (phone, held out)', 'Real false alarms it would still raise'], [
            ['SisFall only', '96.8%', '0.4%', '17.1', '5 of 5'],
            ['Fine-tuned on phone data', '96.2%', '0.6%', '<strong>4.3</strong>', '<strong>1 of 5</strong>'],
        ]) + '''
<p>Fine-tuning cut false alarms on real phone use by about <strong>4×</strong> while recall on people the model had never seen stayed almost the same, so the fine-tuned model now ships in the app. The phone test set is small (one person, 14 minutes and one fall), so these phone numbers show a direction rather than a final accuracy.</p>
<div class="callout brass"><span class="mono">LESSON</span><p>In one session I mixed my own practice falls with simply dropping the phone, all labelled "fall". The raw signals gave it away: half a second of true free fall before impact, which a dropped phone shows and a phone in a falling person's pocket does not. Training on them would have taught the model that a dropped phone is a fallen person, so I left those recordings out.</p></div>'''),
        ('architecture', 'Architecture', flow([
            ('Flutter app', 'Sensors, model, alerts, maps'),
            ('Firebase Auth', 'Google, email or anonymous sign-in'),
            ('Cloud Firestore', 'Circles, members, alerts, locations — guarded by security rules'),
            ('Firebase Hosting', 'Invite links: <code>/join/CODE</code> opens the app'),
        ]) + '''<p>Invite links are real web URLs. On Android they open the app directly through verified app links; on iPhone (without a paid Apple account) a small page offers an "Open in Vigil" button that hands the code to the app.</p>'''),
        ('screens', 'Screenshots', '''
<p>Map backgrounds are blurred to keep the location private.</p>
<div class="shot-row">
<figure class="shot"><img src="../assets/vigil/home.jpg" alt="Home screen: You're protected, fall detection and live location on, and a large SOS button" loading="lazy"><figcaption>Home</figcaption></figure>
<figure class="shot"><img src="../assets/vigil/sos.jpg" alt="SOS sent screen: a helper is on the way, 1.0 km away, shown on a map" loading="lazy"><figcaption>SOS sent, helper on the way</figcaption></figure>
<figure class="shot"><img src="../assets/vigil/alert.jpg" alt="Full-screen alert on a circle member's phone: Pixel 7 sent an SOS, with map, directions and I'm on my way" loading="lazy"><figcaption>Alert on a circle member's phone</figcaption></figure>
<figure class="shot"><img src="../assets/vigil/safe.jpg" alt="A helper marked the person as safe; the app asks: Are you safe? Yes or No, I still need help" loading="lazy"><figcaption>"Are you safe?" after a helper marks it</figcaption></figure>
<figure class="shot"><img src="../assets/vigil/circles.jpg" alt="Home screen list of circles: Family and Pixel 7's circle, with New circle and Join a circle" loading="lazy"><figcaption>Several circles, like groups</figcaption></figure>
<figure class="shot"><img src="../assets/vigil/circle.jpg" alt="Circle page with photo, name, invite button, members with creator and admin roles" loading="lazy"><figcaption>A circle with creator and admin roles</figcaption></figure>
</div>'''),
        ('challenges', 'Challenges', '''
<h3>False alarms from everyday movement</h3><p>Sitting down hard or dropping the phone can look like a fall. The answer was better data from real phone placements (pocket, hand, bag, table), a fine-tuning pipeline, and the countdown so a person can cancel.</p>
<h3>An alarm that must be heard</h3><p>An alert is useless if it follows the media volume. I configured the audio session so the alarm stays loud with strong vibration even when the phone volume is turned down.</p>
<h3>Alerts while the app is in the background</h3><p>iOS limits background work. Getting alerts to arrive reliably when the app isn't open required notification and background handling specific to each platform.</p>
<h3>Maps for everyone</h3><p>The default map tiles repeated the world and showed local-language labels. I switched to tiles with English labels, limited zoom to one world, and added a satellite toggle.</p>'''),
        ('learned', 'What I learned', '''
<ul><li>The gap between a model that scores well on a dataset and one that works in a pocket — and how to close it with data.</li>
<li>Labels are part of the model: looking at the raw signals caught mislabelled recordings before they did damage.</li>
<li>Building a real-time multi-user app on Firestore with security rules that protect location data.</li>
<li>Mobile platform realities: background limits, deep links, audio sessions, permissions.</li></ul>'''),
        ('docs', 'Documentation', '''
<h3>Project layout</h3>
<p><code>app/</code> is the Flutter app only. <code>ml/</code> holds the Colab notebooks (<code>vigil_fall_detection.ipynb</code>, <code>vigil_finetune.ipynb</code>) and the exported <code>vigil_fall_model.tflite</code> with its config. <code>web/</code> is the Firebase Hosting site for invite links. <code>docs/</code> holds the architecture notes and security rules.</p>
<h3>Run the app</h3>
<ol><li>Install Flutter and the FlutterFire CLI.</li>
<li><code>flutterfire configure</code> with your own Firebase project (config files are not committed).</li>
<li><code>flutter run</code> on an Android emulator or a connected iPhone.</li></ol>
<h3>Retrain the model</h3>
<p>Open <code>vigil_finetune.ipynb</code> in Colab with a T4 GPU, point it at your recordings, run all cells, and copy the new <code>.tflite</code> and config into <code>app/assets/models/</code>. No code changes are needed.</p>'''),
    ],
)

# =====================================================================
# 3. VOICE ASSISTANT
# =====================================================================
VOICE = dict(
    file='voice-assistant.html',
    title='"Mac" Voice AI Assistant',
    kicker='CASE STUDY 04 · IN ACTIVE DEVELOPMENT',
    h1='"Mac"<br><span style="color:var(--accent)">A voice assistant that does things</span>',
    lead='An always-on assistant for my MacBook that wakes on its name, talks back in natural Urdu or English, and actually controls the laptop — with spoken confirmation before anything destructive.',
    meta=[('ROLE', 'Sole developer'), ('PLATFORM', 'macOS (Apple Silicon)'), ('BRAIN', 'Gemini Live · Ollama fallback'),
          ('LANGUAGES', 'Urdu & English'), ('STATUS', 'Working daily build')],
    links=[btn('../docs/Voice_Assistant_Case_Study.pdf', 'Case study PDF ↓', True)],
    next=('linux-automation.html', 'Linux System Administration Automation'),
    sections=[
        ('goal', 'The goal', '''
<p>Voice assistants rarely understand Pakistani Urdu, and they mostly answer questions rather than <em>doing</em> things. I wanted an assistant that feels like talking to a person — fast, natural turn-taking, replies in the language I spoke — and can carry out real tasks on my laptop for free.</p>'''),
        ('features', 'What it does', features([
            ('Wake word', 'Always listening in the background for its name, "Mac" — it answers "جی زید؟" and is ready.'),
            ('Natural conversation', 'Follow-up questions without repeating the wake word, with memory of recent context.'),
            ('Two languages', 'Replies in Urdu when spoken to in Urdu, English when spoken to in English.'),
            ('Laptop control', 'Opens apps, plays YouTube videos, checks the weather, takes screenshots, changes volume.'),
            ('WhatsApp', 'Sends messages to contacts by name, then reports back "ہو گیا".'),
            ('Safe by design', 'Restart, shutdown and deleting files need a spoken "jee" before anything happens.'),
        ])),
        ('evolution', 'Architecture — three versions', '''
<h3>v1 · Fully local</h3>''' + flow([('Speech-to-text', 'Local transcription'), ('Ollama · Qwen 2.5', 'Local LLM on the M2 Pro'), ('Text-to-speech', 'Spoken reply')]) + '''
<p>Free and private, but the 7B model produced broken, repetitive Urdu.</p>
<h3>v2 · Cloud first, local fallback</h3>''' + flow([('Speech-to-text', 'Transcribe'), ('Gemini API', 'Fallback chain of models'), ('Ollama 14B', 'Used when offline'), ('Text-to-speech', 'Human-like voice')]) + '''
<p>Much better Urdu, but three stages in a row (transcribe → think → speak) were too slow for natural conversation.</p>
<h3>v3 · Real-time native audio</h3>''' + flow([('Microphone', 'Streamed audio'), ('Gemini Live API', 'Listens and speaks natively'), ('Tool calls', 'macOS actions'), ('Speaker', 'Near-instant reply')]) + '''
<p>Gemini Live hears and speaks audio directly, removing two of the three stages. The local Qwen 2.5 14B model stays as the offline fallback.</p>'''),
        ('challenges', 'Challenges', '''
<h3>Urdu quality</h3><p>The small local model repeated itself. Moving to the 14B model and tuning generation (a repeat penalty and a token cap) fixed the loops.</p>
<h3>Overloaded models and timeouts</h3><p>Free-tier models sometimes returned "high demand" errors. I built an ordered fallback chain. Setting the API timeout too low made the server reject requests, so the server timeout stays at 10 s while a shorter app-level timeout — a background thread and a queue — moves on to the next model.</p>
<h3>Hearing itself</h3><p>The assistant could mishear its own speech, or background noise in a busy shop, as the wake word. I tightened when it listens and how it confirms it was addressed.</p>
<h3>macOS permissions</h3><p>Controlling apps needs Accessibility, Automation, Screen Recording and Full Disk Access. I learned what each permission unlocks and how to tell a permission problem from an API problem.</p>
<h3>Finding the right contact</h3><p>Spoken names don't match contact names exactly; matching had to be forgiving without ever messaging the wrong person.</p>'''),
        ('learned', 'What I learned', '''
<ul><li>Latency is a product feature: architecture choices decide whether a conversation feels human.</li>
<li>Designing failover between cloud and local models.</li>
<li>Giving an AI real power over a computer safely — confirmations for anything destructive.</li></ul>'''),
        ('docs', 'Documentation', '''
<h3>Requirements</h3>
<p>macOS on Apple Silicon, Python 3.11, Homebrew, ffmpeg, and Ollama with <code>qwen2.5:14b</code> pulled for offline use. A free Gemini API key for online mode.</p>
<h3>Setup</h3>
<ol><li><code>ollama pull qwen2.5:14b</code></li>
<li>Create a virtual environment and install the Python requirements.</li>
<li>Add the Gemini key to the environment.</li>
<li>Grant the terminal Accessibility, Automation, Screen Recording and Full Disk Access in System Settings.</li>
<li>Run the assistant; it starts in the background and waits for "Mac".</li></ol>'''),
    ],
)

# =====================================================================
# 4. LINUX AUTOMATION
# =====================================================================
LINUX = dict(
    file='linux-automation.html',
    title='Linux System Administration Automation',
    kicker='CASE STUDY 05 · CLOUD & DEVOPS',
    h1='Linux sysadmin<br><span style="color:var(--accent)">automation with Bash</span>',
    lead='A set of modular Bash scripts that turn repetitive server chores — user access, environment setup, process monitoring, log parsing and health checks — into single, repeatable commands.',
    meta=[('ROLE', 'Sole developer'), ('STACK', 'Linux · Bash · Git'), ('FOCUS', 'Operations automation'), ('STATUS', 'Complete')],
    links=[btn('../docs/Linux_Automation_Case_Study.pdf', 'Case study PDF ↓', True), btn('https://github.com/zaidmuzaffar', 'GitHub profile ↗')],
    next=('lawyer-client.html', 'Lawyer–Client Matching Platform'),
    sections=[
        ('why', 'Why I built it', '''
<p>Doing the same server tasks by hand is slow and error-prone: a missed step when creating a user, a forgotten environment variable, a log nobody reads until something breaks. The DevOps idea I wanted to practice is simple — <strong>if you do it twice, script it</strong>.</p>'''),
        ('scripts', 'What the scripts do', features([
            ('User access management', 'Create, modify and remove users and their permissions consistently.'),
            ('Environment setup', 'Set up environment variables and configuration the same way every time.'),
            ('Process monitoring', 'Check that important processes are running and report the ones that aren\'t.'),
            ('Log parsing', 'Scan logs automatically and pull out the lines that matter.'),
            ('Health checks', 'Routine checks of system health to streamline maintenance.'),
            ('Version control', 'Scripts and configuration documentation managed in Git and GitHub.'),
        ])),
        ('design', 'Design', '''
<p>Each script does one job and can be run on its own or combined with the others. Keeping them modular made them easier to test, reuse and document — the same principle behind larger automation and infrastructure-as-code tools.</p>
<p>The foundation came from my Operating Systems course, where I worked in Ubuntu from the command line throughout: files and directories, processes, threads, concurrency and scheduling.</p>'''),
        ('learned', 'What I learned', '''
<ul><li>Writing Bash that is safe to run more than once.</li>
<li>Thinking in terms of repeatable operations instead of one-off commands.</li>
<li>Documenting operational work so someone else can run it.</li></ul>
<p>This is the base I'm building on for DevOps: next come CI/CD pipelines, containers and infrastructure as code.</p>'''),
    ],
)

# =====================================================================
# 5. LAWYER-CLIENT (FYP)
# =====================================================================
LAWYER = dict(
    file='lawyer-client.html',
    title='Lawyer–Client Matching Platform',
    kicker='CASE STUDY 06 · FINAL YEAR PROJECT',
    h1='Lawyer–Client<br><span style="color:var(--accent)">Matching Platform</span>',
    lead='My final year project at COMSATS: a web platform that helps clients find the right lawyer by expertise and search criteria, built end to end from database to interface.',
    meta=[('CONTEXT', 'Final Year Project, COMSATS Abbottabad'), ('STACK', 'React · Node.js · Express · MongoDB'), ('YEAR', '2025–2026'), ('STATUS', 'Complete')],
    links=[btn('../docs/Lawyer_Client_Platform_Case_Study.pdf', 'Case study PDF ↓', True), btn('https://github.com/zaidmuzaffar', 'GitHub profile ↗')],
    next=('edgeslide.html', 'EdgeSlide — Trackpad Media Remote for Mac'),
    sections=[
        ('problem', 'The problem', '''
<p>Finding a lawyer usually depends on word of mouth. A client with a specific legal issue has no easy way to compare lawyers by what they actually practice. The platform brings both sides together and matches them on expertise and search parameters.</p>'''),
        ('built', 'What I built', features([
            ('Matching & search', 'Clients find lawyers by area of expertise and other search criteria.'),
            ('REST API', 'Express endpoints for secure data exchange between the React front end and the database.'),
            ('Data model', 'MongoDB schemas for clients, lawyers and their interactions.'),
            ('Payments', 'API endpoints for payment processing.'),
        ])),
        ('architecture', 'Architecture', flow([
            ('React', 'Single-page front end'),
            ('Node.js + Express', 'REST API'),
            ('MongoDB', 'Document database'),
        ]) + '''<p>I set up production-like environments: environment variables for secrets and configuration, CORS policies between front end and API, and server deployment configuration.</p>'''),
        ('learned', 'What I learned', '''
<ul><li>Designing a full MERN application from the schema up.</li>
<li>Building and securing REST APIs.</li>
<li>Configuration management across environments — an early taste of the DevOps side of software.</li></ul>'''),
    ],
)

# =====================================================================
# 6. EDGESLIDE
# =====================================================================
EDGESLIDE = dict(
    file='edgeslide.html',
    title='EdgeSlide',
    kicker='CASE STUDY 07 · SIDE PROJECT · OPEN SOURCE',
    h1='EdgeSlide<br><span style="color:var(--accent)">The trackpad as a media remote</span>',
    lead='A free macOS menu bar app. Hold the Option key and a colourful copy of the trackpad appears on screen, following your finger: slide for volume and brightness, swipe to skip, or lift on a button to press it.',
    meta=[('ROLE', 'Idea, product decisions, testing on real hardware'), ('PLATFORM', 'macOS 13 or later'),
          ('BUILT WITH', 'Swift · SwiftUI, with AI-assisted coding'), ('RELEASE', 'DMG on GitHub · automated pipeline')],
    links=[btn('https://github.com/zaidmuzaffar/EdgeSlide/releases/latest', 'Download for Mac ↓', True), btn('https://github.com/zaidmuzaffar/EdgeSlide', 'Source code ↗'), btn('https://github.com/zaidmuzaffar/EdgeSlide/actions', 'Pipeline runs ↗')],
    next=('shopops-platform.html', 'ShopOps Platform — Production DevOps Pipeline'),
    sections=[
        ('idea', 'The idea', '''
<p>It started with a different question: can a MacBook become a touch screen? The display has no touch sensor, so software alone cannot do it. But the <strong>trackpad</strong> already knows exactly where every finger is, and most of the time only the cursor uses that. EdgeSlide puts it to work.</p>
<figure class="shot"><img src="../assets/edgeslide/panel.jpg" alt="The EdgeSlide panel: media buttons along the top, brightness and volume strips at the sides, keep-awake, screenshot and mute buttons along the bottom" loading="lazy"><figcaption>Illustration of the panel. The lit button is the one under the finger.</figcaption></figure>'''),
        ('features', 'What it does', features([
            ('Sides for levels', 'Slide along the left edge for brightness and the right edge for volume. The strips show the level live.'),
            ('Swipe to skip', 'A quick swipe along the top asks the player to skip by 5 to 30 seconds. Repeated swipes add up.'),
            ('Lift to press', 'Move slowly to choose a button, then lift the finger to press it. Lift in the empty middle to cancel.'),
            ('Everyday tools', 'Play/pause, tracks, mute, keep the screen awake, and screenshots of an area or the full screen.'),
            ('Your own layout', 'Drag the buttons around in Settings, the way apps move on an iPhone home screen.'),
            ('Stays out of the way', 'The cursor stays where it was, and scrolling still goes to the window under it.'),
        ])),
        ('architecture', 'Architecture', flow([
            ('Trackpad', 'Raw finger positions'),
            ('Gesture engine', 'Slide, swipe, tap or lift?'),
            ('Controller', 'Decides what to do'),
            ('Actions', 'Volume, brightness, media, tools'),
        ]) + '''
<p>The gesture engine has no UI or system code in it, so its rules can be checked without a trackpad. The on-screen panel is only a picture: it shows the state and never takes the mouse.</p>'''),
        ('permissions', 'The permission problem', '''
<p>The first version controlled video by sending key presses. macOS only allows that with the <strong>Accessibility</strong> permission, and its warning was blunt: the app would be able to read everything typed and control the whole Mac.</p>
<p>That is far too much power for a volume slider, so the design changed instead of the user's settings. EdgeSlide now asks the macOS media system to skip or change track, and never presses keys.</p>''' + table(['', 'First version', 'Now'], [
            ['How it controls media', 'Simulated key presses', 'Commands to the media system'],
            ['Accessibility permission', 'Required', '<strong>Not needed</strong>'],
            ['Screen Recording', 'Not used', 'Optional, only for instant screenshots'],
        ]) + '''
<div class="callout brass"><span class="mono">LESSON</span><p>Least privilege is a design choice, not a setting. If a feature needs too much access, look for another way to build the feature first.</p></div>'''),
        ('challenges', 'Other challenges', '''
<h3>A cursor that would not stay still</h3><p>macOS only lets the frontmost app lock the cursor, and a menu bar app never is. Pulling the cursor back after each move made it shake. The fix uses a side effect: after an app places the cursor, macOS briefly ignores mouse movement, so placing it on its own spot keeps it still.</p>
<h3>Buttons at the rim</h3><p>Buttons at the very edge lit up but did not always respond. Presses and taps are now read from the trackpad itself instead of waiting for a click from macOS.</p>
<h3>Swipe or selection?</h3><p>Both are one finger moving along the same row. The speed at the moment the finger lifts decides: fast is a swipe, slow is a choice.</p>'''),
        ('pipeline', 'CI/CD pipeline', '''
<p>Every push and every release runs on a clean Mac in GitHub Actions, so nothing depends on my own laptop.</p>
<h3>Every push</h3>''' + flow([
            ('Push', 'To the main branch'),
            ('Test', '32 checks of the gesture and layout rules'),
            ('Build', 'Apple Silicon and Intel'),
        ]) + '''
<h3>Every version tag</h3>''' + flow([
            ('Tag', 'For example v2.6'),
            ('Guard', 'Tag must match the app version'),
            ('Test & build', 'Same checks, then the DMG'),
            ('Verify', 'Open the DMG, check the signature'),
            ('Publish', 'GitHub Release with a SHA-256 checksum'),
        ]) + '''
<ul><li><strong>Least privilege here too:</strong> the workflow can only read the code. Only the final publish job may change releases.</li>
<li><strong>Rehearsals:</strong> the release can be run by hand to build and check the DMG without publishing it.</li>
<li><strong>A real failure:</strong> the first rehearsal never started, because GitHub had no free Mac. Reading the error first showed that the code was fine and a re-run was enough.</li></ul>'''),
        ('limits', 'Known limits', '''
<ul><li>Skipping depends on the player. Some, including browsers, may ignore the request.</li>
<li>It relies on private Apple frameworks, so a macOS update could break parts of it, and it cannot go on the Mac App Store.</li>
<li>It is not notarized yet, so macOS asks for confirmation the first time it opens.</li>
<li>Tested on one MacBook Pro with an M2 Pro.</li></ul>'''),
        ('docs', 'Documentation', '''
<h3>Install</h3>
<ol><li>Download <code>EdgeSlide.dmg</code> from GitHub Releases and open it.</li>
<li>Drag EdgeSlide into Applications and open it.</li>
<li>If macOS blocks it, click Done, then use System Settings › Privacy &amp; Security › Open Anyway.</li></ol>
<h3>Build from source</h3>
<p>With Xcode's command line tools installed: <code>bash install.sh</code> builds and installs it, and <code>bash make-dmg.sh</code> makes the DMG.</p>'''),
    ],
)

for p in (SHOPOPS, SPH, VIGIL, VOICE, LINUX, LAWYER, EDGESLIDE):
    page(p)
print('ok', os.listdir(OUT))
