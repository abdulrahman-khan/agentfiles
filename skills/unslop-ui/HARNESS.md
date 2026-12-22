# Screenshot harness

A throwaway Playwright spec that renders one screen against mocked API responses at two widths.
It lives in the project's e2e folder only while you work and is deleted in step 6.

## Find the project's pieces

- The e2e config (`playwright.config.*`): `testDir`, the dev-server command and port.
- The fixtures file: how a test signs in and how unmatched API calls are answered (a fake API, `page.route`).
- The page's service clients: every endpoint the screen calls and the response shape (read the TypeScript types).

## Pattern

```ts
import type { Route } from '@playwright/test';
import { test } from './fixtures';

const VIEW = { /* realistic mock matching the service type, every field the screen reads */ };

const json = (route: Route, body: unknown) => route.fulfill({
  status: 200, contentType: 'application/json', body: JSON.stringify(body),
  headers: { 'access-control-allow-origin': 'http://localhost:3100', 'access-control-allow-credentials': 'true' },
});

for (const width of [1440, 390]) {
  test(`shot ${width}`, async ({ page, api, context }) => {
    await context.route('http://api.test/api/**', async (route) => {
      if (route.request().method() === 'OPTIONS') return route.fallback();
      const path = new URL(route.request().url()).pathname;
      if (path.endsWith('/the-endpoint')) return json(route, VIEW);
      return route.fallback();
    });
    await api.signIn('user');
    await page.setViewportSize({ width, height: 900 });
    await page.goto('/the/route');
    await page.getByText('text that proves data loaded').waitFor();
    await page.screenshot({ path: `${process.env.SHOT_DIR}/screen-${width}.png`, fullPage: true });
  });
}
```

Run it with `SHOT_DIR` set to the scratchpad, then Read each PNG.
One spec per state is fine; vary the mock (empty list, `is_mine: false`, an error status) rather than the code.

## Gotchas

- Match the CORS headers and origin the fixtures use, or the browser drops the mocked response.
- A production-build web server type-checks the whole app; stale generated route types (`.next/types`) from a deleted page fail the build. Regenerate them (`npx next typegen`) rather than editing them.
- That type-check covers the throwaway spec too: type the fixture params and avoid syntax the tsconfig target rejects (regex `s` flag), or the build fails before any shot.
- If the fixtures already answer an endpoint from a context-level fake API, a page route never sees the call; override the fake's handler in the spec instead.
- If the e2e port or build dir is busy (another session, a stale server), run with a temp config on its own port and dist dir, and delete it afterwards.
- Anything the mock leaves out renders as its empty or error state, which is useful for the states pass and misleading for the filled one.
