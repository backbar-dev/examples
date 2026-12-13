// node --test benchmark/guard.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { hostOf } from './guard.js';

const allow = ['drill-7.example.test'];

test('the drill server on the allow list is accepted', () => {
  assert.equal(hostOf('https://drill-7.example.test', allow, false), 'drill-7.example.test');
  assert.equal(hostOf('https://drill-7.example.test:8443/bookings/mine', allow, false), 'drill-7.example.test');
});

test('backbar.run is refused in every spelling, even when allowed', () => {
  const both = allow.concat(['backbar.run', 'southbay.backbar.run']);
  for (const a of ['https://backbar.run', 'https://backbar.run.', 'https://BACKBAR.RUN', 'https://southbay.backbar.run/x',
    'https://x@backbar.run', 'https://backbar.run?a', 'https://backbar.run#a', 'https://backbar.run\\@drill-7.example.test',
    'https://backbar.run..', 'http://backbar.run']) {
    assert.throws(() => hostOf(a, both, false), /refused/, a);
    assert.throws(() => hostOf(a, both, true), /refused/, a);
  }
});

test('anything not plain https to an allowed host is refused', () => {
  for (const a of ['http://drill-7.example.test', 'https://other.example.test', 'https://drill-7.example.test?x=1',
    'https://u:p@drill-7.example.test', 'ftp://drill-7.example.test', 'https://drill-7.example.test#f', '',
    'https://drill-7.example.test.evil.test']) {
    assert.throws(() => hostOf(a, allow, false), /refused/, a);
  }
});

test('a dry run may use http only to a local machine', () => {
  assert.equal(hostOf('http://host.docker.internal:8080', [], true), 'host.docker.internal');
  assert.throws(() => hostOf('http://host.docker.internal:8080', [], false), /refused/);
  assert.throws(() => hostOf('http://drill-7.example.test', allow, true), /refused/);
});
