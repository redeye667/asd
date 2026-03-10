let items = [];
let idCounter = 1;

module.exports = {
  create: async (data) => {
    const item = { id: idCounter++, ...data, createdAt: new Date() };
    items.push(item);
    return item;
  },
  getAll: async () => items
};