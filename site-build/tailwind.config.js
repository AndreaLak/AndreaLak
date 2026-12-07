const base = require('/Users/andrea/Desktop/MyProjects/project 2 - spotify/tailwind.config.ts').default
const P = '/Users/andrea/Desktop/MyProjects/project 2 - spotify'
module.exports = { ...base, content: [P + '/components/landing/scenes/**/*.tsx', P + '/components/analytics/**/*.tsx', P + '/components/icons/RobotIcon.tsx', P + '/lib/demo-data.ts', __dirname + '/*.tsx'] }
