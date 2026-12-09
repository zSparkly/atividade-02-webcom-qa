const { defineConfig } = require('cypress')
module.exports = defineConfig({
  video: false,
  retries: 0,
  e2e: {
    baseUrl: 'https://automationexercise.com',
    supportFile: false,
    defaultCommandTimeout: 10000,
  },
})
