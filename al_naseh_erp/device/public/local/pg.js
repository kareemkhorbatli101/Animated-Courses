// v17.7: the PostgreSQL driver is never used in the page (the engine is PGlite); db.js imports it at the top
import { pg } from './shims.js';
export default pg;
