const redis = require('redis');
const client = redis.createClient({ url: process.env.REDIS_URL });

client.on('error', err => console.error('Redis Client Error', err));
client.connect().catch(console.error);

module.exports = {
  create: async (data) => {
    const id = Date.now().toString();
    const item = { id, ...data, createdAt: new Date().toISOString() };
    await client.set(`item:${id}`, JSON.stringify(item));
    await client.sAdd('items', id); // для списка всех
    return item;
  },
  getAll: async () => {
    const ids = await client.sMembers('items');
    const items = await Promise.all(
      ids.map(async id => {
        const data = await client.get(`item:${id}`);
        return data ? JSON.parse(data) : null;
      })
    );
    return items.filter(Boolean);
  },
  getById: async (id) => {
    const data = await client.get(`item:${id}`);
    return data ? JSON.parse(data) : null;
  }
};