// v17.7: node:http for the tier in the page (local/shims.js): the page's own fetch is the client
import { http } from './shims.js';
export default http;
export const { createServer } = http;
