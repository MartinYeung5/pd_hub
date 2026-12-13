import { readFile } from 'node:fs/promises';
const products = JSON.parse(await readFile(new URL('../data/seed/products.json', import.meta.url)));
const orders = JSON.parse(await readFile(new URL('../data/seed/orders.json', import.meta.url)));
const ratings = JSON.parse(await readFile(new URL('../data/seed/ratings.json', import.meta.url)));
for (const [name, rows] of Object.entries({products, orders, ratings})) {
  if (!Array.isArray(rows) || rows.length === 0) throw new Error(`${name} must be a non-empty array`);
  if (rows.some((r) => JSON.stringify(r).match(/@|phone|address|name/i))) throw new Error(`${name} may contain personal-data-like fields`);
}
const ids = new Set(products.map(x => x.productId));
if (ids.size !== products.length) throw new Error('Duplicate productId');
if (ratings.some(x => !ids.has(x.productId))) throw new Error('Rating references unknown product');
console.log(`Validated ${products.length} products, ${orders.length} orders, and ${ratings.length} ratings.`);
