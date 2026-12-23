import { getStore } from '@netlify/blobs';
import { handler } from './core.mjs';
export default handler(() => getStore({ name: 'study-sync', consistency: 'strong' }));
export const config = { path: '/api/sync', rateLimit: { action: 'rate_limit', aggregateBy: ['ip', 'domain'], windowSize: 60, windowLimit: 120 } };
