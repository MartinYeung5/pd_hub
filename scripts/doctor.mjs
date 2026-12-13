import { existsSync } from 'node:fs';
const major = Number(process.versions.node.split('.')[0]);
if (major < 20) throw new Error('Node.js 20 or newer is required.');
const forbidden = ['wallets', 'keys', 'secrets'].filter(existsSync);
if (forbidden.length) throw new Error(`Sensitive local directories found: ${forbidden.join(', ')}`);
console.log(`PD Hub doctor: Node ${process.version}; mode defaults to mock; no live-chain credentials checked.`);
