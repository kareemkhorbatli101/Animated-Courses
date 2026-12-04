// v17.7: node:fs for the tier in the page (local/shims.js)
import { fs } from './shims.js';
export default fs;
export const { existsSync, readFileSync, readdirSync, mkdirSync } = fs;
