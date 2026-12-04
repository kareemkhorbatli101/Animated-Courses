// v17.7: node:crypto for the tier in the page (local/shims.js)
import { crypto } from './shims.js';
export default crypto;
export const { createHash, timingSafeEqual } = crypto;
