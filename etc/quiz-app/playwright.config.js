import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  use: {
    baseURL: 'http://127.0.0.1:8080',
    browserName: 'chromium',
  },
  webServer: {
    command: 'npm run preview -- --strictPort',
    url: 'http://127.0.0.1:8080',
    reuseExistingServer: false,
  },
});
