// The realistic mix: k6 script for Backbar's load benchmark.
//
// Run it only against a disposable drill server built like the club's
// (scripts/drillbox in Machine), never against backbar.run: the script
// refuses any target under backbar.run. See README.md for the method.
//
//   k6 run -e TARGET=https://<drill box> -e PROFILE=profiles/launch.json \
//          -e SESSIONS=sessions.json --summary-export=summary.json realistic-mix.js
//
// PROFILE names, per app, the reads, the writes and the contended booking
// that a member makes. SESSIONS is a JSON list of session cookies for the
// synthetic members, issued on the drill box; it is read, never printed.
import http from 'k6/http';
import { check, sleep, group } from 'k6';
import { Counter, Trend } from 'k6/metrics';
import { SharedArray } from 'k6/data';

import { hostOf as checkHost } from './guard.js';

const DRY_RUN = __ENV.DRY_RUN === '1';
const ALLOW = (__ENV.ALLOW_HOSTS || '').split(',');
const hostOf = (address) => checkHost(address, ALLOW, DRY_RUN);

const TARGET = (__ENV.TARGET || '').replace(/\/$/, '');
hostOf(TARGET);

const profile = JSON.parse(open(__ENV.PROFILE || 'profiles/monitor-dry-run.json'));
if (String(profile.note || '').startsWith('provisional') && __ENV.ALLOW_PROVISIONAL !== '1') {
  throw new Error('refused: this profile is provisional; check its paths against the apps first (README.md, step 2)');
}
// Check every address the profile can produce before the run starts.
for (const step of profile.mix) {
  hostOf(url(step.app, step.path));
}
const sessions = new SharedArray('sessions', () => (__ENV.SESSIONS ? JSON.parse(open(__ENV.SESSIONS)) : []));

// The mix's weights, think time and stages, all disclosed in the record.
const THINK_MIN = Number(__ENV.THINK_MIN || profile.think_seconds[0]);
const THINK_MAX = Number(__ENV.THINK_MAX || profile.think_seconds[1]);
const VUS = Number(__ENV.VUS || profile.virtual_users);
const DURATION = __ENV.DURATION || profile.duration;

export const options = {
  scenarios: {
    members: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        { duration: profile.warmup, target: VUS },
        { duration: DURATION, target: VUS },
        { duration: '30s', target: 0 },
      ],
      gracefulRampDown: '30s',
    },
  },
  // Thresholds record the outcome; a run that crosses one still finishes and
  // is published as a failure, never dropped.
  thresholds: {
    http_req_failed: [{ threshold: `rate<${profile.max_error_share}`, abortOnFail: false }],
    http_req_duration: [{ threshold: `p(95)<${profile.p95_limit_ms}`, abortOnFail: false }],
  },
  summaryTrendStats: ['avg', 'min', 'med', 'p(90)', 'p(95)', 'p(99)', 'max', 'count'],
  discardResponseBodies: false,
  // Redirects are never followed: a followed redirect would reach an
  // address the guard never saw. A redirect is an answer to check.
  maxRedirects: 0,
  insecureSkipTLSVerify: __ENV.INSECURE === '1',
};

const correctness = new Counter('correctness_failures');
const bookingConflicts = new Counter('booking_conflicts');
const bookingOutcome = new Trend('booking_ms', true);

function sessionFor(vu) {
  if (!sessions.length) return {};
  return { cookies: { [profile.session_cookie]: sessions[vu % sessions.length] } };
}

function think() {
  sleep(THINK_MIN + Math.random() * (THINK_MAX - THINK_MIN));
}

function pick(list) {
  let total = 0;
  for (const x of list) total += x.weight;
  let r = Math.random() * total;
  for (const x of list) {
    r -= x.weight;
    if (r <= 0) return x;
  }
  return list[list.length - 1];
}

function url(app, path) {
  const base = (profile.apps[app] && profile.apps[app].base) || '{target}';
  return base.split('{target}').join(TARGET) + path;
}

export default function () {
  const params = sessionFor(__VU);
  const step = pick(profile.mix);
  group(step.kind, () => {
    if (step.kind === 'read' || step.kind === 'content') {
      const res = http.get(url(step.app, step.path), Object.assign({ tags: { kind: step.kind, app: step.app } }, params));
      const ok = check(res, {
        'status is expected': (r) => (step.expect || [200]).includes(r.status),
        'body holds the expected text': (r) => !step.contains || String(r.body).includes(step.contains),
      });
      if (!ok) correctness.add(1);
    } else if (step.kind === 'write') {
      const body = JSON.parse(JSON.stringify(step.body || {}).split('{vu}').join(String(__VU)).split('{iter}').join(String(__ITER)));
      const res = http.post(url(step.app, step.path), body, Object.assign({ tags: { kind: 'write', app: step.app } }, params));
      if (!check(res, { 'write accepted': (r) => (step.expect || [200, 201, 303]).includes(r.status) })) correctness.add(1);
    } else if (step.kind === 'booking') {
      // Many members ask for the same boat at the same time; exactly one
      // may hold it, and every other request must be refused cleanly.
      const res = http.post(url(step.app, step.path), step.body, Object.assign({ tags: { kind: 'booking', app: step.app } }, params));
      bookingOutcome.add(res.timings.duration);
      if (res.status === 409 || res.status === 422) bookingConflicts.add(1);
      if (!check(res, { 'booking accepted or refused cleanly': (r) => [200, 201, 303, 409, 422].includes(r.status) })) correctness.add(1);
    } else if (step.kind === 'session') {
      const res = http.get(url(step.app, step.path), Object.assign({ tags: { kind: 'session', app: step.app }, redirects: 0 }, params));
      if (!check(res, { 'session answered': (r) => (step.expect || [200, 302, 303]).includes(r.status) })) correctness.add(1);
    }
  });
  think();
}
